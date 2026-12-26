from statistics import pstdev

from market import _get


def rate_prices(prices):
    """Rate price swings from daily prices. None means not enough data."""
    if len(prices) < 15 or min(prices) <= 0:
        return None

    changes = [(new - old) / old * 100 for old, new in zip(prices, prices[1:])]
    swing = pstdev(changes)
    level = "LOW" if swing < 2 else "MEDIUM" if swing < 5 else "HIGH"

    peak, worst = prices[0], 0
    for price in prices:
        peak = max(peak, price)
        worst = max(worst, (peak - price) / peak * 100)

    return {"level": level, "daily_swing": round(swing, 1), "worst_fall": round(worst, 1)}


def get_price_risk(coin_id):
    data = _get(f"/coins/{coin_id}/market_chart", vs_currency="usd", days=30, interval="daily")
    return rate_prices([point[1] for point in data.get("prices", [])])
