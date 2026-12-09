import pytest

from spendly.tracker import ExpenseTracker


def test_add_creates_expense_with_id():
    tracker = ExpenseTracker([])
    expense = tracker.add(250, "Food", "lunch")
    assert expense["id"] == 1
    assert expense["category"] == "food"      # lowercased
    assert expense["amount"] == 250


def test_add_rejects_non_positive_amount():
    tracker = ExpenseTracker([])
    with pytest.raises(ValueError):
        tracker.add(0, "food")


def test_total_and_by_category():
    tracker = ExpenseTracker([])
    tracker.add(100, "food")
    tracker.add(50, "food")
    tracker.add(200, "travel")
    assert tracker.total() == 350
    assert tracker.by_category() == {"food": 150, "travel": 200}


def test_delete():
    tracker = ExpenseTracker([])
    tracker.add(100, "food")
    assert tracker.delete(1) is True
    assert tracker.delete(99) is False
    assert tracker.expenses == []