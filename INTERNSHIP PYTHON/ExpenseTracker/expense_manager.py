# This file defines the main classes and logic for managing personal expenses.
from datetime import datetime

#- Represents a single expense with date, category, amount, and description.
# - Overrides __str__ method to display expense in a readable format.
class Expense:
    def __init__(self, date, category, amount, description):
        self.date = date
        self.category = category
        self.amount = amount
        self.description = description

    def __str__(self):
        return f"{self.date} | {self.category} | ${self.amount:.2f} | {self.description}"

# - Manages a collection of Expense objects.
# - Provides methods to:
# - Add a new expense (with validation to prevent negative amounts)
# - Retrieve all expenses
# - Calculate total expenses
# - Calculate category-wise expenses

class ExpenseManager:
    def __init__(self):
        self.expenses = []

    def add_expense(self, date, category, amount, description):
        if amount < 0:
            raise ValueError("Amount cannot be negative.")
        expense = Expense(date, category, amount, description)
        self.expenses.append(expense)

    def get_all_expenses(self):
        return self.expenses

    def total_expense(self):
        return sum(exp.amount for exp in self.expenses)

    def category_wise_expense(self):
        summary = {}
        for exp in self.expenses:
            summary[exp.category] = summary.get(exp.category, 0) + exp.amount
        return summary

# Purpose:
# - Handles all operations related to expense data and analysis.
# - Keeps the data structured and organized for further use.