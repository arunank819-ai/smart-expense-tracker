"""storage.py - Expense class and file handling (Activities 4 and 6).

Data is kept in memory as a LIST of Expense objects and saved to a
CSV file so it is not lost when the program closes.
"""
import csv
import os

FILE_NAME = "expenses.csv"
FIELDS = ["id", "date", "category", "amount", "note"]
CATEGORIES = ["Food", "Travel", "Study", "Entertainment", "Health", "Other"]


class Expense:
    """One expense record (Activity 6: object modelling)."""

    def __init__(self, exp_id, date, category, amount, note=""):
        self.exp_id = exp_id        # unique number
        self.date = date            # text, format YYYY-MM-DD
        self.category = category    # one of CATEGORIES
        self.amount = amount        # float, always > 0
        self.note = note            # short description

    def to_row(self):
        """Return the record as a list, ready to write in the CSV file."""
        return [self.exp_id, self.date, self.category, self.amount, self.note]

    def __str__(self):
        return (f"{self.exp_id:<4}{self.date:<12}{self.category:<15}"
                f"{self.amount:>10.2f}  {self.note}")


def load_expenses():
    """Read all expenses from the CSV file. Returns [] if no file yet."""
    expenses = []
    if not os.path.exists(FILE_NAME):
        return expenses
    with open(FILE_NAME, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                expenses.append(Expense(int(row["id"]), row["date"],
                                        row["category"], float(row["amount"]),
                                        row["note"]))
            except (KeyError, ValueError):
                continue            # skip a damaged row instead of crashing
    return expenses


def save_expenses(expenses):
    """Write the whole list back to the CSV file."""
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(FIELDS)
        for e in expenses:
            writer.writerow(e.to_row())


def next_id(expenses):
    """Give the next free id number."""
    if not expenses:
        return 1
    return max(e.exp_id for e in expenses) + 1


def print_header():
    print(f"{'ID':<4}{'Date':<12}{'Category':<15}{'Amount':>10}  Note")
    print("-" * 55)
