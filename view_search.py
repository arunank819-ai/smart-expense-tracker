#F2 View and Search - Siddharth Pandey
"""view_search.py - Feature F2: view all expenses and search them."""
from storage import print_header
from helpers import get_category, get_date


def view_all(expenses):
    print("\n--- All Expenses ---")
    if not expenses:
        print("No expenses recorded yet.")
        return
    print_header()
    for e in expenses:
        print(e)
    print("-" * 55)
    print(f"Total: Rs {sum(e.amount for e in expenses):.2f}")


def show_results(results):
    if not results:
        print("No matching expenses found.")
        return
    print_header()
    for e in results:
        print(e)
    print("-" * 55)
    print(f"{len(results)} record(s), total Rs {sum(e.amount for e in results):.2f}")


def search_expenses(expenses):
    print("\n--- Search Expenses ---")
    print("1. By category\n2. By date\n3. By keyword in note")
    choice = input("Choose 1-3: ").strip()

    if choice == "1":                                   # decision: category
        category = get_category()
        results = [e for e in expenses if e.category == category]
    elif choice == "2":                                 # decision: date
        date = get_date(allow_blank=False)
        results = [e for e in expenses if e.date == date]
    elif choice == "3":                                 # decision: keyword
        word = input("Keyword: ").strip().lower()
        if word == "":
            print("Error: keyword cannot be empty.")
            return
        results = [e for e in expenses if word in e.note.lower()]
    else:
        print("Error: please choose 1, 2 or 3.")
        return
    show_results(results)
