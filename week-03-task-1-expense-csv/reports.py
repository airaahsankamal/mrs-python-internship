
def total_per_category(expenses):
    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = float(expense["amount"])

        if category not in totals:
            totals[category] = 0

        totals[category] += amount

    return totals


def total_per_month(expenses):
    totals = {}

    for expense in expenses:
        month = expense["date"][:7]
        amount = float(expense["amount"])

        if month not in totals:
            totals[month] = 0

        totals[month] += amount

    return totals


def biggest_expense(expenses):
    if not expenses:
        return None

    return max(expenses, key=lambda expense: float(expense["amount"]))


def daily_average(expenses, month):
    monthly_expenses = [
        expense for expense in expenses
        if expense["date"].startswith(month)
    ]

    if not monthly_expenses:
        return 0

    total = sum(float(expense["amount"]) for expense in monthly_expenses)

    return total / len(set(expense["date"] for expense in monthly_expenses))
