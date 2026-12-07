
import datetime
from storage import read_expenses, add_expense, delete_expense
from reports import total_per_category, total_per_month, biggest_expense, daily_average

CATEGORIES = ["Food", "Transport", "Bills", "Education", "Other"]


def add_new_expense():
    print("\n--- Add New Expense ---")

    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.datetime.strptime(date, "%Y-%m-%d")

        if len(date) != 10:
            raise ValueError

    except ValueError:
        print("Invalid date! Please use YYYY-MM-DD format.")
        return

    category = input("Enter category (Food, Transport, Bills, Education, Other): ").title()

    if category not in CATEGORIES:
        print("Invalid category!")
        return

    description = input("Enter description: ").strip()

    if not description:
        print("Description cannot be empty!")
        return

    try:
        amount = float(input("Enter amount in PKR: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Invalid amount! Please enter a number.")
        return

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": str(amount)
    }

    add_expense(expense)
    print("Expense added successfully!")


def list_expenses(expenses):
    if not expenses:
        print("No expenses found!")
        return

    print("\n--- Expense List ---")

    for number, expense in enumerate(expenses, start=1):
        print(
            f"{number}. {expense['date']} | "
            f"{expense['category']} | "
            f"{expense['description']} | "
            f"PKR {float(expense['amount']):.2f}"
        )


def filter_by_month():
    month = input("Enter month (YYYY-MM): ")

    try:
        datetime.datetime.strptime(month, "%Y-%m")

        if len(month) != 7:
            raise ValueError

    except ValueError:
        print("Invalid month format!")
        return

    expenses = read_expenses()

    filtered = [
        expense for expense in expenses
        if expense["date"].startswith(month)
    ]

    list_expenses(filtered)


def filter_by_category():
    category = input("Enter category: ").title()

    if category not in CATEGORIES:
        print("Invalid category!")
        return

    expenses = read_expenses()

    filtered = [
        expense for expense in expenses
        if expense["category"] == category
    ]

    list_expenses(filtered)


def show_reports():
    expenses = read_expenses()

    if not expenses:
        print("No expenses available for reports!")
        return

    print("\n--- Expense Reports ---")

    print("\nTotal Per Category:")

    for category, total in total_per_category(expenses).items():
        print(f"{category}: PKR {total:.2f}")

    print("\nTotal Per Month:")

    for month, total in total_per_month(expenses).items():
        print(f"{month}: PKR {total:.2f}")

    biggest = biggest_expense(expenses)

    print("\nBiggest Expense:")
    print(
        f"{biggest['description']} - "
        f"PKR {float(biggest['amount']):.2f}"
    )

    month = input("\nEnter month for daily average (YYYY-MM): ")

    try:
        datetime.datetime.strptime(month, "%Y-%m")

        if len(month) != 7:
            raise ValueError

    except ValueError:
        print("Invalid month format!")
        return

    average = daily_average(expenses, month)

    print(f"Daily Average for {month}: PKR {average:.2f}")


def remove_expense():
    expenses = read_expenses()

    list_expenses(expenses)

    if not expenses:
        return

    try:
        row_number = int(input("\nEnter row number to delete: "))

        deleted = delete_expense(row_number)

        if deleted:
            print("Expense deleted successfully!")
        else:
            print("Invalid row number!")

    except ValueError:
        print("Please enter a valid row number!")


def main():
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. List All Expenses")
        print("3. Filter by Month")
        print("4. Filter by Category")
        print("5. View Reports")
        print("6. Delete Expense")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_new_expense()

        elif choice == "2":
            list_expenses(read_expenses())

        elif choice == "3":
            filter_by_month()

        elif choice == "4":
            filter_by_category()

        elif choice == "5":
            show_reports()

        elif choice == "6":
            remove_expense()

        elif choice == "7":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1-7.")


if __name__ == "__main__":
    main()
