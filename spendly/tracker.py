from datetime import date


class ExpenseTracker:
    def __init__(self, expenses: list):
        self.expenses = expenses

    def add(self, amount: float, category: str, note: str = "") -> dict:
        if amount <= 0:
            raise ValueError("Amount must be positive")
        expense = {
            "id": max((e["id"] for e in self.expenses), default=0) + 1,
            "date": date.today().isoformat(),
            "amount": round(amount, 2),
            "category": category.lower(),
            "note": note,
        }
        self.expenses.append(expense)
        return expense

    def delete(self, expense_id: int) -> bool:
        before = len(self.expenses)
        self.expenses[:] = [e for e in self.expenses if e["id"] != expense_id]
        return len(self.expenses) < before

    def total(self) -> float:
        return round(sum(e["amount"] for e in self.expenses), 2)

    def by_category(self) -> dict:
        totals = {}
        for e in self.expenses:
            totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
        return totals


