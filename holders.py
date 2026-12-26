import requests

from market import get_market_data

URL = "https://api.gopluslabs.io/api/v1/token_security/1"  # 1 = Ethereum

BURN = {
    "0x0000000000000000000000000000000000000000",
    "0x000000000000000000000000000000000000dead",
}


def get_top10_share(contract):
    """Return the % held by the largest wallets, or None if unknown."""
    if not contract:
        return None

    response = requests.get(URL, params={"contract_addresses": contract}, timeout=20)
    response.raise_for_status()
    results = response.json().get("result") or {}
    token = results.get(contract.lower())
    if not token or not token.get("holders"):
        return None

    # Liquidity pools and burn addresses are not "big wallets"
    pools = {d.get("pair", "").lower() for d in token.get("dex") or []}
    skip = BURN | pools

    shares = [
        float(holder["percent"])
        for holder in token["holders"][:10]
        if holder["address"].lower() not in skip
    ]
    return round(sum(shares) * 100, 2)


if __name__ == "__main__":
    coin = get_market_data(input("Coin name or symbol: ").strip())
    if coin is None:
        print("Coin not found")
    else:
        share = get_top10_share(coin["eth_contract"])
        print(f"{coin['name']} top wallets: {f'{share}%' if share is not None else 'unknown'}")
