import json
from pathlib import Path

DATA_FILE = Path("expenses.json")


def load_expenses(path: Path = DATA_FILE) -> list:
    if not path.exists():
        return []
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        raise SystemExit(f"Error: {path} is not valid JSON. Fix or delete it.")


def save_expenses(expenses: list, path: Path = DATA_FILE) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2)