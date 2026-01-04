Personal Expense Tracker & Analyzer (Python)

Project Description 
This Python project is a personal expense tracker and analyzer that helps users record, organize, and analyze daily expenses. 
It provides a menu-driven interface where users can add expenses, view all recorded expenses, and analyze their spending habits, including total and category-wise expenses. 
All data is saved to a CSV file to ensure persistence between program runs. 
The project demonstrates practical applications of Python, including classes and objects, file handling, data validation, and basic data analysis.

Features 
Add new expenses with date, category, amount, and description 
View all recorded expenses in a readable format

Analyze expenses:
    Total spending
    Category-wise spending breakdown
    Prevents invalid inputs (e.g., negative amounts, incorrect date formats)
Saves data to a CSV file and reloads it automatically on startup
Modular design with separate files for logic, file handling, and user interface

Files/Description
File:- main.py 
Description:- Main program with a menu-driven interface. Runs the application. 
File:- Expense_manager.py 
Description:- Contains classes Expense and ExpenseManager for managing and analyzing expenses. 
File:- file_handler.py 
Description:- Handles saving and loading expenses to/from a CSV file for data persistence.

How to Run

Make sure Python 3.9+ is installed on your system.
Place all three files (main.py, Expense_manager.py, file_handler.py) in the same folder.
Open a terminal in that folder and run: python main.py
Follow the menu prompts to: Add expenses, View all expenses, Analyze expenses, Exit (data will be saved automatically)
Learning Outcomes: Practical understanding of Python classes and objects, File operations (read/write CSV files), Input validation and error handling, implementing menu-driven programs performing basic data analysis in Python

Future Improvements 
Add monthly or weekly analysis 
Implement GUI interface for better usability 
Add graphs for spending patterns 
Include export options to Excel or PDF
