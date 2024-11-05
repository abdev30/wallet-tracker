import argparse
import time

from balances import all_balances
from prices import get_prices
from txwatch import latest_txs, format_tx


def show_portfolio(address):
    bals = all_balances(address)
    prices = get_prices(list(bals.keys()))

    total = 0.0
    rows = []
    for sym, amount in bals.items():
        price = prices.get(sym, 0)
        usd = amount * price
        total += usd
        rows.append((sym, amount, price, usd))

    print(f"\n{address}")
    print(f"{'asset':<6} {'amount':>16} {'price':>12} {'usd':>14}")
    print("-" * 52)
    for sym, amt, p, u in sorted(rows, key=lambda r: -r[3]):
        print(f"{sym:<6} {amt:>16.6f} {p:>12.4f} {u:>14.2f}")
    print("-" * 52)
    print(f"{'total':<6} {'':>16} {'':>12} {total:>14.2f}\n")
    return total


def watch(address, interval):
    seen = {tx["hash"] for tx in latest_txs(address, limit=20)}
    print(f"watching {address}, interval {interval}s. {len(seen)} txs in history.")
    show_portfolio(address)

    while True:
        try:
            time.sleep(interval)
            txs = latest_txs(address, limit=20)
            new = [t for t in txs if t["hash"] not in seen]
            for tx in reversed(new):
                seen.add(tx["hash"])
                print(f"[new tx] {format_tx(tx, address)}")
            if new:
                show_portfolio(address)
        except KeyboardInterrupt:
            print("bye")
            return
        except Exception as e:
            print(f"[watch] {e}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("address")
    p.add_argument("--watch", action="store_true", help="poll for new txs")
    p.add_argument("--interval", type=int, default=30)
    args = p.parse_args()

    if args.watch:
        watch(args.address, args.interval)
    else:
        show_portfolio(args.address)


if __name__ == "__main__":
    main()
