# wallet-tracker

CLI tool to inspect an Ethereum wallet — shows ETH + common ERC20 balances priced in USD, and can poll for new transactions.

## install

```
pip install -r requirements.txt
```

For `--watch` mode, get a free [Etherscan API key](https://etherscan.io/apis) and export it:

```
export ETHERSCAN_API_KEY=your_key_here
```

## usage

one-shot snapshot:
```
python main.py 0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045
```

watch mode (polls etherscan every 30s for new txs):
```
python main.py 0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045 --watch
python main.py 0x... --watch --interval 60
```

example output:

```
0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045
asset            amount        price            usd
----------------------------------------------------
ETH         582.347281      2410.55     1403736.92
USDC      12500.000000         1.00       12500.00
LINK         420.000000        12.30        5166.00
----------------------------------------------------
total                                    1421402.92
```

## how it works

- `balances.py` — uses `web3.py` against a public RPC (Cloudflare) to read ETH and ERC20 balances.
- `prices.py` — pulls USD prices from CoinGecko's free `/simple/price` endpoint. No key needed.
- `txwatch.py` — polls Etherscan's `txlist` and reports new transactions since last poll.
- `main.py` — wires it together.

The token list is hardcoded in `balances.py` (USDC, USDT, DAI, WETH, WBTC, LINK, UNI). Add more by appending to the `TOKENS` dict.
