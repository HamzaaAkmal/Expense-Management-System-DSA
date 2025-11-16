# This file handles saving and loading data from the JSON file
# It reads expenses from the file and writes them back

import json
import os
from typing import List
from models import Expense


class DataLayer:
    # This class handles all file operations
    
    def __init__(self, filename: str = "expenses.json"):
        self.filename = filename  # Name of the file where we store expenses
    
    def load_expenses(self) -> List[Expense]:
        # Load all expenses from the JSON file
        # Returns a list of Expense objects
        
        # If file doesn't exist, return empty list
        if not os.path.exists(self.filename):
            return []
        
        try:
            # Open the file and read the JSON data
            with open(self.filename, 'r', encoding='utf-8') as file:
                data = json.load(file)
                # Convert each dictionary to an Expense object
                expenses = [Expense.from_dict(exp_dict) for exp_dict in data]
                return expenses
        except (json.JSONDecodeError, FileNotFoundError):
            # If there's an error reading the file, return empty list
            return []
    
    def save_expenses(self, expenses: List[Expense]) -> bool:
        # Save all expenses to the JSON file
        # Returns True if successful, False if there was an error
        
        try:
            # Convert all Expense objects to dictionaries
            data = [expense.to_dict() for expense in expenses]
            # Write to the JSON file
            with open(self.filename, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving expenses: {e}")
            return False
    
    def backup_expenses(self, expenses: List[Expense], backup_filename: str = "expenses_backup.json") -> bool:
        # Create a backup copy of all expenses
        
        try:
            data = [expense.to_dict() for expense in expenses]
            with open(backup_filename, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error creating backup: {e}")
            return False
