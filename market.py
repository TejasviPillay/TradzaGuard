import os

import requests
from dotenv import load_dotenv

load_dotenv()

BASE = "https://api.coingecko.com/api/v3"
HEADERS = {"x-cg-demo-api-key": os.getenv("COINGECKO_API_KEY", "")}


def _get(path, **params):
    response = requests.get(BASE + path, headers=HEADERS, params=params, timeout=20)
    response.raise_for_status()
    return response.json()


def find_coin(query):
    """Return the CoinGecko id for a name or symbol, or None."""
    coins = _get("/search", query=query)["coins"]
    q = query.lower()
    for coin in coins:
        if q in (coin["id"], coin["name"].lower(), coin["symbol"].lower()):
            return coin["id"]
    return coins[0]["id"] if coins else None


def get_market_data(query):
    coin_id = find_coin(query)
    if coin_id is None:
        return None

    data = _get(
        f"/coins/{coin_id}",
        localization="false",
        tickers="false",
        community_data="false",
        developer_data="false",
    )
    market = data.get("market_data", {})
    links = data.get("links", {})

    # None means "unknown", never "safe"
    return {
        "id": coin_id,
        "name": data.get("name"),
        "symbol": data.get("symbol", "").upper(),
        "price": market.get("current_price", {}).get("usd"),
        "volume": market.get("total_volume", {}).get("usd"),
        "market_cap": market.get("market_cap", {}).get("usd") or None,
        "launch_date": data.get("genesis_date"),
        "website": (links.get("homepage") or [""])[0] or None,
        "whitepaper": links.get("whitepaper") or None,
        "eth_contract": data.get("platforms", {}).get("ethereum") or None,
    }


if __name__ == "__main__":
    result = get_market_data(input("Coin name or symbol: ").strip())
    if result is None:
        print("Coin not found")
    else:
        for key, value in result.items():
            print(f"{key}: {value if value is not None else 'unknown'}")
