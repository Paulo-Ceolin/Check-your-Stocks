import sqlite3
import tempfile
import unittest
from pathlib import Path

from tracker.database import SCHEMA, connect
from tracker.models import Asset, Holding, Price
from tracker.portfolio import PortfolioManager
from tracker.repositories import AssetRepository, HoldingRepository, PriceRepository


class RepositoryTests(unittest.TestCase):
    def setUp(self):
        self.connection = sqlite3.connect(":memory:")
        self.connection.row_factory = sqlite3.Row
        self.connection.executescript(SCHEMA)
        self.connection.execute("INSERT INTO portfolios (id, name) VALUES (1, 'Default')")
        self.assets = AssetRepository(self.connection)
        self.holdings = HoldingRepository(self.connection)

    def test_save_transactions_list_and_remove(self):
        asset = self.assets.get_or_create("BTC", "crypto", "Bitcoin", "bitcoin")
        self.holdings.save(Holding(None, 1, asset, 0.5, 40000))
        self.holdings.save(Holding(None, 1, asset, 0.75, 42000))
        stored = self.holdings.list()
        self.assertEqual(len(stored), 2)
        self.assertEqual([holding.quantity for holding in stored], [0.5, 0.75])
        self.assertTrue(self.holdings.remove("BTC"))
        self.assertEqual(self.holdings.list(), [])

    def test_add_purchase_appends_and_records_date(self):
        manager = PortfolioManager(self.assets, self.holdings)
        manager.add_purchase("VOO", "etf", "0.029", "675")
        manager.add_purchase("VOO", "etf", "0.20", "690")
        stored = self.holdings.list()
        self.assertEqual(len(stored), 2)
        self.assertAlmostEqual(sum(holding.quantity for holding in stored), 0.229)
        self.assertTrue(all(holding.purchase_date for holding in stored))

    def test_saving_market_prices_does_not_change_purchase_history(self):
        asset = self.assets.get_or_create("VOO", "etf", "VOO")
        self.holdings.save(Holding(None, 1, asset, 0.029, 675, "2026-01-01"))
        self.holdings.save(Holding(None, 1, asset, 0.2, 690, "2026-02-01"))
        before = self.holdings.list()
        prices = PriceRepository(self.connection)
        prices.save(asset.id, Price("VOO", 700, "USD", "test", "2026-03-01"))
        prices.save(asset.id, Price("VOO", 710, "USD", "test", "2026-03-02"))
        self.assertEqual(self.holdings.list(), before)
        self.assertEqual(
            self.connection.execute("SELECT COUNT(*) FROM prices").fetchone()[0], 2
        )

    def test_connect_migrates_existing_holding_without_data_loss(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "portfolio.db"
            legacy = sqlite3.connect(path)
            legacy.executescript(
                """
                CREATE TABLE portfolios (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
                CREATE TABLE assets (
                    id INTEGER PRIMARY KEY, ticker TEXT NOT NULL UNIQUE,
                    name TEXT NOT NULL, asset_type TEXT NOT NULL,
                    provider_id TEXT, created_at TEXT NOT NULL
                );
                CREATE TABLE holdings (
                    id INTEGER PRIMARY KEY,
                    portfolio_id INTEGER NOT NULL REFERENCES portfolios(id),
                    asset_id INTEGER NOT NULL REFERENCES assets(id),
                    quantity REAL NOT NULL, purchase_price REAL NOT NULL,
                    purchase_date TEXT, created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    UNIQUE (portfolio_id, asset_id)
                );
                INSERT INTO portfolios VALUES (1, 'Default');
                INSERT INTO assets VALUES
                    (1, 'VOO', 'VOO', 'etf', NULL, '2026-01-01T00:00:00Z');
                INSERT INTO holdings VALUES
                    (1, 1, 1, 0.029, 675, NULL,
                     '2026-01-02T00:00:00Z', '2026-01-02T00:00:00Z');
                """
            )
            legacy.close()

            migrated = connect(path)
            repository = HoldingRepository(migrated)
            original = repository.list()[0]
            self.assertEqual(original.quantity, 0.029)
            self.assertEqual(original.purchase_price, 675)
            self.assertEqual(original.purchase_date, "2026-01-02T00:00:00Z")
            repository.save(
                Holding(None, 1, original.asset, 0.2, 690, "2026-02-01")
            )
            self.assertEqual(len(repository.list()), 2)
            migrated.close()

