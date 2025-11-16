# 🏗️ System Architecture Diagram

## Complete System Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                              │
│                    (Web Browser - Streamlit)                        │
└────────────────────────────────┬────────────────────────────────────┘
                                 │
                                 ↓
┌─────────────────────────────────────────────────────────────────────┐
│                    PRESENTATION LAYER (app.py)                      │
├─────────────────────────────────────────────────────────────────────┤
│  📊 Dashboard          │  ➕ Add Expense      │  📋 View All         │
│  🏷️ View by Category  │  🔍 Search & Filter  │  📈 Sorted Views     │
│  🌳 BST Inorder View   │  🔥 Heap Top/Low     │  ⏮️ Undo Operation  │
│  📊 Summary Analytics  │                      │                      │
├─────────────────────────────────────────────────────────────────────┤
│  Components: st.form, st.table, st.dataframe, st.selectbox, etc.   │
└────────────────────────────────┬────────────────────────────────────┘
                                 │
                                 ↓
┌─────────────────────────────────────────────────────────────────────┐
│                   LOGIC LAYER (logic_layer.py)                      │
├─────────────────────────────────────────────────────────────────────┤
│                      BUSINESS LOGIC & ALGORITHMS                    │
├─────────────────────────────────────────────────────────────────────┤
│  CRUD Operations:                                                   │
│    • add_expense()                                                  │
│    • update_expense()                                               │
│    • delete_expense()                                               │
│    • get_all_expenses()                                             │
├─────────────────────────────────────────────────────────────────────┤
│  Search & Filter:                                                   │
│    • search_by_keyword()         • filter_by_category()            │
│    • search_by_amount()          • filter_by_date_range()          │
│    • filter_by_amount_range()                                       │
├─────────────────────────────────────────────────────────────────────┤
│  Sorting:                                                           │
│    • sort_by_amount()            • get_bst_sorted_expenses()        │
│    • sort_by_date()                                                 │
├─────────────────────────────────────────────────────────────────────┤
│  Heap Operations:                                                   │
│    • get_top_expenses()          • get_lowest_expenses()            │
├─────────────────────────────────────────────────────────────────────┤
│  Undo & Recent:                                                     │
│    • undo_last_action()          • get_recent_expenses()            │
├─────────────────────────────────────────────────────────────────────┤
│  Analytics:                                                         │
│    • get_total_expenses()        • get_category_totals()            │
│    • get_monthly_summary()       • get_statistics()                 │
└────────────────────────────────┬────────────────────────────────────┘
                                 │
                                 ↓
┌─────────────────────────────────────────────────────────────────────┐
│                DATA STRUCTURES LAYER (models.py)                    │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌──────────────┐  ┌──────────────────┐  ┌─────────────────┐      │
│  │   Expense    │  │  List<Expense>   │  │  Dict<category, │      │
│  │    Class     │  │                  │  │  List<Expense>> │      │
│  │              │  │  Primary Storage │  │                 │      │
│  │ • id         │  │                  │  │  O(1) Category  │      │
│  │ • date       │  │  All expenses    │  │  Lookup         │      │
│  │ • category   │  │                  │  │                 │      │
│  │ • amount     │  │                  │  │                 │      │
│  │ • description│  │                  │  │                 │      │
│  └──────────────┘  └──────────────────┘  └─────────────────┘      │
│                                                                     │
│  ┌──────────────────────────┐  ┌──────────────────────────┐        │
│  │   Binary Search Tree     │  │      Stack (Undo)        │        │
│  │                          │  │                          │        │
│  │         [50.00]          │  │   [Action 3: Delete]     │        │
│  │        /       \         │  │   [Action 2: Update]     │        │
│  │    [25.00]  [75.00]      │  │   [Action 1: Add]        │        │
│  │     /   \     /   \      │  │                          │        │
│  │ [10] [30] [60] [100]     │  │   LIFO - Last In First   │        │
│  │                          │  │   Out                    │        │
│  │  Key: amount             │  │                          │        │
│  │  • insert()              │  │   • push()               │        │
│  │  • search()              │  │   • pop()                │        │
│  │  • delete()              │  │   • peek()               │        │
│  │  • inorder_traversal()   │  │                          │        │
│  └──────────────────────────┘  └──────────────────────────┘        │
│                                                                     │
│  ┌──────────────────────────┐  ┌──────────────────────────┐        │
│  │  Queue (Recent Items)    │  │     Heap (Top K)         │        │
│  │                          │  │                          │        │
│  │  [Exp10][Exp9][Exp8]...  │  │    Max Heap (Highest)    │        │
│  │   ↑                  ↑   │  │         [100]            │        │
│  │  Front              Rear  │  │        /    \           │        │
│  │                          │  │      [75]   [50]         │        │
│  │  maxlen=10               │  │                          │        │
│  │  FIFO - First In First   │  │    Min Heap (Lowest)     │        │
│  │  Out                     │  │         [10]             │        │
│  │                          │  │        /    \            │        │
│  │  • enqueue()             │  │      [15]   [20]         │        │
│  │  • get_recent()          │  │                          │        │
│  └──────────────────────────┘  │  • get_top_expenses()    │        │
│                                │  • get_lowest_expenses() │        │
│                                └──────────────────────────┘        │
└────────────────────────────────┬────────────────────────────────────┘
                                 │
                                 ↓
