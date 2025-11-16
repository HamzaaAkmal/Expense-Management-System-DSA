# 💰 Expense Management System

A complete **Expense Management System** built with Python and Streamlit, implementing advanced data structures and following a strict 3-layer architecture.

---

## 🎯 Features

### Core Functionality
- ✅ **Full CRUD Operations**: Add, Update, Delete, and View expenses
- 🔍 **Advanced Filtering**: By category, date range, and amount range
- 🔎 **Keyword Search**: Search expenses by description
- 📊 **Sorting**: Sort by amount or date (ascending/descending)
- 📈 **Analytics**: Total expenses, category-wise totals, monthly summaries
- ⏮️ **Undo Operation**: Revert the last action using Stack
- 🕒 **Recent Transactions**: View recent expenses using Queue

### Data Structures Implemented
1. **List** - Primary storage for all expenses
2. **Dictionary** - Category-wise expense organization
3. **Stack** - Undo functionality (LIFO)
4. **Queue (deque)** - Recent transactions tracking
5. **Binary Search Tree (BST)** - Efficient amount-based operations
6. **Heap (heapq)** - Top N highest/lowest expenses

---

## 🏗️ Architecture

The project follows a strict **3-layer architecture**:

### 1. **Data Layer** (`data_layer.py`)
- JSON file I/O operations
- Load and save expenses
- Data persistence

### 2. **Logic Layer** (`logic_layer.py`)
- All business logic
- CRUD operations
- Data structure management (BST, Stack, Queue, Heap)
- Filtering, sorting, searching algorithms
- Summary and analytics generation

### 3. **Presentation Layer** (`app.py`)
- Streamlit GUI
- User interactions
- Data visualization
- Forms and input validation

---

## 📁 Project Structure

```
DSA Lab Project/
│
├── models.py              # Data models and data structures
│   ├── Expense class
│   ├── BinarySearchTree (BST)
│   ├── UndoStack (Stack)
│   └── RecentExpensesQueue (Queue)
│
├── data_layer.py          # Data persistence layer
│   └── JSON read/write operations
│
├── logic_layer.py         # Business logic layer
│   ├── CRUD operations
│   ├── Filtering & searching
│   ├── Sorting algorithms
│   ├── BST operations
│   ├── Heap operations
│   └── Analytics & summaries
│
├── app.py                 # Streamlit GUI (Presentation layer)
│   └── All UI components and pages
│
├── expenses.json          # Data storage file (auto-created)
├── requirements.txt       # Python dependencies
└── README.md              # This file
```

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run the Application

```bash
streamlit run app.py
```

The application will automatically open in your default web browser at `http://localhost:8501`

---

## 📖 Usage Guide

### 1. **Dashboard** 📊
- View overall statistics
- See recent transactions (Queue)
- Category distribution

### 2. **Add Expense** ➕
- Fill in the form with date, category, amount, and description
- Automatically saves to JSON
- Updates all data structures

### 3. **View All Expenses** 📋
- See all expenses in a table
- Delete expenses
- Update existing expenses

### 4. **View by Category** 🏷️
- Filter expenses using the category dictionary
- See category totals

### 5. **Search & Filter** 🔍
- **Keyword Search**: Search in descriptions
- **Date Range**: Filter by date
- **Amount Range**: Filter by amount
- **Exact Amount**: BST-based search

### 6. **Sorted Views** 📈
- Sort by amount (ascending/descending)
- Sort by date (ascending/descending)

### 7. **BST Inorder View** 🌳
- View expenses sorted by amount via BST inorder traversal
- Demonstrates BST property

### 8. **Top/Lowest Expenses** 🔥
- View top N highest expenses (Max Heap)
- View top N lowest expenses (Min Heap)

### 9. **Undo Last Action** ⏮️
- Undo the last CRUD operation
- Uses Stack (LIFO principle)

### 10. **Summary & Analytics** 📊
- Total expenses and averages
- Category-wise breakdown
- Monthly summaries
- Highest and lowest expenses

---

## 🔧 Technical Details

### Data Structures in Action

#### **List**
- Stores all expenses
- Used for: iteration, filtering, searching

#### **Dictionary**
- Key: Category name
- Value: List of expenses in that category
- Used for: O(1) category lookup

#### **Stack (UndoStack)**
- Stores actions: `{action: 'add'|'delete'|'update', expense: ...}`
- LIFO principle for undo operations
- Used for: reverting last changes

#### **Queue (deque)**
- Maintains last 10 expenses
- Used for: displaying recent transactions

#### **Binary Search Tree**
- Key: expense amount
- Operations: insert, search, delete, inorder traversal
- Used for: efficient amount-based searching and sorted retrieval

#### **Heap**
- Max Heap: finding top N highest expenses
- Min Heap: finding top N lowest expenses
- Time complexity: O(n log k)

---

## 💾 Data Persistence

- All data is stored in `expenses.json`
- Automatically loads on startup
- Auto-saves after every CRUD operation
- Format: JSON array of expense objects

### Example JSON Structure

```json
[
    {
        "id": 1,
        "date": "2025-11-11",
        "category": "Food",
        "amount": 25.50,
        "description": "Lunch at restaurant"
    },
    {
        "id": 2,
        "date": "2025-11-10",
        "category": "Transport",
        "amount": 15.00,
        "description": "Taxi fare"
    }
]
```

---

## 🎨 GUI Features

### Streamlit Components Used
- `st.text_input` - Text input fields
- `st.number_input` - Numeric input
- `st.date_input` - Date picker
- `st.selectbox` - Dropdown menus
- `st.table` - Static tables
- `st.dataframe` - Interactive data tables
- `st.metric` - Statistics display
- `st.form` - Form submission
- `st.tabs` - Tabbed interface
- `st.columns` - Layout columns

---

## 🧪 Example Workflow

1. **Add expenses** using the form
2. **View all expenses** in the list
3. **Filter by category** to see specific spending
4. **Search** for specific items
5. **View sorted** expenses by amount or date
6. **Check BST inorder** to see sorted amounts
7. **Find top 5** highest expenses using heap
8. **Undo** if you made a mistake
9. **View analytics** to understand spending patterns

---

## 📊 Data Flow

```
User Input (Streamlit)
    ↓
Presentation Layer (app.py)
    ↓
Logic Layer (logic_layer.py)
    ↓
Data Structures (models.py)
    ↓
Data Layer (data_layer.py)
    ↓
JSON File (expenses.json)
```

---

## 🔒 Error Handling

- Input validation on all forms
- File I/O error handling
- Empty state handling
- Graceful failure messages

---

## 🎓 Learning Outcomes

This project demonstrates:
- **Data Structures**: Practical implementation of List, Dict, Stack, Queue, BST, Heap
- **Algorithms**: Sorting, searching, tree traversal
- **Architecture**: Clean 3-layer separation
- **GUI Development**: Streamlit web applications
- **File I/O**: JSON serialization and deserialization
- **Python Best Practices**: Type hints, docstrings, modular code

---

## 📝 License

This project is created for educational purposes.

---

## 👨‍💻 Author

Created as a DSA Lab Project demonstrating advanced data structures and clean architecture.

---

## 🆘 Troubleshooting

### Issue: Streamlit not found
**Solution**: Run `pip install streamlit`

### Issue: expenses.json missing
**Solution**: File is auto-created on first run

### Issue: Port already in use
**Solution**: Run `streamlit run app.py --server.port 8502`

---

## 📞 Support

For issues or questions, refer to:
- Streamlit Documentation: https://docs.streamlit.io
- Python Documentation: https://docs.python.org

---

**Happy Expense Tracking! 💰**
