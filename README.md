# Crypto & Stock Portfolio Tracker

A desktop portfolio tracker for stocks, ETFs, and cryptocurrencies, with an
optional terminal interface.

## Free market data

- **Stocks, ETFs, and cryptocurrencies:** Yahoo Finance's public chart endpoint; no API key.

Public services can rate-limit requests. The application reports provider errors instead of hiding them.

## Install and run

Requires Python 3.11+ and internet access for price refreshes.

```powershell
python -m pip install -r requirements.txt
python main.py
```

`python main.py` opens the desktop application. To use the terminal interface,
run `python main.py --cli`. The legacy `--gui` flag remains accepted for
compatibility.

The SQLite database is created at `data/portfolio.db`; exports are written to
`data/exports/portfolio_history.csv`. Both are ignored by Git.

The current release is documented in [VERSION.md](VERSION.md).

## Desktop app

The desktop app uses the same Yahoo Finance public chart endpoint as the
terminal interface and does not require an API key. It stores UI overrides in
`data/settings.json`. The default chart shows saved portfolio history; use
**Save snapshot** to begin tracking it. If fewer than two snapshots exist, the
chart displays an empty-state message.

The app is a wide dark finance dashboard (minimum 1000 x 640) with summary
cards, an aligned holdings table, side-by-side value-history and allocation
charts, refresh status, and footer actions for managing holdings, snapshots,
and CSV export. Settings can switch to a compact 360-pixel-wide widget layout.

Each Add action records a purchase transaction. Multiple purchases of the same
ticker are displayed as one position with accumulated fractional shares, a
weighted average purchase price, total cost basis, current market value, and
gain/loss. Existing v0.2 databases are migrated automatically on first launch.

![Desktop app screenshot placeholder](docs/widget-screenshot.png)

## Development

The desktop UI uses CustomTkinter and matplotlib. The calculation, validation,
database, and export layers are intentionally separated so they can be tested
without calling live market APIs.
