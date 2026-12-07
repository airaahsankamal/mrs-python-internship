
 Expense Tracker with CSV Files
 Project Description

This is a Python-based Expense Tracker that helps users manage their daily expenses. It stores expense records in a CSV file and provides different reports to understand spending.

 Features

- Add a new expense.
- View all expenses.
- Filter expenses by month.
- Filter expenses by category.
- View total expenses per category.
- View total expenses per month.
- Find the biggest expense.
- Calculate daily average spending.
- Delete an expense using its row number.
- Validate dates, categories, and amounts.

Project Structure

```text
week-03-task-1-expense-csv/
│
├── main.py
├── storage.py
├── reports.py
├── expenses.csv
└── README.md
```

 Technologies Used

- Python
- CSV module
- Datetime module
- OS module

How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run this command:

```bash
python main.py
```

4. Select an option from the menu.

Expense Categories

- Food
- Transport
- Bills
- Education
- Other

Sample Report

The project includes sample expenses from November and December 2026.

Total Per Category

| Category | Total |
|---|---:|
| Food | PKR 12,400 |
| Transport | PKR 5,000 |
| Bills | PKR 16,300 |
| Education | PKR 10,700 |
| Other | PKR 6,700 |

 Total Per Month

| Month | Total |
|---|---:|
| November 2026 | PKR 29,300 |
| December 2026 | PKR 21,800 |

Biggest Expense

PKR 5,000

Daily Average for November 2026

PKR 1,953.33

What I Learned

Through this project, I practised:

- Reading and writing data using CSV files.
- Creating and using Python functions.
- Working with dictionaries and lists.
- Handling user input and errors.
- Validating dates using the datetime module.
- Filtering and calculating expense records.
- Organizing a Python project into multiple files.
- Using functions from one Python file in another.

Conclusion

This project helped me understand how to build a simple data management application using Python and CSV file storage.
