# Expense Management System

A complete Expense Management System built with Python and Streamlit. This project uses important data structures like List, Dictionary, Stack, Queue, Binary Search Tree, and Heap.

## Project Overview

This is a DSA (Data Structures and Algorithms) lab project that helps you manage your expenses. You can add, update, delete expenses, search and filter them, and see useful analytics.

## Features

### What You Can Do
- Add, Update, Delete, and View expenses
- Filter expenses by category, date range, and amount range
- Search expenses by keywords
- Sort expenses by amount or date
- See total expenses, category totals, and monthly summaries
- Undo your last action using Stack
- View recent transactions using Queue

### Data Structures Used
1. List - Stores all expenses
2. Dictionary - Groups expenses by category
3. Stack - For undo feature (Last In First Out)
4. Queue - Tracks recent transactions
5. Binary Search Tree - Helps search expenses by amount quickly
6. Heap - Finds top highest and lowest expenses

## Project Structure

The project has 3 main layers:

### Layer 1: Data Layer (data_layer.py)
- Reads and writes data to JSON file
- Saves expenses permanently

### Layer 2: Logic Layer (logic_layer.py)
- Contains all the main functions
- CRUD operations (Create, Read, Update, Delete)
- Filtering, sorting, and searching
- Manages all data structures

### Layer 3: Presentation Layer (app.py)
- The user interface built with Streamlit
- Forms, tables, and buttons
- Shows data to the user

## Files in This Project

```
DSA Lab Project/
├── models.py              - Contains Expense class, BST, Stack, Queue
├── data_layer.py          - Handles JSON file operations
├── logic_layer.py         - Main business logic and algorithms
├── app.py                 - Streamlit user interface
├── expenses.json          - Stores all expense data
├── requirements.txt       - Python libraries needed
└── README.md              - This file
```

## How to Run This Project

### What You Need
- Python 3.8 or newer
- pip (comes with Python)

### Step 1: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 2: Run the Application

```bash
streamlit run app.py
```

The app will open in your web browser automatically.

## How to Use

### Dashboard
- See total expenses, number of entries, and average amount
- View recent transactions
- Check category distribution

### Add Expense
- Enter date, category, amount, and description
- Click submit to save
- Data automatically updates everywhere

### View All Expenses
- See all your expenses in a table
- Delete any expense
- Update existing expenses

### View by Category
- Select a category from dropdown
- See all expenses in that category
- Uses Dictionary for fast lookup

### Search and Filter
- Search by keywords in description
- Filter by date range
- Filter by amount range
- Search by exact amount using BST

### Sorted Views
- Sort all expenses by amount
- Sort all expenses by date
- Choose ascending or descending order

### BST Inorder View
- See expenses sorted by amount
- This uses Binary Search Tree traversal
- Shows how BST keeps data organized

### Top and Lowest Expenses
- View top 5 highest expenses
- View top 5 lowest expenses
- Uses Heap for efficient searching

### Undo Last Action
- Undo your last add, update, or delete
- Uses Stack (Last In First Out)
- Can undo multiple times

### Summary and Analytics
- Total of all expenses
- Total for each category
- Monthly breakdown
- Highest and lowest expense

## Data Storage

All expenses are saved in expenses.json file. The file looks like this:

```json
[
    {
        "id": 1,
        "date": "2025-11-11",
        "category": "Food",
        "amount": 25.50,
        "description": "Lunch at restaurant"
    }
]
```

## Understanding the Data Structures

### List
- Holds all expenses in order
- Easy to add and remove items
- Used for main storage

### Dictionary
- Organizes expenses by category
- Very fast to find expenses in a category
- Key is category name, value is list of expenses

### Stack
- Remembers your actions
- Last action is on top
- When you undo, it removes the top action

### Queue
- Keeps track of last 10 expenses
- First one added is first one removed when full
- Shows recent activity

### Binary Search Tree (BST)
- Organizes expenses by amount
- Left side has smaller amounts, right side has larger amounts
- Searching is very fast

### Heap
- Special tree structure
- Quickly finds highest or lowest values
- Used to get top 5 expenses

## Common Problems and Solutions

### Problem: Streamlit not found
Solution: Run `pip install streamlit`

### Problem: expenses.json is missing
Solution: The file will be created automatically when you first run the app

### Problem: Port already in use
Solution: Run `streamlit run app.py --server.port 8502`

## What I Learn From This Project

- How to use different data structures
- When to use each data structure
- How to build a 3-layer application
- How to create a web interface with Streamlit
- How to save data using JSON files
- Sorting and searching algorithms

## Author

Created By Hamza Akmal
