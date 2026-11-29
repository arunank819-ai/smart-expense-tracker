# F4 Monthly Report - Aryan Rana"""monthly_report.py - Feature F4: monthly report (Activity 7).

Shows total per category, share in %, a small text bar chart, the
highest-spending category and a budget warning.
"""
from helpers import get_month, get_amount

DEFAULT_BUDGET = 5000.0


def monthly_report(expenses):
    print("\n--- Monthly Report ---")
    month = get_month()
    items = [e for e in expenses if e.date.startswith(month)]
    if not items:
        print(f"No expenses found for {month}.")
        return

    budget = get_amount(f"Monthly budget in Rs (Enter = {DEFAULT_BUDGET:.0f}): ",
                        allow_blank=True)
    if budget is None:
        budget = DEFAULT_BUDGET

    totals = {}                                  # dictionary: category -> total
    for e in items:
        totals[e.category] = totals.get(e.category, 0) + e.amount
    grand_total = sum(totals.values())

    print(f"\nReport for {month}")
    print(f"{'Category':<15}{'Total (Rs)':>12}{'Share':>8}  Chart")
    print("-" * 55)
    for category, total in sorted(totals.items(), key=lambda p: p[1], reverse=True):
        share = total / grand_total * 100
        print(f"{category:<15}{total:>12.2f}{share:>7.1f}%  {'#' * int(share // 5)}")
    print("-" * 55)
    print(f"{'TOTAL':<15}{grand_total:>12.2f}")

    top = max(totals, key=totals.get)
    print(f"\nHighest spending: {top} (Rs {totals[top]:.2f})")
    print(f"Number of expenses: {len(items)}, average Rs {grand_total / len(items):.2f}")

    # decision tree (Activity 5): compare spending with budget
    if grand_total > budget:
        print(f"WARNING: you are Rs {grand_total - budget:.2f} OVER your budget!")
    elif grand_total >= 0.8 * budget:
        print("CAUTION: you have used 80% or more of your budget.")
    else:
        print(f"Good: you are within budget, Rs {budget - grand_total:.2f} left.")