┌─────────────────────────────────────────────────────────────────────┐
│                   DATA LAYER (data_layer.py)                        │
├─────────────────────────────────────────────────────────────────────┤
│                      FILE I/O OPERATIONS                            │
├─────────────────────────────────────────────────────────────────────┤
│  • load_expenses()     ← Read from JSON                             │
│  • save_expenses()     → Write to JSON                              │
│  • backup_expenses()   → Create backup                              │
└────────────────────────────────┬────────────────────────────────────┘
                                 │
                                 ↓
                        ┌────────────────┐
                        │ expenses.json  │
                        │                │
                        │  [            │
                        │    {...},     │
                        │    {...},     │
                        │    {...}      │
                        │  ]            │
                        └────────────────┘
```

---

## Data Flow for "Add Expense" Operation

```
┌─────────────┐
│  USER INPUT │
│  (Web Form) │
└──────┬──────┘
       │
       ↓
┌──────────────────────────────────────────────┐
│  app.py: Validate & collect input           │
│  • Date, Category, Amount, Description       │
└──────┬───────────────────────────────────────┘
       │
       ↓
┌──────────────────────────────────────────────┐
│  logic_layer.py: add_expense()               │
│                                              │
│  1. Create Expense object         → O(1)    │
│  2. Add to List                   → O(1)    │
│  3. Add to Dict[category]         → O(1)    │
│  4. Insert into BST               → O(log n)│
│  5. Enqueue to Queue              → O(1)    │
│  6. Push to Stack                 → O(1)    │
│  7. Call data_layer.save()        → O(n)    │
└──────┬───────────────────────────────────────┘
       │
       ↓
┌──────────────────────────────────────────────┐
│  data_layer.py: save_expenses()              │
│                                              │
│  • Convert List[Expense] to JSON             │
│  • Write to expenses.json                    │
└──────┬───────────────────────────────────────┘
       │
       ↓
┌──────────────────────────────────────────────┐
│  expenses.json: Persistent Storage           │
└──────────────────────────────────────────────┘
       │
       ↓
┌──────────────────────────────────────────────┐
│  app.py: Show success message                │
│  • Display updated statistics                │
│  • Refresh UI                                │
└──────────────────────────────────────────────┘
```

---

## Search by Amount (BST) Flow

```
User enters: $50.00
       ↓
app.py: Capture amount
       ↓
logic_layer.py: search_by_amount(50.00)
       ↓
BST.search(50.00):
       ↓
    [75.00]  ← Compare: 50 < 75, go left
      /  \
  [50.00] [100]  ← Found! Collect this node
   /  \
[25] [60]  ← Also check for duplicates
       ↓
