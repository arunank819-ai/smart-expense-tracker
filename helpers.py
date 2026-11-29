"""helpers.py - input checking used by every feature (Activity 5).

Every function keeps asking until the user gives valid input, so the
program never crashes on wrong or empty input.
"""
from datetime import datetime
from storage import CATEGORIES


def get_amount(prompt="Amount (Rs): ", allow_blank=False):
    while True:
        text = input(prompt).strip()
        if text == "":
            if allow_blank:
                return None
            print("Error: amount cannot be empty.")
            continue
        try:
            amount = float(text)
        except ValueError:
            print("Error: please enter a number, for example 250 or 99.50.")
            continue
        if amount <= 0:
            print("Error: amount must be greater than 0.")
            continue
        return round(amount, 2)


def get_date(prompt="Date YYYY-MM-DD (Enter = today): ", allow_blank=True):
    while True:
        text = input(prompt).strip()
        if text == "":
            if allow_blank:
                return datetime.now().strftime("%Y-%m-%d")
            print("Error: date cannot be empty.")
            continue
        try:
            datetime.strptime(text, "%Y-%m-%d")
            return text
        except ValueError:
            print("Error: use the format YYYY-MM-DD, for example 2026-11-29.")


def get_month(prompt="Month YYYY-MM (Enter = this month): "):
    while True:
        text = input(prompt).strip()
        if text == "":
            return datetime.now().strftime("%Y-%m")
        try:
            datetime.strptime(text, "%Y-%m")
            return text
        except ValueError:
            print("Error: use the format YYYY-MM, for example 2026-11.")


def get_category(allow_blank=False):
    """Show the numbered category list and return the chosen name."""
    print("Categories:")
    for i, name in enumerate(CATEGORIES, start=1):
        print(f"  {i}. {name}")
    while True:
        text = input("Choose category number: ").strip()
        if text == "":
            if allow_blank:
                return None
            print("Error: please choose a category.")
            continue
        if not text.isdigit():
            print("Error: enter the number of the category, not letters.")
            continue
        number = int(text)
        if 1 <= number <= len(CATEGORIES):
            return CATEGORIES[number - 1]
        print(f"Error: choose a number from 1 to {len(CATEGORIES)}.")


def get_note(prompt="Note (optional): "):
    return input(prompt).strip().replace(",", " ")   # commas would break CSV


def get_id(expenses, prompt="Enter expense ID: "):
    """Ask for an ID that exists. Returns None if the user leaves it empty."""
    while True:
        text = input(prompt).strip()
        if text == "":
            print("Cancelled.")
            return None
        if not text.isdigit():
            print("Error: ID must be a number.")
            continue
        for e in expenses:
            if e.exp_id == int(text):
                return e
        print("Error: no expense with that ID. Press Enter to cancel.")


def get_yes_no(prompt):
    while True:
        text = input(prompt + " (y/n): ").strip().lower()
        if text in ("y", "yes"):
            return True
        if text in ("n", "no"):
            return False
        print("Error: please type y or n.")
