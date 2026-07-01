from decimal import Decimal
from typing import TypedDict

from portfolios.models import Asset, Portfolio, PortfolioAsset, Price


class PortfolioWeight(TypedDict):
    asset: str
    weight: float


class PortfolioValue(TypedDict):
    date: str
    value: float
    weights: PortfolioWeight


def get_portfolio_value(
    portfolio_id: int,
    start_date: str,
    end_date: str,
) -> list[PortfolioValue]:
    """
    Calculate portfolio value (V_t) and weights (w_i,t) for each date.
    V_t = sum(p_i,t * c_i,0)
    w_i,t = (p_i,t * c_i,0) / V_t
    """
    portfolio = Portfolio.objects.get(id=portfolio_id)
    portfolio_assets = PortfolioAsset.objects.filter(portfolio=portfolio).select_related("asset")

    asset_quantities = {pa.asset_id: pa.initial_quantity for pa in portfolio_assets}

    prices = Price.objects.filter(
        asset_id__in=asset_quantities.keys(),
        date__gte=start_date,
        date__lte=end_date,
    ).order_by("date", "asset_id")

    dates_data: dict[str, dict[str, Decimal]] = {}
    for price in prices:
        date_str = price.date.isoformat()
        if date_str not in dates_data:
            dates_data[date_str] = {}
        dates_data[date_str][price.asset_id] = price.value

    assets = {a.id: a.name for a in Asset.objects.filter(id__in=asset_quantities.keys())}

    result = []
    for date_str, prices_by_asset in sorted(dates_data.items()):
        x_values = {}
        total_value = Decimal("0")

        for asset_id, price_value in prices_by_asset.items():
            quantity = asset_quantities[asset_id]
            x = price_value * quantity
            x_values[asset_id] = x
            total_value += x

        weights = []
        for asset_id, x in x_values.items():
            w = x / total_value if total_value > 0 else Decimal("0")
            weights.append({
                "asset": assets[asset_id],
                "weight": float(round(w, 6)),
            })

        result.append({
            "date": date_str,
            "value": float(round(total_value, 2)),
            "weights": weights,
        })

    return result
