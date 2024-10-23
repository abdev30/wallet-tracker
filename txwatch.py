import os
import requests


ETHERSCAN_KEY = os.environ.get("ETHERSCAN_API_KEY", "")


def latest_txs(address, limit=10):
    if not ETHERSCAN_KEY:
        raise RuntimeError("set ETHERSCAN_API_KEY env var")
    r = requests.get(
        "https://api.etherscan.io/api",
        params={
            "module": "account",
            "action": "txlist",
            "address": address,
            "page": 1,
            "offset": limit,
            "sort": "desc",
            "apikey": ETHERSCAN_KEY,
        },
        timeout=10,
    )
    r.raise_for_status()
    data = r.json()
    if data.get("status") != "1":
        return []
    return data["result"]


def format_tx(tx, watched):
    watched = watched.lower()
    direction = "OUT" if tx["from"].lower() == watched else "IN "
    other = tx["to"] if direction == "OUT" else tx["from"]
    value = int(tx["value"]) / 1e18
    return f"{direction}  {value:.4f} ETH  {other}  ({tx['hash'][:10]}...)"
