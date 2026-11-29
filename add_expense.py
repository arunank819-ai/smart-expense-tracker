"""add_expense.py - Feature F1: add a new expense."""
from storage import Expense, next_id, save_expenses
from helpers import get_amount, get_date, get_category, get_note


def add_expense(expenses):
    print("\n--- Add Expense ---")
    amount = get_amount()
    category = get_category()
    date = get_date()
    note = get_note()

    expense = Expense(next_id(expenses), date, category, amount, note)
    expenses.append(expense)
    save_expenses(expenses)
    print(f"Saved! Expense ID {expense.exp_id}: Rs {amount:.2f} on {category}.")
