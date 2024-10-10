import sys

from balances import all_balances
from prices import get_prices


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


if __name__ == "__main__":
    show_portfolio(sys.argv[1])
