"""
Data Models and Data Structures Module
Contains: Expense class, Binary Search Tree, Stack, Queue implementations
"""

from datetime import datetime
from collections import deque
from typing import Optional, List


class Expense:
    """
    Expense Model - represents a single expense entry
    Attributes:
        - date: date of expense
        - category: expense category
        - amount: expense amount
        - description: expense description
        - id: unique identifier
    """
    _id_counter = 0
    
    def __init__(self, date: str, category: str, amount: float, description: str, expense_id: Optional[int] = None):
        if expense_id is None:
            Expense._id_counter += 1
            self.id = Expense._id_counter
        else:
            self.id = expense_id
            Expense._id_counter = max(Expense._id_counter, expense_id)
        
        self.date = date
        self.category = category
        self.amount = amount
        self.description = description
    
    def to_dict(self):
        """Convert expense to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'date': self.date,
            'category': self.category,
            'amount': self.amount,
            'description': self.description
        }
    
    @staticmethod
    def from_dict(data: dict):
        """Create Expense object from dictionary"""
        return Expense(
            date=data['date'],
            category=data['category'],
            amount=data['amount'],
            description=data['description'],
            expense_id=data.get('id')
        )
    
    def __repr__(self):
        return f"Expense(id={self.id}, date={self.date}, category={self.category}, amount={self.amount})"


# ========== BINARY SEARCH TREE IMPLEMENTATION ==========

class BSTNode:
    """Node for Binary Search Tree - stores expense sorted by amount"""
    def __init__(self, expense: Expense):
        self.expense = expense
        self.left: Optional[BSTNode] = None
        self.right: Optional[BSTNode] = None


class BinarySearchTree:
    """
    Binary Search Tree - organizes expenses by amount
    Key: expense amount
    Operations: insert, search, delete, inorder traversal
    """
    def __init__(self):
        self.root: Optional[BSTNode] = None
    
    def insert(self, expense: Expense):
        """Insert expense into BST based on amount"""
        if self.root is None:
            self.root = BSTNode(expense)
        else:
            self._insert_recursive(self.root, expense)
    
    def _insert_recursive(self, node: BSTNode, expense: Expense):
        """Helper method for recursive insertion"""
        if expense.amount <= node.expense.amount:
            if node.left is None:
                node.left = BSTNode(expense)
            else:
                self._insert_recursive(node.left, expense)
        else:
            if node.right is None:
                node.right = BSTNode(expense)
            else:
                self._insert_recursive(node.right, expense)
    
    def inorder_traversal(self) -> List[Expense]:
        """Return expenses in sorted order (ascending by amount)"""
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node: Optional[BSTNode], result: List[Expense]):
        """Helper method for inorder traversal"""
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.expense)
            self._inorder_recursive(node.right, result)
    
    def search(self, amount: float) -> List[Expense]:
        """Search for expenses with specific amount"""
        result = []
        self._search_recursive(self.root, amount, result)
        return result
    
    def _search_recursive(self, node: Optional[BSTNode], amount: float, result: List[Expense]):
        """Helper method for searching"""
        if node is None:
            return
        
        if node.expense.amount == amount:
            result.append(node.expense)
            # Check both subtrees for duplicates
            self._search_recursive(node.left, amount, result)
            self._search_recursive(node.right, amount, result)
        elif amount < node.expense.amount:
            self._search_recursive(node.left, amount, result)
        else:
            self._search_recursive(node.right, amount, result)
    
    def delete(self, expense_id: int) -> bool:
        """Delete expense by ID from BST"""
        self.root, deleted = self._delete_recursive(self.root, expense_id)
        return deleted
    
    def _delete_recursive(self, node: Optional[BSTNode], expense_id: int):
        """Helper method for deletion"""
        if node is None:
            return None, False
        
        deleted = False
        
        if node.expense.id == expense_id:
            # Case 1: Node with no children
            if node.left is None and node.right is None:
                return None, True
            
            # Case 2: Node with one child
            if node.left is None:
                return node.right, True
            if node.right is None:
                return node.left, True
            
            # Case 3: Node with two children
            # Find inorder successor (minimum in right subtree)
            successor = self._find_min(node.right)
            node.expense = successor.expense
            node.right, deleted = self._delete_recursive(node.right, successor.expense.id)
            return node, True
        
        # Recursively search in both subtrees
        node.left, deleted_left = self._delete_recursive(node.left, expense_id)
        if deleted_left:
            return node, True
        
        node.right, deleted_right = self._delete_recursive(node.right, expense_id)
        return node, deleted_right
    
    def _find_min(self, node: BSTNode) -> BSTNode:
        """Find node with minimum value in subtree"""
        current = node
        while current.left is not None:
            current = current.left
        return current
    
    def clear(self):
        """Clear the entire BST"""
        self.root = None


# ========== STACK IMPLEMENTATION ==========

class UndoStack:
    """
    Stack for undo operations
    Stores actions that can be undone (add, delete, update)
    """
    def __init__(self):
        self.stack: List[dict] = []
    
    def push(self, action: dict):
        """Push an action onto the stack"""
        self.stack.append(action)
    
    def pop(self) -> Optional[dict]:
        """Pop and return the last action"""
        if not self.is_empty():
            return self.stack.pop()
        return None
    
    def peek(self) -> Optional[dict]:
        """View the top action without removing it"""
        if not self.is_empty():
            return self.stack[-1]
        return None
    
    def is_empty(self) -> bool:
        """Check if stack is empty"""
        return len(self.stack) == 0
    
    def size(self) -> int:
        """Get stack size"""
        return len(self.stack)
    
    def clear(self):
        """Clear the stack"""
        self.stack.clear()


# ========== QUEUE IMPLEMENTATION ==========

class RecentExpensesQueue:
    """
    Queue for recent transactions
    Uses deque for efficient operations
    Maintains the last N expenses
    """
    def __init__(self, max_size: int = 10):
        self.queue: deque = deque(maxlen=max_size)
        self.max_size = max_size
    
    def enqueue(self, expense: Expense):
        """Add expense to queue"""
        self.queue.append(expense)
    
    def get_recent(self) -> List[Expense]:
        """Get all recent expenses (newest first)"""
        return list(reversed(self.queue))
    
    def clear(self):
        """Clear the queue"""
        self.queue.clear()
    
    def size(self) -> int:
        """Get queue size"""
        return len(self.queue)
