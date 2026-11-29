F3 update and delete - Prakhar singh"""update_delete.py - Feature F3: change or remove an expense."""
from storage import save_expenses, print_header
from helpers import (get_amount, get_date, get_category, get_note,
                     get_id, get_yes_no)


def update_expense(expenses):
    print("\n--- Update Expense ---")
    if not expenses:
        print("No expenses to update.")
        return
    e = get_id(expenses, "ID of the expense to update (Enter = cancel): ")
    if e is None:
        return
    print("Current record:")
    print_header()
    print(e)
    print("Press Enter to keep the old value.")

    amount = get_amount("New amount: ", allow_blank=True)
    if amount is not None:
        e.amount = amount
    category = get_category(allow_blank=True)
    if category is not None:
        e.category = category
    date = input("New date YYYY-MM-DD: ").strip()
    if date != "":
        e.date = get_date("Re-enter date YYYY-MM-DD: ", allow_blank=False) \
            if not _valid_date(date) else date
    note = get_note("New note: ")
    if note != "":
        e.note = note

    save_expenses(expenses)
    print("Expense updated.")


def _valid_date(text):
    from datetime import datetime
    try:
        datetime.strptime(text, "%Y-%m-%d")
        return True
    except ValueError:
        print("Error: use the format YYYY-MM-DD.")
        return False


def delete_expense(expenses):
    print("\n--- Delete Expense ---")
    if not expenses:
        print("No expenses to delete.")
        return
    e = get_id(expenses, "ID of the expense to delete (Enter = cancel): ")
    if e is None:
        return
    print_header()
    print(e)
    if get_yes_no("Delete this expense?"):
        expenses.remove(e)
        save_expenses(expenses)
        print("Expense deleted.")
    else:
        print("Nothing was deleted.")
