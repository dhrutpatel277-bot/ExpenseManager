#This is the main program file that provides a menu-driven interface for users.

from expense_manager import ExpenseManager
from file_handler import save_expenses, load_expenses
from datetime import datetime

#Displays a menu with options:
# - Add Expense
# - View Expenses
# - Analyze Expenses
# - Exit
def display_menu():
    print("\n--- Personal Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Analyze Expenses")
    print("4. Exit")


# 
def main():
    manager = ExpenseManager()
    manager.expenses = load_expenses()

    while True:
        display_menu()
        choice = input("Choose an option (1-4): ")

        # - Add Expense:
        # - Prompts user for date, category, amount, and description.
        # - Validates inputs (e.g., date format, non-negative amount).
        # - Adds the expense to the ExpenseManager.
        if choice == "1":
            try:
                date = input("Enter date (YYYY-MM-DD): ")
                datetime.strptime(date, "%Y-%m-%d")  # validation

                category = input("Enter category: ")
                amount = float(input("Enter amount: "))
                description = input("Enter description: ")

                manager.add_expense(date, category, amount, description)
                print("Expense added successfully!")

            except ValueError as e:
                print("Error:", e)

        # View Expenses:
        # - Displays all recorded expenses in a readable format.
        elif choice == "2":
            expenses = manager.get_all_expenses()
            if not expenses:
                print("No expenses recorded.")
            else:
                for exp in expenses:
                    print(exp)

        # Analyze Expenses:
        # - Shows total expense amount.
        # - Shows category-wise breakdown of expenses.
        elif choice == "3":
            print(f"\nTotal Expense: ${manager.total_expense():.2f}")
            print("Category-wise Expense:")
            for category, amount in manager.category_wise_expense().items():
                print(f"{category}: ${amount:.2f}")
        # Exit:
        # - Saves all expenses to the CSV file.
        # - Ensures no data is lost before program terminates.
        elif choice == "4":
            save_expenses(manager.get_all_expenses())
            print("Data saved. Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1–4.")

 # This ensures That program starts only when you run this file directly, 
 # not when it’s imported elsewhere.
 
if __name__ == "__main__":
    main()  # runs menu only when we execute main.py

# Purpose:
# - Provides a simple, interactive interface for managing daily expenses.
# - Demonstrates real-world use of Python concepts:
# - Classes and objects
# - File handling
# - Data validation
# - Menu-driven programs
# - Basic data analysis