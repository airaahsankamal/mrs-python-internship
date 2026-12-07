
import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "expenses.csv")


def read_expenses():
    expenses = []

    if not os.path.exists(FILE_NAME):
        print("Expenses file not found!")
        return expenses

    with open(FILE_NAME, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)

        header = next(reader, None)

        for row in reader:
            if not row:
                continue

            if row[0].strip().lower() == "date":
                continue

            if len(row) != 4:
                continue

            expense = {
                "date": row[0].strip(),
                "category": row[1].strip(),
                "description": row[2].strip(),
                "amount": row[3].strip()
            }

            expenses.append(expense)

    return expenses


def save_expenses(expenses):
    fieldnames = ["date", "category", "description", "amount"]

    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(expenses)


def add_expense(expense):
    expenses = read_expenses()
    expenses.append(expense)
    save_expenses(expenses)


def delete_expense(row_number):
    expenses = read_expenses()

    if 1 <= row_number <= len(expenses):
        deleted_expense = expenses.pop(row_number - 1)
        save_expenses(expenses)
        return deleted_expense

    return None
