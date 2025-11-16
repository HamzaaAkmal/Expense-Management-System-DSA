# This file contains all the data structures we need for our expense manager
# We have: Expense class, Binary Search Tree, Stack, and Queue

from datetime import datetime
from collections import deque
from typing import Optional, List


class Expense:
    # This class represents one expense
    # Each expense has: id, date, category, amount, and description
    
    _id_counter = 0  # This helps us generate unique IDs automatically
    
    def __init__(self, date: str, category: str, amount: float, description: str, expense_id: Optional[int] = None):
        # If no ID is given, create a new one automatically
        if expense_id is None:
            Expense._id_counter += 1
            self.id = Expense._id_counter
        else:
            # If ID is given (loading from file), use it
            self.id = expense_id
            Expense._id_counter = max(Expense._id_counter, expense_id)
        
        # Store all the expense details
        self.date = date
        self.category = category
        self.amount = amount
        self.description = description
    
    def to_dict(self):
        # Convert this expense to a dictionary so we can save it to JSON
        return {
            'id': self.id,
            'date': self.date,
            'category': self.category,
            'amount': self.amount,
            'description': self.description
        }
    
    @staticmethod
    def from_dict(data: dict):
        # Create an Expense object from a dictionary (when loading from JSON)
        return Expense(
            date=data['date'],
            category=data['category'],
            amount=data['amount'],
            description=data['description'],
            expense_id=data.get('id')
        )
    
    def __repr__(self):
        return f"Expense(id={self.id}, date={self.date}, category={self.category}, amount={self.amount})"


# BINARY SEARCH TREE (BST)
# This is a tree where smaller amounts go left, larger amounts go right
# This makes searching by amount very fast

class BSTNode:
    # Each node in the tree holds one expense
    def __init__(self, expense: Expense):
        self.expense = expense
        self.left: Optional[BSTNode] = None  # Left child (smaller amounts)
        self.right: Optional[BSTNode] = None  # Right child (larger amounts)


class BinarySearchTree:
    # The BST organizes expenses by their amount
    # Smaller amounts on left, larger on right
    
    def __init__(self):
        self.root: Optional[BSTNode] = None  # Start with empty tree
    
    def insert(self, expense: Expense):
        # Add a new expense to the tree
        if self.root is None:
            self.root = BSTNode(expense)  # First expense becomes root
        else:
            self._insert_recursive(self.root, expense)
    
    def _insert_recursive(self, node: BSTNode, expense: Expense):
        # Helper function to find the right place for the expense
        if expense.amount <= node.expense.amount:
            # Go left if amount is smaller or equal
            if node.left is None:
                node.left = BSTNode(expense)
            else:
                self._insert_recursive(node.left, expense)
        else:
            # Go right if amount is larger
            if node.right is None:
                node.right = BSTNode(expense)
            else:
                self._insert_recursive(node.right, expense)
    
    def inorder_traversal(self) -> List[Expense]:
        # Get all expenses sorted by amount (smallest to largest)
        # This is the special property of BST!
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node: Optional[BSTNode], result: List[Expense]):
        # Visit left, then current, then right
        # This gives us sorted order
        if node is not None:
            self._inorder_recursive(node.left, result)  # Get smaller amounts first
            result.append(node.expense)  # Then this expense
            self._inorder_recursive(node.right, result)  # Then larger amounts
    
    def search(self, amount: float) -> List[Expense]:
        # Find all expenses with a specific amount
        result = []
        self._search_recursive(self.root, amount, result)
        return result
    
    def _search_recursive(self, node: Optional[BSTNode], amount: float, result: List[Expense]):
        # Search through the tree
        if node is None:
            return  # Reached end of branch
        
        if node.expense.amount == amount:
            # Found it!
            result.append(node.expense)
            # Keep searching in case there are more with same amount
            self._search_recursive(node.left, amount, result)
            self._search_recursive(node.right, amount, result)
        elif amount < node.expense.amount:
            # Amount is smaller, search left
            self._search_recursive(node.left, amount, result)
        else:
            # Amount is larger, search right
            self._search_recursive(node.right, amount, result)
    
    def delete(self, expense_id: int) -> bool:
        # Remove an expense from the tree by its ID
        self.root, deleted = self._delete_recursive(self.root, expense_id)
        return deleted
    
    def _delete_recursive(self, node: Optional[BSTNode], expense_id: int):
        # Find and delete the expense
        if node is None:
            return None, False  # Not found
        
        deleted = False
        
        if node.expense.id == expense_id:
            # Found it! Now delete it
            
            # Case 1: No children - just remove it
            if node.left is None and node.right is None:
                return None, True
            
            # Case 2: One child - replace with that child
            if node.left is None:
                return node.right, True
            if node.right is None:
                return node.left, True
            
            # Case 3: Two children - replace with next larger value
            successor = self._find_min(node.right)
            node.expense = successor.expense
            node.right, deleted = self._delete_recursive(node.right, successor.expense.id)
            return node, True
        
        # Keep searching
        node.left, deleted_left = self._delete_recursive(node.left, expense_id)
        if deleted_left:
            return node, True
        
        node.right, deleted_right = self._delete_recursive(node.right, expense_id)
        return node, deleted_right
    
    def _find_min(self, node: BSTNode) -> BSTNode:
        # Find the smallest value in a subtree (keep going left)
        current = node
        while current.left is not None:
            current = current.left
        return current
    
    def clear(self):
        # Remove everything from the tree
        self.root = None


# STACK DATA STRUCTURE
# Stack works like a stack of plates - Last In, First Out (LIFO)
# We use this for the undo feature

class UndoStack:
    # Stack stores our actions so we can undo them
    
    def __init__(self):
        self.stack: List[dict] = []  # Empty stack to start
    
    def push(self, action: dict):
        # Add an action to the top of the stack
        self.stack.append(action)
    
    def pop(self) -> Optional[dict]:
        # Remove and return the last action (for undo)
        if not self.is_empty():
            return self.stack.pop()
        return None
    
    def peek(self) -> Optional[dict]:
        # Look at the top action without removing it
        if not self.is_empty():
            return self.stack[-1]
        return None
    
    def is_empty(self) -> bool:
        # Check if there are any actions to undo
        return len(self.stack) == 0
    
    def size(self) -> int:
        # How many actions are in the stack
        return len(self.stack)
    
    def clear(self):
        # Remove all actions from stack
        self.stack.clear()


# QUEUE DATA STRUCTURE
# Queue works like a line at a store - First In, First Out (FIFO)
# We use this to track recent expenses

class RecentExpensesQueue:
    # This queue keeps the last 10 expenses
    # When full, oldest expense is removed automatically
    
    def __init__(self, max_size: int = 10):
        self.queue: deque = deque(maxlen=max_size)  # Special queue with size limit
        self.max_size = max_size
    
    def enqueue(self, expense: Expense):
        # Add a new expense to the queue
        # If queue is full, oldest one is removed automatically
        self.queue.append(expense)
    
    def get_recent(self) -> List[Expense]:
        # Get recent expenses with newest first
        return list(reversed(self.queue))
    
    def clear(self):
        # Empty the queue
        self.queue.clear()
    
    def size(self) -> int:
        # How many expenses are in the queue
        return len(self.queue)
