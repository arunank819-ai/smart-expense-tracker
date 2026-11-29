
"""update_delete.py - Feature F3: change or remove an expense."""
from storage import save_expenses, print_header
from helpers import (get_amount, get_date, get_category, get_note,
                     get_id, get_yes_no, parse_date)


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
        clean = parse_date(date)
        e.date = clean if clean is not None else \
            get_date("Not a valid date. Enter YYYY-MM-DD: ", allow_blank=False)
    note = get_note("New note: ")
    if note != "":
        e.note = note

    save_expenses(expenses)
    print("Expense updated.")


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
Zaruri baat

Naya update_delete.py ab helpers.py se parse_date use karta hai. Isliye helpers.py bhi naya wala repo me hona chahiye, warna program error dega (cannot import name 'parse_date'). Sabse pehle helpers.py update karwao (Abhishek ya tum), phir Prakhar update_delete.py badle.

helpers.py tumhare paas helpers.py file me hai jo maine pehle bheji thi. Tum chaho to khud kar do: repo me helpers.py kholo, pencil icon, Ctrl + A, Delete, nayi file ka poora code paste, Commit changes.

Dono files badalne ke baad repo ka code latest ho jayega aur mere bheje hue screenshots wale outputs jaisa hi chalega.
