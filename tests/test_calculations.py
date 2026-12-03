import unittest

from tracker.calculations import calculate_portfolio, calculate_position
from tracker.models import Asset, Holding


class CalculationTests(unittest.TestCase):
    def setUp(self):
        asset = Asset(1, "AAPL", "Apple", "stock")
        self.holding = Holding(1, 1, asset, 2, 100)

    def test_position_gain_and_return(self):
        result = calculate_position(self.holding, 125)
        self.assertEqual(result.market_value, 250)
        self.assertEqual(result.cost_basis, 200)
        self.assertEqual(result.profit_loss, 50)
        self.assertEqual(result.percent_return, 25)

    def test_portfolio_totals(self):
        positions, totals = calculate_portfolio([self.holding], {"AAPL": 125})
        self.assertEqual(len(positions), 1)
        self.assertEqual(totals.total_value, 250)
        self.assertEqual(totals.percent_return, 25)

    def test_multiple_purchases_are_weighted_and_aggregated(self):
        asset = Asset(2, "VOO", "VOO", "etf")
        purchases = [
            Holding(1, 1, asset, 0.029, 675, "2026-01-01"),
            Holding(2, 1, asset, 0.20, 690, "2026-02-01"),
        ]
        positions, totals = calculate_portfolio(purchases, {"VOO": 700})
        position = positions[0]
        expected_cost = 0.029 * 675 + 0.20 * 690

        self.assertEqual(len(positions), 1)
        self.assertAlmostEqual(position.quantity, 0.229)
        self.assertAlmostEqual(position.cost_basis, expected_cost)
        self.assertAlmostEqual(
            position.average_purchase_price, expected_cost / 0.229
        )
        self.assertAlmostEqual(position.market_value, 0.229 * 700)
        self.assertAlmostEqual(position.profit_loss, 0.229 * 700 - expected_cost)
        self.assertAlmostEqual(
            position.percent_return,
            (position.market_value - expected_cost) / expected_cost * 100,
        )
        self.assertAlmostEqual(totals.total_cost, expected_cost)

        refreshed, _ = calculate_portfolio(purchases, {"VOO": 710})
        self.assertAlmostEqual(refreshed[0].cost_basis, expected_cost)
        self.assertAlmostEqual(refreshed[0].market_value, 0.229 * 710)
        self.assertNotEqual(refreshed[0].profit_loss, position.profit_loss)
        self.assertNotEqual(refreshed[0].percent_return, position.percent_return)

