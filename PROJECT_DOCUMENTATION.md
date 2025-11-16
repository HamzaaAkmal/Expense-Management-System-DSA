# 📚 Expense Management System - Complete Technical Documentation

## Table of Contents
1. [Architecture Overview](#architecture-overview)
2. [Data Structures Deep Dive](#data-structures-deep-dive)
3. [Algorithm Analysis](#algorithm-analysis)
4. [Module Connections](#module-connections)
5. [Data Flow Diagrams](#data-flow-diagrams)
6. [Implementation Details](#implementation-details)

---

## 1. Architecture Overview

### Three-Layer Architecture

The system follows a strict **separation of concerns** principle:

```
┌─────────────────────────────────────────┐
│     PRESENTATION LAYER (app.py)         │
│  - Streamlit GUI                        │
│  - User interactions                    │
│  - Data visualization                   │
└─────────────────┬───────────────────────┘
                  │
                  ↓
┌─────────────────────────────────────────┐
│     LOGIC LAYER (logic_layer.py)        │
│  - Business logic                       │
│  - CRUD operations                      │
│  - Data structure management            │
│  - Algorithms (sort, search, filter)    │
└─────────────────┬───────────────────────┘
                  │
                  ↓
┌─────────────────────────────────────────┐
│     DATA LAYER (data_layer.py)          │
│  - File I/O operations                  │
│  - JSON serialization                   │
│  - Data persistence                     │
└─────────────────────────────────────────┘
```

### Why This Architecture?

1. **Modularity**: Each layer has a single responsibility
2. **Maintainability**: Changes in one layer don't affect others
3. **Testability**: Each layer can be tested independently
4. **Scalability**: Easy to swap implementations (e.g., JSON → Database)

---

## 2. Data Structures Deep Dive

### 2.1 Expense Class (models.py)

**Purpose**: Represents a single expense record

```python
class Expense:
    - id: int          # Unique identifier (auto-increment)
    - date: str        # Format: "YYYY-MM-DD"
    - category: str    # Category name
    - amount: float    # Expense amount
    - description: str # Brief description
```

**Methods**:
- `to_dict()`: Converts to dictionary for JSON
- `from_dict()`: Creates object from dictionary

**Why**: Encapsulates expense data with type safety and methods

---

### 2.2 List (Python built-in)

**Location**: `logic_layer.py` → `self.expenses: List[Expense]`

**Purpose**: Primary storage for all expenses

**Operations**:
- **Insert**: `expenses.append(expense)` → O(1)
- **Delete**: `expenses = [e for e in expenses if e.id != id]` → O(n)
- **Search**: Linear scan → O(n)
- **Iteration**: O(n)

**Usage in System**:
```python
# Adding expense
self.expenses.append(expense)

# Filtering
filtered = [e for e in self.expenses if condition]

# Sorting
sorted(self.expenses, key=lambda e: e.amount)
```

**Advantages**:
- Dynamic size
- Fast append
- Simple iteration

---

### 2.3 Dictionary (Python built-in)

**Location**: `logic_layer.py` → `self.category_dict: Dict[str, List[Expense]]`

**Structure**:
```python
{
    "Food": [expense1, expense2, expense5],
    "Transport": [expense3, expense4],
    "Entertainment": [expense6]
}
```

**Purpose**: Category-based organization for fast lookup

**Operations**:
- **Insert**: `category_dict[category].append(expense)` → O(1)
- **Lookup**: `category_dict[category]` → O(1)
- **Delete**: Rebuild required → O(n)

**Usage in System**:
```python
# Add to category
self.category_dict[expense.category].append(expense)

# Get by category (O(1) lookup!)
expenses = self.category_dict.get(category, [])

# Category totals
for category, expenses in category_dict.items():
    total = sum(e.amount for e in expenses)
```

**Advantages**:
- O(1) category lookup vs O(n) list filtering
- Natural grouping by category
- Efficient for category-wise operations

---

### 2.4 Binary Search Tree (BST)

**Location**: `models.py` → `class BinarySearchTree`

**Structure**:
```
        [50.00]
       /       \
   [25.00]   [75.00]
    /   \       /   \
[10.00][30.00][60.00][100.00]
```

**Key**: Expense amount

**Properties**:
- Left child < Parent
- Right child > Parent
- Inorder traversal → sorted order

**Operations Implemented**:

#### Insert
```python
def insert(expense):
    if amount <= node.amount:
        go left
    else:
        go right
```
- **Time Complexity**: O(log n) average, O(n) worst case
- **Space**: O(n)

#### Search by Amount
```python
def search(amount):
    if amount == node.amount:
        found!
    elif amount < node.amount:
        search left
    else:
        search right
```
- **Time Complexity**: O(log n) average
- **Advantage**: Faster than linear search in list

#### Inorder Traversal
```python
def inorder(node):
    if node:
        inorder(left)
        visit(node)
        inorder(right)
```
- **Time Complexity**: O(n)
- **Result**: Expenses sorted by amount (ascending)

#### Delete
```python
def delete(id):
    # Case 1: No children → remove node
    # Case 2: One child → replace with child
    # Case 3: Two children → replace with inorder successor
```
- **Time Complexity**: O(log n) to find + O(log n) to delete

**Usage in System**:
```python
# Insert all expenses
for expense in expenses:
    bst.insert(expense)

# Get sorted view
sorted_expenses = bst.inorder_traversal()

# Search by amount
results = bst.search(50.00)

# Delete
bst.delete(expense_id)
```

**Why BST?**:
- Efficient search by amount
- Sorted traversal without explicit sorting
- Demonstrates tree data structure
- Better than list for amount-based queries

---

### 2.5 Stack (Undo Operation)

**Location**: `models.py` → `class UndoStack`

**Structure**: LIFO (Last In, First Out)
```
Top → [Action 3: Delete $50]
      [Action 2: Update $30 → $35]
      [Action 1: Add $100]
```

**Action Format**:
```python
{
    'action': 'add' | 'delete' | 'update',
    'expense': Expense object,
    'old_expense': Expense object (for update)
}
```

**Operations**:

#### Push
```python
def push(action):
    stack.append(action)
```
- **Time Complexity**: O(1)

#### Pop
```python
def pop():
    return stack.pop() if stack else None
```
- **Time Complexity**: O(1)

#### Peek
```python
def peek():
    return stack[-1] if stack else None
```
- **Time Complexity**: O(1)

**Usage in System**:

```python
# On Add
undo_stack.push({'action': 'add', 'expense': expense})

# On Delete
undo_stack.push({'action': 'delete', 'expense': expense})

# On Update
undo_stack.push({
    'action': 'update',
    'old_expense': old,
    'new_expense': new
})

# Undo
action = undo_stack.pop()
if action['action'] == 'add':
    # Reverse: delete the expense
    delete(expense.id)
elif action['action'] == 'delete':
    # Reverse: add the expense back
    expenses.append(expense)
elif action['action'] == 'update':
    # Reverse: restore old values
    restore(old_expense)
```

**Why Stack?**:
- LIFO matches undo behavior (undo most recent first)
- O(1) push/pop operations
- Simple implementation
- Natural fit for undo/redo functionality

---

### 2.6 Queue (Recent Transactions)

**Location**: `models.py` → `class RecentExpensesQueue`

**Implementation**: Python `deque` with fixed `maxlen=10`

**Structure**: FIFO with size limit
```
Front → [Expense 10 (newest)]
        [Expense 9]
        [Expense 8]
        ...
Rear  → [Expense 1 (oldest)]
```

**Operations**:

#### Enqueue
```python
def enqueue(expense):
    queue.append(expense)  # Auto removes oldest if full
```
- **Time Complexity**: O(1)
- **Behavior**: When full, oldest item is automatically removed

#### Get Recent
```python
def get_recent():
    return list(reversed(queue))  # Newest first
```
- **Time Complexity**: O(n) where n ≤ 10

**Usage in System**:
```python
# On every add/update
recent_queue.enqueue(expense)

# Display recent
recent = recent_queue.get_recent()  # Last 10, newest first
```

**Why Queue with maxlen?**:
- Automatically maintains fixed size
- O(1) additions
- Perfect for "recent items" feature
- No manual size management needed

---

### 2.7 Heap (Top/Lowest Expenses)

**Location**: `logic_layer.py` → using Python `heapq` module

**Types Used**:

#### Max Heap (Top N Highest)
```python
# Negate amounts for max heap behavior
heap = [(-expense.amount, expense) for expense in expenses]
heapq.heapify(heap)  # O(n)

top_n = []
for _ in range(n):
    _, expense = heapq.heappop(heap)  # O(log n)
    top_n.append(expense)
```

#### Min Heap (Top N Lowest)
```python
# Natural heap is min heap
heap = [(expense.amount, expense) for expense in expenses]
heapq.heapify(heap)  # O(n)

lowest_n = []
for _ in range(n):
    _, expense = heapq.heappop(heap)  # O(log n)
    lowest_n.append(expense)
```

**Time Complexity**:
- **Heapify**: O(n)
- **Extract k items**: O(k log n)
- **Total**: O(n + k log n)

**Usage in System**:
```python
# Top 5 highest
top_5 = logic.get_top_expenses(5)

# Top 5 lowest
low_5 = logic.get_lowest_expenses(5)
```

**Why Heap?**:
- Efficient for finding top k elements
- Better than full sort: O(n + k log n) vs O(n log n)
- Demonstrates priority queue concept
- Real-world use: finding extremes

---

## 3. Algorithm Analysis

### 3.1 CRUD Operations

#### Create (Add Expense)
```python
def add_expense(date, category, amount, description):
    expense = Expense(...)           # O(1)
    expenses.append(expense)         # O(1)
    category_dict[cat].append(exp)   # O(1)
    bst.insert(expense)              # O(log n)
    recent_queue.enqueue(expense)    # O(1)
    undo_stack.push(action)          # O(1)
    save_to_file()                   # O(n)
```
**Total**: O(n) due to file save

#### Read (Get All)
```python
def get_all_expenses():
    return expenses  # O(1) - returns reference
```
**Total**: O(1)

#### Update (Modify Expense)
```python
def update_expense(id, new_data):
    find_expense(id)          # O(n)
    modify_expense            # O(1)
    rebuild_structures()      # O(n log n) - BST rebuild
    save_to_file()           # O(n)
```
**Total**: O(n log n)

#### Delete (Remove Expense)
```python
def delete_expense(id):
    filter_list(id)           # O(n)
    rebuild_structures()      # O(n log n)
    save_to_file()           # O(n)
```
**Total**: O(n log n)

---

### 3.2 Filtering Algorithms

#### By Category (Dictionary)
```python
def filter_by_category(category):
    return category_dict[category]  # O(1) - dict lookup
```
**Time**: O(1)
**Space**: O(1)

#### By Date Range
```python
def filter_by_date_range(start, end):
    return [e for e in expenses if start <= e.date <= end]
```
**Time**: O(n)
**Space**: O(k) where k = matching items

#### By Amount Range
```python
def filter_by_amount_range(min, max):
    return [e for e in expenses if min <= e.amount <= max]
```
**Time**: O(n)
**Space**: O(k)

---

### 3.3 Searching Algorithms

#### Keyword Search
```python
def search_by_keyword(keyword):
    return [e for e in expenses 
            if keyword.lower() in e.description.lower()]
```
**Time**: O(n × m) where m = average description length
**Space**: O(k)
**Type**: Linear search with string matching

#### Search by Amount (BST)
```python
def search_by_amount(amount):
    return bst.search(amount)
```
**Time**: O(log n) average, O(n) worst case
**Space**: O(k) for results
**Type**: Binary search tree search

---

### 3.4 Sorting Algorithms

#### Sort by Amount
```python
def sort_by_amount(ascending=True):
    return sorted(expenses, key=lambda e: e.amount, 
                  reverse=not ascending)
```
**Time**: O(n log n) - Python's Timsort
**Space**: O(n) - new sorted list
**Algorithm**: Timsort (hybrid merge sort + insertion sort)

#### Sort by Date
```python
def sort_by_date(ascending=True):
    return sorted(expenses, key=lambda e: e.date,
                  reverse=not ascending)
```
**Time**: O(n log n)
**Space**: O(n)

#### BST Inorder Sort
```python
def get_bst_sorted():
    return bst.inorder_traversal()
```
**Time**: O(n) - visits each node once
**Space**: O(n) for result + O(h) for recursion stack
**Advantage**: Already sorted by BST property

---

### 3.5 Summary Algorithms

#### Total Expenses
```python
def get_total():
    return sum(e.amount for e in expenses)
```
**Time**: O(n)
**Space**: O(1)

#### Category Totals
```python
def get_category_totals():
    totals = {}
    for category, exp_list in category_dict.items():
        totals[category] = sum(e.amount for e in exp_list)
    return totals
```
**Time**: O(n) - visits each expense once
**Space**: O(c) where c = number of categories

#### Monthly Summary
```python
def get_monthly_summary():
    monthly = defaultdict(float)
    for expense in expenses:
        month = expense.date[:7]  # YYYY-MM
        monthly[month] += expense.amount
    return dict(monthly)
```
**Time**: O(n)
**Space**: O(m) where m = number of months

---

## 4. Module Connections

### 4.1 models.py
**Exports**:
- `Expense` class
- `BinarySearchTree` class
- `UndoStack` class
- `RecentExpensesQueue` class

**Dependencies**: Python built-ins only

**Used By**: 
- `logic_layer.py` - imports all classes
- `data_layer.py` - imports Expense

---

### 4.2 data_layer.py
**Imports**:
```python
from models import Expense
```

**Exports**:
- `DataLayer` class

**Methods**:
- `load_expenses()` → List[Expense]
- `save_expenses(expenses)` → bool
- `backup_expenses(expenses)` → bool

**Used By**: 
- `logic_layer.py`

---

### 4.3 logic_layer.py
**Imports**:
```python
from models import Expense, BinarySearchTree, UndoStack, RecentExpensesQueue
from data_layer import DataLayer
import heapq
from collections import defaultdict
```

**Exports**:
- `LogicLayer` class

**Manages**:
- All data structures
- All business logic
- All algorithms

**Used By**:
- `app.py`

---

### 4.4 app.py
**Imports**:
```python
from logic_layer import LogicLayer
import streamlit as st
import pandas as pd
```

**Exports**: None (entry point)

**Contains**:
- Streamlit GUI code
- User interaction handlers
- Data visualization

---

### Dependency Graph
```
app.py
  ↓
logic_layer.py
  ↓
  ├── models.py
  └── data_layer.py
        ↓
      models.py
```

**No Circular Dependencies** ✓

---

## 5. Data Flow Diagrams

### 5.1 Add Expense Flow
```
User Input (Streamlit Form)
  ↓
app.py: validate input
  ↓
logic_layer.py: add_expense()
  ↓
  ├── Create Expense object
  ├── Add to list
  ├── Add to category_dict
  ├── Insert into BST
  ├── Enqueue to recent_queue
  ├── Push to undo_stack
  └── data_layer.py: save_expenses()
        ↓
      Write to expenses.json
        ↓
      Success message to user
```

---

### 5.2 Search by Amount Flow
```
User Input (Amount)
  ↓
app.py: capture amount
  ↓
logic_layer.py: search_by_amount(amount)
  ↓
bst.search(amount)
  ↓
  ├── Compare with root
  ├── Traverse left/right
  └── Collect matching nodes
        ↓
      Return List[Expense]
        ↓
app.py: display in table
```

---

### 5.3 Undo Operation Flow
```
User clicks "Undo"
  ↓
app.py: trigger undo
  ↓
logic_layer.py: undo_last_action()
  ↓
undo_stack.pop()
  ↓
  ├── If action == 'add':
  │     └── Delete expense from all structures
  ├── If action == 'delete':
  │     └── Re-add expense to all structures
  └── If action == 'update':
        └── Restore old expense values
              ↓
        Rebuild all structures
              ↓
        data_layer.py: save_expenses()
              ↓
            Success message
```

---

### 5.4 Filter by Category Flow
```
User selects category
  ↓
app.py: get category selection
  ↓
logic_layer.py: get_expenses_by_category(category)
  ↓
category_dict[category]  # O(1) lookup!
  ↓
Return List[Expense]
  ↓
app.py: display in table
```

---

## 6. Implementation Details

### 6.1 Why Rebuild Structures?

After Update/Delete, we rebuild BST and category_dict because:

**Problem**: 
- BST is organized by amount
- If amount changes, BST structure becomes invalid
- Category dict is organized by category
- If category changes, entries are in wrong buckets

**Solution**:
```python
def _rebuild_all_structures():
    category_dict.clear()
    bst.clear()
    recent_queue.clear()
    
    for expense in expenses:
        category_dict[expense.category].append(expense)
        bst.insert(expense)
        recent_queue.enqueue(expense)
```

**Cost**: O(n log n) - worth it for data consistency

---

### 6.2 Expense ID Generation

**Auto-increment Pattern**:
```python
class Expense:
    _id_counter = 0  # Class variable
    
    def __init__(self, ..., expense_id=None):
        if expense_id is None:
            Expense._id_counter += 1
            self.id = Expense._id_counter
        else:
            self.id = expense_id
            Expense._id_counter = max(Expense._id_counter, expense_id)
```

**Why?**:
- Unique IDs guaranteed
- Persists across save/load
- Prevents ID conflicts

---

### 6.3 Streamlit Session State

**Problem**: Streamlit reruns entire script on interaction

**Solution**: Session state
```python
if 'logic' not in st.session_state:
    st.session_state.logic = LogicLayer()

logic = st.session_state.logic
```

**Why?**:
- Preserves LogicLayer instance across reruns
- Keeps data structures in memory
- Prevents reloading from file every time

---

### 6.4 BST vs Sorting

**When to use BST**:
- ✓ Frequent insertions
- ✓ Need sorted view often
- ✓ Search by specific amount

**When to use Sorting**:
- ✓ One-time sorting
- ✓ Different sort keys (date, category)
- ✓ Simpler implementation

**In our system**: We use **both**!
- BST for amount-based operations
- Sorting for date-based operations

---

### 6.5 Heap vs BST for Top K

**Heap Approach** (Our choice):
```python
heapify(expenses)  # O(n)
for _ in range(k):
    heappop()       # O(log n)
# Total: O(n + k log n)
```

**BST Approach**:
```python
inorder_traversal()  # O(n)
return last k        # O(k)
# Total: O(n)
```

**Why Heap?**:
- Demonstrates heap data structure
- More efficient for small k
- Common pattern in industry

---

## 7. Performance Summary

| Operation | Time Complexity | Data Structure |
|-----------|----------------|----------------|
| Add Expense | O(n) | List, Dict, BST, Stack, Queue |
| Delete Expense | O(n log n) | Rebuild BST |
| Update Expense | O(n log n) | Rebuild BST |
| Get All | O(1) | List |
| Get by Category | O(1) | Dictionary |
| Search by Keyword | O(n) | List iteration |
| Search by Amount | O(log n) | BST |
| Sort by Amount | O(n log n) | Timsort |
| Sort by Date | O(n log n) | Timsort |
| BST Inorder | O(n) | BST traversal |
| Top K Highest | O(n + k log n) | Heap |
| Top K Lowest | O(n + k log n) | Heap |
| Undo | O(n log n) | Stack + rebuild |
| Category Total | O(n) | Dictionary iteration |
| Monthly Summary | O(n) | Dictionary |

---

## 8. Testing Scenarios

### Scenario 1: Add 100 expenses
- List grows: O(1) per add
- BST depth: ~log₂(100) ≈ 7 levels
- Queue keeps last 10
- Stack keeps all 100 actions

### Scenario 2: Search $50.00
- List: checks all 100 → 100 comparisons
- BST: checks ~7 nodes → 7 comparisons
- **BST is ~14x faster**

### Scenario 3: Get top 5 highest
- Heap: 100 + 5×7 ≈ 135 operations
- Full sort: 100×7 ≈ 700 operations
- **Heap is ~5x faster**

---

## 9. Conclusion

This system demonstrates:

✅ **All required data structures** actively used
✅ **Clean architecture** with clear separation
✅ **Efficient algorithms** for each operation
✅ **Real-world patterns** (undo, recent items, top-k)
✅ **Production-ready** error handling and persistence

### Key Learnings:
1. **Right tool for the job**: Each data structure solves specific problems
2. **Trade-offs**: Time vs space, simplicity vs efficiency
3. **Architecture matters**: Modularity enables maintainability
4. **Algorithms in action**: Theory meets practice

---

**End of Documentation** 📚