Return: [Expense(id=3, amount=50.00, ...)]
       ↓
app.py: Display in table
```

---

## Undo Operation Flow

```
User clicks "Undo"
       ↓
app.py: Trigger undo
       ↓
logic_layer.py: undo_last_action()
       ↓
Stack.pop() → {action: 'add', expense: {...}}
       ↓
If action == 'add':
    Remove expense from:
    • List (filter out)
    • Dict (remove from category)
    • BST (delete node)
    • Queue (rebuild)
       ↓
data_layer.py: save_expenses()
       ↓
expenses.json: Updated
       ↓
app.py: Show success & refresh UI
```

---

## Module Dependencies

```
app.py
  │
  ├─→ logic_layer.py
  │     │
  │     ├─→ models.py
  │     │     ├─→ Expense
  │     │     ├─→ BinarySearchTree
  │     │     ├─→ UndoStack
  │     │     └─→ RecentExpensesQueue
  │     │
  │     └─→ data_layer.py
  │           │
  │           └─→ models.py (Expense)
  │
  └─→ streamlit (external)
  └─→ pandas (external)
```

**Note**: No circular dependencies! Clean unidirectional flow.

---

## Time Complexity Summary

| Operation | Complexity | Data Structure Used |
|-----------|-----------|-------------------|
| Add Expense | **O(n)** | List, Dict, BST, Stack, Queue + File I/O |
| Delete Expense | **O(n log n)** | Rebuild BST after removal |
| Update Expense | **O(n log n)** | Rebuild BST after update |
| View All | **O(1)** | Return list reference |
| Filter by Category | **O(1)** | Dictionary lookup |
| Search by Keyword | **O(n)** | Linear search in list |
| Search by Amount | **O(log n)** | BST search |
| Sort by Amount | **O(n log n)** | Timsort algorithm |
| Sort by Date | **O(n log n)** | Timsort algorithm |
| BST Inorder | **O(n)** | Tree traversal |
| Top K Highest | **O(n + k log n)** | Heap operations |
| Top K Lowest | **O(n + k log n)** | Heap operations |
| Undo | **O(n log n)** | Stack pop + rebuild |
| Get Recent | **O(1)** | Queue access |

---

## Space Complexity

| Data Structure | Space | Description |
|---------------|-------|-------------|
| List | **O(n)** | Stores all n expenses |
| Dictionary | **O(n)** | References to same expenses |
| BST | **O(n)** | One node per expense |
| Stack | **O(m)** | m = number of actions |
| Queue | **O(10)** | Fixed size, last 10 |
| **Total** | **~O(3n + m + 10)** | ≈ **O(n)** |

---

## Key Design Decisions

### 1. Why Rebuild BST/Dict After Update?
**Problem**: Amount/category changes invalidate structure  
**Solution**: Complete rebuild ensures consistency  
**Cost**: O(n log n) but happens infrequently  
**Benefit**: Simple, correct, maintainable

### 2. Why Both BST and Sorting?
**BST**: Efficient for amount-based searches  
**Sorting**: Flexible for any attribute (date, category)  
**Conclusion**: Use right tool for each job

### 3. Why Auto-Save After Every Change?
**Benefit**: No data loss on crashes  
**Cost**: O(n) write per operation  
**Trade-off**: Acceptable for small datasets  
**Alternative**: Manual save button (user must remember)

### 4. Why Session State in Streamlit?
**Problem**: Streamlit reruns script on every interaction  
**Solution**: Session state persists LogicLayer instance  
**Benefit**: Fast, keeps structures in memory  
**Alternative**: Reload from file every time (slow)

---

## Architecture Benefits

✅ **Separation of Concerns**: Each layer has clear responsibility  
✅ **Easy to Test**: Mock any layer independently  
✅ **Easy to Extend**: Add new features without touching other layers  
✅ **Easy to Replace**: Swap JSON for database, Streamlit for Flask  
✅ **Easy to Understand**: Clear flow, no spaghetti code  

---

**End of Architecture Documentation**
