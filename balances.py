from web3 import Web3

RPC = "https://cloudflare-eth.com"
_w3 = Web3(Web3.HTTPProvider(RPC))


def eth_balance(address):
    address = Web3.to_checksum_address(address)
    return float(_w3.from_wei(_w3.eth.get_balance(address), "ether"))


if __name__ == "__main__":
    import sys
    print(eth_balance(sys.argv[1]))
