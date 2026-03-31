import argparse
from orders import place_order, get_balance

parser = argparse.ArgumentParser()

# Create subcommands
subparsers = parser.add_subparsers(dest="command")

# 👉 Place Order Command
place_parser = subparsers.add_parser("place")
place_parser.add_argument("--symbol", required=True)
place_parser.add_argument("--side", required=True)
place_parser.add_argument("--type", required=True)
place_parser.add_argument("--qty", required=True, type=float)
place_parser.add_argument("--price", type=float)

# 👉 Balance Command
balance_parser = subparsers.add_parser("balance")

args = parser.parse_args()

# Execute commands
if args.command == "place":
    result = place_order(
        args.symbol,
        args.side,
        args.type,
        args.qty,
        args.price
    )
    print(result)

elif args.command == "balance":
    result = get_balance()
    print(result)