from collections.abc import Iterable, Mapping

from .models import Holding, PortfolioTotals, PositionResult


def calculate_position(holding: Holding, current_price: float) -> PositionResult:
    return calculate_aggregate_position([holding], current_price)


def calculate_aggregate_position(
    holdings: Iterable[Holding], current_price: float
) -> PositionResult:
    holding_list = list(holdings)
    if not holding_list:
        raise ValueError("At least one purchase transaction is required.")
    ticker = holding_list[0].asset.ticker
    if any(holding.asset.ticker != ticker for holding in holding_list):
        raise ValueError("Purchase transactions must belong to one ticker.")
    quantity = sum(holding.quantity for holding in holding_list)
    cost_basis = sum(
        holding.quantity * holding.purchase_price for holding in holding_list
    )
    market_value = quantity * current_price
    profit_loss = market_value - cost_basis
    percent_return = (profit_loss / cost_basis * 100) if cost_basis else 0.0
    return PositionResult(
        ticker,
        quantity,
        current_price,
        market_value,
        cost_basis,
        profit_loss,
        percent_return,
    )


def calculate_totals(positions: Iterable[PositionResult]) -> PortfolioTotals:
    position_list = list(positions)
    total_value = sum(position.market_value for position in position_list)
    total_cost = sum(position.cost_basis for position in position_list)
    profit_loss = total_value - total_cost
    percent_return = (profit_loss / total_cost * 100) if total_cost else 0.0
    return PortfolioTotals(total_value, total_cost, profit_loss, percent_return)


def calculate_portfolio(
    holdings: Iterable[Holding], prices: Mapping[str, float]
) -> tuple[list[PositionResult], PortfolioTotals]:
    holdings_by_ticker: dict[str, list[Holding]] = {}
    for holding in holdings:
        holdings_by_ticker.setdefault(holding.asset.ticker, []).append(holding)
    positions = [
        calculate_aggregate_position(ticker_holdings, prices[ticker])
        for ticker, ticker_holdings in holdings_by_ticker.items()
    ]
    return positions, calculate_totals(positions)

