# Menu and Testing - Abhishek Pundir
"""main.py - Smart Expense Tracker with Monthly Report.

Run with:  python main.py
Menu and program loop (UI and testing part).
"""
from storage import load_expenses
from add_expense import add_expense
from view_search import view_all, search_expenses
from update_delete import update_expense, delete_expense
from monthly_report import monthly_report


def show_menu():
    print("\n==== SMART EXPENSE TRACKER ====")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. Search expenses")
    print("4. Update expense")
    print("5. Delete expense")
    print("6. Monthly report")
    print("7. Exit")


def main():
    expenses = load_expenses()
    while True:
        show_menu()
        choice = input("Enter your choice (1-7): ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_all(expenses)
        elif choice == "3":
            search_expenses(expenses)
        elif choice == "4":
            update_expense(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            monthly_report(expenses)
        elif choice == "7":
            print("Thank you for using Smart Expense Tracker. Goodbye!")
            break
        elif choice == "":
            print("Error: choice cannot be empty. Enter 1-7.")
        else:
            print("Error: invalid choice. Enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
