"""
Logic Layer Module
Contains all business logic and operations
Responsibilities:
- CRUD operations
- Filtering, Sorting, Searching
- BST operations
- Heap operations (top expenses)
- Undo stack management
- Recent queue management
- Summary and analytics
"""

import heapq
from datetime import datetime
from typing import List, Dict, Optional, Tuple
from collections import defaultdict
from models import Expense, BinarySearchTree, UndoStack, RecentExpensesQueue
from data_layer import DataLayer


class LogicLayer:
    """
    Logic Layer - core business logic
    Manages all data structures and operations
    """
    def __init__(self):
        # Primary storage
        self.expenses: List[Expense] = []
        
        # Dictionary: category -> list of expenses
        self.category_dict: Dict[str, List[Expense]] = defaultdict(list)
        
        # Binary Search Tree (key: amount)
        self.bst = BinarySearchTree()
        
        # Undo stack
        self.undo_stack = UndoStack()
        
        # Recent expenses queue
        self.recent_queue = RecentExpensesQueue(max_size=10)
        
        # Data layer
        self.data_layer = DataLayer()
        
        # Load existing data
        self.load_all_expenses()
    
    # ========== DATA PERSISTENCE ==========
    
    def load_all_expenses(self):
        """Load expenses from file and populate all data structures"""
        self.expenses = self.data_layer.load_expenses()
        self._rebuild_all_structures()
    
    def save_all_expenses(self):
        """Save all expenses to file"""
        return self.data_layer.save_expenses(self.expenses)
    
    def _rebuild_all_structures(self):
        """Rebuild all data structures from expenses list"""
        # Clear all structures
        self.category_dict.clear()
        self.bst.clear()
        self.recent_queue.clear()
        
        # Rebuild
        for expense in self.expenses:
            self.category_dict[expense.category].append(expense)
            self.bst.insert(expense)
            self.recent_queue.enqueue(expense)
    
    # ========== CRUD OPERATIONS ==========
    
    def add_expense(self, date: str, category: str, amount: float, description: str) -> Expense:
        """
        Add a new expense
        Updates: list, dict, BST, queue, saves to file, pushes to undo stack
        """
        expense = Expense(date, category, amount, description)
        
        # Add to list
        self.expenses.append(expense)
        
        # Add to category dictionary
        self.category_dict[category].append(expense)
        
        # Add to BST
        self.bst.insert(expense)
        
        # Add to recent queue
        self.recent_queue.enqueue(expense)
        
        # Push to undo stack
        self.undo_stack.push({
            'action': 'add',
            'expense': expense
        })
        
        # Save to file
        self.save_all_expenses()
        
        return expense
    
    def update_expense(self, expense_id: int, date: str, category: str, amount: float, description: str) -> bool:
        """
        Update an existing expense
        Returns True if successful, False if expense not found
        """
        # Find expense
        expense = self._find_expense_by_id(expense_id)
        if expense is None:
            return False
        
        # Save old state for undo
        old_expense = Expense(expense.date, expense.category, expense.amount, expense.description, expense.id)
        
        # Update expense
        expense.date = date
        expense.category = category
        expense.amount = amount
        expense.description = description
        
        # Rebuild structures (necessary due to BST and category dict changes)
        self._rebuild_all_structures()
        
        # Push to undo stack
        self.undo_stack.push({
            'action': 'update',
            'old_expense': old_expense,
            'new_expense': expense
        })
        
        # Save to file
        self.save_all_expenses()
        
        return True
    
    def delete_expense(self, expense_id: int) -> bool:
        """
        Delete an expense by ID
        Returns True if successful, False if expense not found
        """
        # Find expense
        expense = self._find_expense_by_id(expense_id)
        if expense is None:
            return False
        
        # Save for undo
        deleted_expense = Expense(expense.date, expense.category, expense.amount, expense.description, expense.id)
        
        # Remove from list
        self.expenses = [e for e in self.expenses if e.id != expense_id]
        
        # Rebuild structures
        self._rebuild_all_structures()
        
        # Push to undo stack
        self.undo_stack.push({
            'action': 'delete',
            'expense': deleted_expense
        })
        
        # Save to file
        self.save_all_expenses()
        
        return True
    
    def _find_expense_by_id(self, expense_id: int) -> Optional[Expense]:
        """Helper method to find expense by ID"""
        for expense in self.expenses:
            if expense.id == expense_id:
                return expense
        return None
    
    # ========== UNDO OPERATION ==========
    
    def undo_last_action(self) -> Tuple[bool, str]:
        """
        Undo the last action
        Returns: (success: bool, message: str)
        """
        if self.undo_stack.is_empty():
            return False, "No actions to undo"
        
        action = self.undo_stack.pop()
        
        if action['action'] == 'add':
            # Undo add = delete the expense
            expense = action['expense']
            self.expenses = [e for e in self.expenses if e.id != expense.id]
            self._rebuild_all_structures()
            self.save_all_expenses()
            return True, f"Undone: Added expense (PKR{expense.amount})"
        
        elif action['action'] == 'delete':
            # Undo delete = add the expense back
            expense = action['expense']
            self.expenses.append(expense)
            self._rebuild_all_structures()
            self.save_all_expenses()
            return True, f"Undone: Deleted expense (PKR{expense.amount})"
        
        elif action['action'] == 'update':
            # Undo update = restore old expense
            old_expense = action['old_expense']
            expense = self._find_expense_by_id(old_expense.id)
            if expense:
                expense.date = old_expense.date
                expense.category = old_expense.category
                expense.amount = old_expense.amount
                expense.description = old_expense.description
                self._rebuild_all_structures()
                self.save_all_expenses()
                return True, f"Undone: Updated expense (PKR{expense.amount})"
        
        return False, "Unknown action"
    
    # ========== VIEW OPERATIONS ==========
    
    def get_all_expenses(self) -> List[Expense]:
        """Get all expenses"""
        return self.expenses
    
    def get_expenses_by_category(self, category: str) -> List[Expense]:
        """Get expenses for a specific category using dictionary"""
        return self.category_dict.get(category, [])
    
    def get_all_categories(self) -> List[str]:
        """Get all unique categories"""
        return list(self.category_dict.keys())
    
    def get_recent_expenses(self) -> List[Expense]:
        """Get recent expenses from queue"""
        return self.recent_queue.get_recent()
    
    # ========== FILTERING ==========
    
    def filter_by_date_range(self, start_date: str, end_date: str) -> List[Expense]:
        """Filter expenses by date range"""
        filtered = []
        for expense in self.expenses:
            if start_date <= expense.date <= end_date:
                filtered.append(expense)
        return filtered
    
    def filter_by_amount_range(self, min_amount: float, max_amount: float) -> List[Expense]:
        """Filter expenses by amount range"""
        return [e for e in self.expenses if min_amount <= e.amount <= max_amount]
    
    def filter_by_category(self, category: str) -> List[Expense]:
        """Filter expenses by category"""
        return self.category_dict.get(category, [])
    
    # ========== SEARCHING ==========
    
    def search_by_keyword(self, keyword: str) -> List[Expense]:
        """Search expenses by keyword in description (case-insensitive)"""
        keyword = keyword.lower()
        return [e for e in self.expenses if keyword in e.description.lower()]
    
    def search_by_amount(self, amount: float) -> List[Expense]:
        """Search expenses by exact amount using BST"""
        return self.bst.search(amount)
    
    # ========== SORTING ==========
    
    def sort_by_amount(self, ascending: bool = True) -> List[Expense]:
        """Sort expenses by amount"""
        return sorted(self.expenses, key=lambda e: e.amount, reverse=not ascending)
    
    def sort_by_date(self, ascending: bool = True) -> List[Expense]:
        """Sort expenses by date"""
        return sorted(self.expenses, key=lambda e: e.date, reverse=not ascending)
    
    def get_bst_sorted_expenses(self) -> List[Expense]:
        """Get expenses sorted by amount using BST inorder traversal"""
        return self.bst.inorder_traversal()
    
    # ========== HEAP OPERATIONS ==========
    
    def get_top_expenses(self, n: int = 5) -> List[Expense]:
        """Get top N highest expenses using max heap"""
        if not self.expenses:
            return []
        
        # Create max heap (negate amounts for max heap behavior)
        heap = [(-expense.amount, expense) for expense in self.expenses]
        heapq.heapify(heap)
        
        # Extract top N
        top = []
        for _ in range(min(n, len(heap))):
            _, expense = heapq.heappop(heap)
            top.append(expense)
        
        return top
    
    def get_lowest_expenses(self, n: int = 5) -> List[Expense]:
        """Get top N lowest expenses using min heap"""
        if not self.expenses:
            return []
        
        # Create min heap
        heap = [(expense.amount, expense) for expense in self.expenses]
        heapq.heapify(heap)
        
        # Extract top N
        lowest = []
        for _ in range(min(n, len(heap))):
            _, expense = heapq.heappop(heap)
            lowest.append(expense)
        
        return lowest
    
    # ========== SUMMARY & ANALYTICS ==========
    
    def get_total_expenses(self) -> float:
        """Calculate total of all expenses"""
        return sum(e.amount for e in self.expenses)
    
    def get_category_totals(self) -> Dict[str, float]:
        """Get total expenses per category"""
        totals = {}
        for category, expenses in self.category_dict.items():
            totals[category] = sum(e.amount for e in expenses)
        return totals
    
    def get_monthly_summary(self) -> Dict[str, float]:
        """Get total expenses per month (YYYY-MM format)"""
        monthly = defaultdict(float)
        for expense in self.expenses:
            month_key = expense.date[:7]  # Extract YYYY-MM
            monthly[month_key] += expense.amount
        return dict(monthly)
    
    def get_highest_expense(self) -> Optional[Expense]:
        """Get the single highest expense"""
        if not self.expenses:
            return None
        return max(self.expenses, key=lambda e: e.amount)
    
    def get_lowest_expense(self) -> Optional[Expense]:
        """Get the single lowest expense"""
        if not self.expenses:
            return None
        return min(self.expenses, key=lambda e: e.amount)
    
    def get_statistics(self) -> Dict:
        """Get comprehensive statistics"""
        if not self.expenses:
            return {
                'total': 0,
                'count': 0,
                'average': 0,
                'highest': None,
                'lowest': None,
                'categories': 0
            }
        
        total = self.get_total_expenses()
        count = len(self.expenses)
        
        return {
            'total': total,
            'count': count,
            'average': total / count if count > 0 else 0,
            'highest': self.get_highest_expense(),
            'lowest': self.get_lowest_expense(),
            'categories': len(self.category_dict)
        }
