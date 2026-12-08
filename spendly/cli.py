import argparse

from .api import get_rate
from .storage import load_expenses, save_expenses
from .tracker import ExpenseTracker

BASE_CURRENCY = "INR"   # change to your own currency code


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="spendly", description="Track your expenses.")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="add an expense")
    add.add_argument("amount", type=float)
    add.add_argument("category")
    add.add_argument("--note", default="")

    sub.add_parser("list", help="list all expenses")

    total = sub.add_parser("total", help="show totals")
    total.add_argument("--currency", help="convert the total, e.g. USD")

    delete = sub.add_parser("delete", help="delete an expense by id")
    delete.add_argument("id", type=int)
    return parser


def main(argv=None) -> None:
    args = build_parser().parse_args(argv)
    tracker = ExpenseTracker(load_expenses())

    if args.command == "add":
        try:
            e = tracker.add(args.amount, args.category, args.note)
        except ValueError as err:
            raise SystemExit(f"Error: {err}")
        save_expenses(tracker.expenses)
        print(f"Added #{e['id']}: {e['amount']} {BASE_CURRENCY} on {e['category']}")

    elif args.command == "list":
        if not tracker.expenses:
            print("No expenses yet.")
        for e in tracker.expenses:
            print(f"#{e['id']} {e['date']} {e['amount']:>9.2f}  {e['category']:<10} {e['note']}")

    elif args.command == "total":
        total = tracker.total()
        print(f"Total: {total:.2f} {BASE_CURRENCY}")
        for category, amount in tracker.by_category().items():
            print(f"  {category:<10}: {amount:.2f}")
        if args.currency:
            rate = get_rate(BASE_CURRENCY, args.currency)
            print(f"Converted: {total * rate:.2f} {args.currency.upper()} (rate {rate})")

    elif args.command == "delete":
        if tracker.delete(args.id):
            save_expenses(tracker.expenses)
            print(f"Deleted #{args.id}")
        else:
            raise SystemExit(f"No expense with id {args.id}")


if __name__ == "__main__":
    main()