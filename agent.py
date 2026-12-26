from holders import get_top10_share
from market import get_market_data
from news import analyse_news
from price_risk import get_price_risk
from rules import calculate_risk


def check_coin(query, named_founders=None):
    """Run every module. Returns None if the coin is not found."""
    market = get_market_data(query)
    if market is None:
        return None

    # If one source fails, show it as unknown instead of crashing
    try:
        top10 = get_top10_share(market["eth_contract"])
    except Exception:
        top10 = None

    try:
        news = analyse_news(market["name"])
    except Exception:
        news = {"mood": None, "hype_words": None, "headlines": []}

    try:
        price_risk = get_price_risk(market["id"])
    except Exception:
        price_risk = None

    risk = calculate_risk(market, top10, named_founders, news["hype_words"])
    return {"market": market, "top10": top10, "news": news, "risk": risk, "price_risk": price_risk}
