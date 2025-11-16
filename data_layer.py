"""
Data Layer Module
Handles all file I/O operations with JSON
Responsibilities: Save and load expenses from expenses.json
"""

import json
import os
from typing import List
from models import Expense


class DataLayer:
    """
    Data Layer - handles persistence using JSON file
    """
    def __init__(self, filename: str = "expenses.json"):
        self.filename = filename
    
    def load_expenses(self) -> List[Expense]:
        """
        Load expenses from JSON file
        Returns: List of Expense objects
        """
        if not os.path.exists(self.filename):
            return []
        
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                data = json.load(file)
                expenses = [Expense.from_dict(exp_dict) for exp_dict in data]
                return expenses
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def save_expenses(self, expenses: List[Expense]) -> bool:
        """
        Save expenses to JSON file
        Args: List of Expense objects
        Returns: True if successful, False otherwise
        """
        try:
            data = [expense.to_dict() for expense in expenses]
            with open(self.filename, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving expenses: {e}")
            return False
    
    def backup_expenses(self, expenses: List[Expense], backup_filename: str = "expenses_backup.json") -> bool:
        """
        Create a backup of expenses
        """
        try:
            data = [expense.to_dict() for expense in expenses]
            with open(backup_filename, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error creating backup: {e}")
            return False
