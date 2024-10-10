import requests


COINGECKO_IDS = {
    "ETH": "ethereum",
    "USDC": "usd-coin",
    "USDT": "tether",
    "DAI": "dai",
    "WETH": "weth",
    "WBTC": "wrapped-bitcoin",
    "LINK": "chainlink",
    "UNI": "uniswap",
}


def get_prices(symbols):
    ids = [COINGECKO_IDS[s] for s in symbols if s in COINGECKO_IDS]
    if not ids:
        return {}
    r = requests.get(
        "https://api.coingecko.com/api/v3/simple/price",
        params={"ids": ",".join(ids), "vs_currencies": "usd"},
        timeout=10,
    )
    r.raise_for_status()
    data = r.json()
    out = {}
    for sym in symbols:
        cid = COINGECKO_IDS.get(sym)
        if cid and cid in data:
            out[sym] = data[cid]["usd"]
    return out
