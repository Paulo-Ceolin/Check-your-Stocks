# Changelog

## Unreleased

- Added multiple purchase transactions per ticker, including fractional-share
  accumulation, weighted average purchase price, and automatic migration from
  the v0.2 one-holding-per-ticker database schema.
- Updated cost basis, current market value, allocation, and gain/loss
  calculations to operate on aggregated positions.
- Added stable unique allocation colors and improved allocation chart layout.
- Added an optional compact widget mode and made the desktop app the default
  launcher; use `python main.py --cli` for the terminal interface.
- Expanded automated coverage for transaction persistence, migration,
  aggregation, allocation, settings, and privacy-safe local storage.

## Version 0.2

- Added an optional Tkinter/CustomTkinter desktop widget with a compact dark
  theme and summary card.
- Added background price refreshes, holdings management, snapshots, CSV export,
  allocation and portfolio-history charts, and clear unavailable-price states.
- Added persisted settings in `data/settings.json`.
- Preserved the v0.1 terminal launcher; use `python main.py --gui` for the
  widget in the v0.2 release.
