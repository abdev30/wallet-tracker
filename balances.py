from web3 import Web3

RPC = "https://cloudflare-eth.com"

ERC20_ABI = [
    {"constant": True, "inputs": [{"name": "_owner", "type": "address"}],
     "name": "balanceOf", "outputs": [{"name": "balance", "type": "uint256"}], "type": "function"},
    {"constant": True, "inputs": [], "name": "decimals",
     "outputs": [{"name": "", "type": "uint8"}], "type": "function"},
]

TOKENS = {
    "USDC": "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48",
    "USDT": "0xdAC17F958D2ee523a2206206994597C13D831ec7",
    "DAI":  "0x6B175474E89094C44Da98b954EedeAC495271d0F",
    "WETH": "0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2",
    "WBTC": "0x2260FAC5E5542a773Aa44fBCfeDf7C193bc2C599",
    "LINK": "0x514910771AF9Ca656af840dff83E8264EcF986CA",
    "UNI":  "0x1f9840a85d5aF5bf1D1762F925BdAddC4201F984",
}

_w3 = Web3(Web3.HTTPProvider(RPC))


def eth_balance(address):
    address = Web3.to_checksum_address(address)
    return float(_w3.from_wei(_w3.eth.get_balance(address), "ether"))


def token_balance(address, token_address):
    address = Web3.to_checksum_address(address)
    token = _w3.eth.contract(address=Web3.to_checksum_address(token_address), abi=ERC20_ABI)
    raw = token.functions.balanceOf(address).call()
    decimals = token.functions.decimals().call()
    return raw / (10 ** decimals)


def all_balances(address):
    out = {"ETH": eth_balance(address)}
    for sym, addr in TOKENS.items():
        try:
            bal = token_balance(address, addr)
            if bal > 0:
                out[sym] = bal
        except Exception as e:
            print(f"[balances] {sym}: {e}")
    return out


if __name__ == "__main__":
    import sys
    for sym, amt in all_balances(sys.argv[1]).items():
        print(f"{sym}: {amt}")
