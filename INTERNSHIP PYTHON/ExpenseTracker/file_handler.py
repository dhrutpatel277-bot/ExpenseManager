# This file handles saving and loading expense data to/from a CSV file.
import csv # Import statement To load CSV file

from expense_manager import Expense


FILE_NAME = "expenses.csv"

# - Takes a list of Expense objects.
# - Saves the data into a CSV file named 'expenses.csv'.
# - Ensures data persistence between program runs.
def save_expenses(expenses):
    with open(FILE_NAME, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["date", "category", "amount", "description"])
        for exp in expenses:
            writer.writerow([exp.date, exp.category, exp.amount, exp.description])

# - Loads expense data from 'expenses.csv' if it exists.
# - Converts each row into an Expense object.
# - Returns a list of Expense objects.
# - Handles FileNotFoundError if the file does not exist.

def load_expenses():
    expenses = []
    try:
        with open(FILE_NAME, mode="r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                expenses.append(
                    Expense(
                        row["date"],
                        row["category"],
                        float(row["amount"]),
                        row["description"]
                    )
                )
    except FileNotFoundError:
        pass
    return expenses

# Purpose:
# - Ensures that expenses are saved permanently and can be reloaded when the program starts.
# - Separates file operations from main expense logic for cleaner code.