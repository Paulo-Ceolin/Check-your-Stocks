# Version 0.2

## Capabilities

- Track stocks, ETFs, and cryptocurrencies.
- Record multiple purchase transactions per ticker with asset type, fractional
  quantity, purchase price, date, and an optional asset name.
- Remove holdings by ticker.
- View the portfolio with live Yahoo Finance prices.
- Accumulate shares and calculate weighted average purchase price, cost basis,
  current market value, gain or loss, and percentage return.
- Refresh prices and save portfolio snapshots.
- Export snapshot history to
  `data/exports/portfolio_history.csv`.
- Store portfolio data locally in SQLite at `data/portfolio.db`.
- Report market-data and validation errors without hiding them.

## Appearance

Version 0.2 includes a desktop application with wide dashboard and compact
widget layouts. It opens with `python main.py`; use `python main.py --cli` to
display the title **Crypto & Stock Portfolio Tracker** and numbered menu:

```text
1) View portfolio  2) Add purchase  3) Remove holding
4) Refresh prices  5) Save snapshot  6) Export history  0) Exit
```

The portfolio view uses a table with these columns:

```text
Ticker   Qty          Price        Value        Gain/Loss
```

It also displays total value, total cost, total return, and percentage return.
