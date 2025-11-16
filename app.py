# Streamlit User Interface for Expense Management System
# This is the main file that runs the web application

import streamlit as st
import pandas as pd
from datetime import datetime, date
from logic_layer import LogicLayer


# Page setup
st.set_page_config(
    page_title="Expense Management System",
    page_icon="PKR ",
    layout="wide"
)

# Initialize the logic layer (this manages all our data)
if 'logic' not in st.session_state:
    st.session_state.logic = LogicLayer()

logic = st.session_state.logic


# Helper function to convert expenses to a table format
def expense_to_df(expenses):
    if not expenses:
        return pd.DataFrame(columns=['ID', 'Date', 'Category', 'Amount', 'Description'])
    
    data = [{
        'ID': e.id,
        'Date': e.date,
        'Category': e.category,
        'Amount': f"PKR {e.amount:.2f}",
        'Description': e.description
    } for e in expenses]
    
    return pd.DataFrame(data)


# Helper function to display expense tables
def display_expense_table(expenses, title="Expenses"):
    if not expenses:
        st.info("No expenses to display.")
        return
    
    st.subheader(title)
    df = expense_to_df(expenses)
    st.dataframe(df, use_container_width=True, hide_index=True)


# Main function
def main():
    # Title
    st.title("Expense Management System")
    st.markdown("---")
    
    # Sidebar menu
    with st.sidebar:
        st.header("Menu")
        
        menu = st.selectbox(
            "Select Page",
            [
                "Dashboard",
                "Add Expense",
                "View All Expenses",
                "View by Category",
                "Search and Filter",
                "Sorted Views",
                "BST Inorder View",
                "Top and Lowest Expenses",
                "Undo Last Action",
                "Summary and Analytics"
            ]
        )
        
        st.markdown("---")
        
        # Quick statistics
        st.subheader("Quick Stats")
        stats = logic.get_statistics()
        st.metric("Total Expenses", f"PKR {stats['total']:.2f}")
        st.metric("Number of Expenses", stats['count'])
        st.metric("Average Amount", f"PKR {stats['average']:.2f}")
        st.metric("Categories", stats['categories'])
    
    # Display the selected page
    if menu == "Dashboard":
        show_dashboard()
    elif menu == "Add Expense":
        show_add_expense()
    elif menu == "View All Expenses":
        show_all_expenses()
    elif menu == "View by Category":
        show_by_category()
    elif menu == "Search and Filter":
        show_search_filter()
    elif menu == "Sorted Views":
        show_sorted_views()
    elif menu == "BST Inorder View":
        show_bst_view()
    elif menu == "Top and Lowest Expenses":
        show_heap_view()
    elif menu == "Undo Last Action":
        show_undo()
    elif menu == "Summary and Analytics":
        show_summary()


# Page: Dashboard
def show_dashboard():
    st.header("Dashboard")
    
    # Show overall statistics
    col1, col2, col3, col4 = st.columns(4)
    stats = logic.get_statistics()
    
    with col1:
        st.metric("Total Expenses", f"PKR {stats['total']:.2f}")
    with col2:
        st.metric("Total Entries", stats['count'])
    with col3:
        st.metric("Average Amount", f"PKR {stats['average']:.2f}")
    with col4:
        st.metric("Categories", stats['categories'])
    
    st.markdown("---")
    
    # Recent transactions (from Queue)
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Recent Transactions (Queue)")
        recent = logic.get_recent_expenses()
        display_expense_table(recent, "Last 10 Added Expenses")
    
    with col2:
        st.subheader("Category Distribution")
        category_totals = logic.get_category_totals()
        if category_totals:
            df_cat = pd.DataFrame(list(category_totals.items()), columns=['Category', 'Total'])
            df_cat['Total'] = df_cat['Total'].apply(lambda x: f"PKR {x:.2f}")
            st.table(df_cat)
        else:
            st.info("No categories yet.")


# Page: Add Expense
def show_add_expense():
    st.header("Add New Expense")
    
    with st.form("add_expense_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            expense_date = st.date_input("Date", value=date.today())
            category = st.text_input("Category", placeholder="e.g., Food, Transport")
        
        with col2:
            amount = st.number_input("Amount (PKR )", min_value=0.01, value=10.0, step=0.01)
            description = st.text_input("Description", placeholder="e.g., Lunch at restaurant")
        
        submitted = st.form_submit_button("Add Expense", type="primary")
        
        if submitted:
            if category and description:
                date_str = expense_date.strftime("%Y-%m-%d")
                expense = logic.add_expense(date_str, category, amount, description)
                st.success(f"Expense added successfully! ID: {expense.id}")
            else:
                st.error("Please fill in all fields!")
    
    st.markdown("---")
    
    # Show recent additions
    st.subheader("Recently Added")
    recent = logic.get_recent_expenses()[:5]
    display_expense_table(recent)


# Page: View All Expenses
def show_all_expenses():
    st.header("All Expenses")
    
    expenses = logic.get_all_expenses()
    
    if not expenses:
        st.info("No expenses yet. Add your first expense!")
        return
    
    st.write(f"**Total Entries:** {len(expenses)}")
    display_expense_table(expenses)
    
    st.markdown("---")
    
    # Delete and Update sections
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Delete Expense")
        expense_ids = [e.id for e in expenses]
        delete_id = st.selectbox("Select Expense ID to Delete", expense_ids, key="delete_id")
        
        if st.button("Delete", type="secondary"):
            if logic.delete_expense(delete_id):
                st.success(f"Expense {delete_id} deleted successfully!")
                st.rerun()
            else:
                st.error("Failed to delete expense.")
    
    with col2:
        st.subheader("Update Expense")
        update_id = st.selectbox("Select Expense ID to Update", expense_ids, key="update_id")
        
        # Find the selected expense
        selected = logic._find_expense_by_id(update_id)
        
        if selected:
            with st.form("update_form"):
                new_date = st.date_input("New Date", value=datetime.strptime(selected.date, "%Y-%m-%d").date())
                new_category = st.text_input("New Category", value=selected.category)
                new_amount = st.number_input("New Amount", value=float(selected.amount), min_value=0.01, step=0.01)
                new_description = st.text_input("New Description", value=selected.description)
                
                if st.form_submit_button("Update", type="primary"):
                    date_str = new_date.strftime("%Y-%m-%d")
                    if logic.update_expense(update_id, date_str, new_category, new_amount, new_description):
                        st.success("Expense updated successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to update expense.")


# Page: View by Category
def show_by_category():
    st.header("View by Category")
    st.write("This uses Dictionary data structure for fast category lookup")
    
    categories = logic.get_all_categories()
    
    if not categories:
        st.info("No categories available.")
        return
    
    selected_category = st.selectbox("Select Category", sorted(categories))
    
    if selected_category:
        expenses = logic.get_expenses_by_category(selected_category)
        total = sum(e.amount for e in expenses)
        
        st.metric(f"Total for {selected_category}", f"PKR {total:.2f}")
        display_expense_table(expenses, f"Expenses in '{selected_category}'")


# Page: Search and Filter
def show_search_filter():
    st.header("Search and Filter")
    
    tab1, tab2, tab3, tab4 = st.tabs(["Keyword Search", "Date Range", "Amount Range", "Exact Amount (BST)"])
    
    with tab1:
        st.subheader("Search by Keyword")
        keyword = st.text_input("Enter keyword to search in descriptions", placeholder="e.g., lunch")
        
        if keyword:
            results = logic.search_by_keyword(keyword)
            st.write(f"**Found {len(results)} results**")
            display_expense_table(results)
    
    with tab2:
        st.subheader("Filter by Date Range")
        col1, col2 = st.columns(2)
        
        with col1:
            start_date = st.date_input("Start Date", value=date.today())
        with col2:
            end_date = st.date_input("End Date", value=date.today())
        
        if st.button("Apply Date Filter"):
            start_str = start_date.strftime("%Y-%m-%d")
            end_str = end_date.strftime("%Y-%m-%d")
            results = logic.filter_by_date_range(start_str, end_str)
            total = sum(e.amount for e in results)
            
            st.write(f"**Found {len(results)} expenses | Total: PKR {total:.2f}**")
            display_expense_table(results)
    
    with tab3:
        st.subheader("Filter by Amount Range")
        col1, col2 = st.columns(2)
        
        with col1:
            min_amount = st.number_input("Minimum Amount", min_value=0.0, value=0.0, step=1.0)
        with col2:
            max_amount = st.number_input("Maximum Amount", min_value=0.0, value=1000.0, step=1.0)
        
        if st.button("Apply Amount Filter"):
            results = logic.filter_by_amount_range(min_amount, max_amount)
            total = sum(e.amount for e in results)
            
            st.write(f"**Found {len(results)} expenses | Total: PKR {total:.2f}**")
            display_expense_table(results)
    
    with tab4:
        st.subheader("Search by Exact Amount")
        st.info("This search uses Binary Search Tree for efficient lookup")
        
        search_amount = st.number_input("Enter exact amount", min_value=0.01, value=10.0, step=0.01)
        
        if st.button("Search BST"):
            results = logic.search_by_amount(search_amount)
            st.write(f"**Found {len(results)} expenses with amount PKR {search_amount:.2f}**")
            display_expense_table(results)


# Page: Sorted Views
def show_sorted_views():
    st.header("Sorted Views")
    
    tab1, tab2 = st.tabs(["Sort by Amount", "Sort by Date"])
    
    with tab1:
        st.subheader("Sort by Amount")
        order = st.radio("Order", ["Ascending (Low to High)", "Descending (High to Low)"], key="amount_order")
        ascending = order.startswith("Ascending")
        
        sorted_expenses = logic.sort_by_amount(ascending=ascending)
        display_expense_table(sorted_expenses)
    
    with tab2:
        st.subheader("Sort by Date")
        order = st.radio("Order", ["Ascending (Old to New)", "Descending (New to Old)"], key="date_order")
        ascending = order.startswith("Ascending")
        
        sorted_expenses = logic.sort_by_date(ascending=ascending)
        display_expense_table(sorted_expenses)


# Page: BST Inorder View
def show_bst_view():
    st.header("Binary Search Tree - Inorder Traversal")
    
    st.info("The BST organizes expenses by amount. Inorder traversal visits nodes in sorted order (ascending by amount).")
    
    bst_sorted = logic.get_bst_sorted_expenses()
    
    if bst_sorted:
        st.write(f"**Total Expenses in BST:** {len(bst_sorted)}")
        display_expense_table(bst_sorted, "Expenses Sorted by Amount (BST Inorder)")
    else:
        st.info("No expenses in BST yet.")


# Page: Top and Lowest Expenses
def show_heap_view():
    st.header("Top and Lowest Expenses (Heap)")
    
    st.info("Max Heap is used to find top N highest expenses. Min Heap is used to find top N lowest expenses.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Top Highest Expenses")
        n_top = st.slider("Number of top expenses", 1, 10, 5, key="top_slider")
        top_expenses = logic.get_top_expenses(n_top)
        
        if top_expenses:
            total_top = sum(e.amount for e in top_expenses)
            st.metric("Total of Top Expenses", f"PKR {total_top:.2f}")
            display_expense_table(top_expenses)
        else:
            st.info("No expenses available.")
    
    with col2:
        st.subheader("Top Lowest Expenses")
        n_low = st.slider("Number of lowest expenses", 1, 10, 5, key="low_slider")
        low_expenses = logic.get_lowest_expenses(n_low)
        
        if low_expenses:
            total_low = sum(e.amount for e in low_expenses)
            st.metric("Total of Lowest Expenses", f"PKR {total_low:.2f}")
            display_expense_table(low_expenses)
        else:
            st.info("No expenses available.")


# Page: Undo Last Action
def show_undo():
    st.header("Undo Last Action")
    
    st.info("Stack follows LIFO (Last In, First Out) principle. Each CRUD operation is pushed to the undo stack.")
    
    stack_size = logic.undo_stack.size()
    st.write(f"**Actions in Undo Stack:** {stack_size}")
    
    if stack_size > 0:
        # Show last action
        last_action = logic.undo_stack.peek()
        st.write(f"**Last Action:** {last_action['action'].upper()}")
        
        if st.button("Undo Last Action", type="primary"):
            success, message = logic.undo_last_action()
            
            if success:
                st.success(f"{message}")
                st.rerun()
            else:
                st.error(f"{message}")
    else:
        st.info("No actions to undo.")
    
    st.markdown("---")
    
    # Show current expenses
    st.subheader("Current Expenses")
    expenses = logic.get_all_expenses()
    display_expense_table(expenses)


# Page: Summary and Analytics
def show_summary():
    st.header("Summary and Analytics")
    
    # Overall statistics
    st.subheader("Overall Statistics")
    stats = logic.get_statistics()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Expenses", f"PKR {stats['total']:.2f}")
    with col2:
        st.metric("Number of Expenses", stats['count'])
    with col3:
        st.metric("Average Amount", f"PKR {stats['average']:.2f}")
    with col4:
        st.metric("Total Categories", stats['categories'])
    
    st.markdown("---")
    
    # Highest and Lowest
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Highest Expense")
        highest = stats['highest']
        if highest:
            st.write(f"**Amount:** PKR {highest.amount:.2f}")
            st.write(f"**Category:** {highest.category}")
            st.write(f"**Date:** {highest.date}")
            st.write(f"**Description:** {highest.description}")
        else:
            st.info("No expenses yet.")
    
    with col2:
        st.subheader("Lowest Expense")
        lowest = stats['lowest']
        if lowest:
            st.write(f"**Amount:** PKR {lowest.amount:.2f}")
            st.write(f"**Category:** {lowest.category}")
            st.write(f"**Date:** {lowest.date}")
            st.write(f"**Description:** {lowest.description}")
        else:
            st.info("No expenses yet.")
    
    st.markdown("---")
    
    # Category totals
    st.subheader("Category-wise Totals (Dictionary)")
    category_totals = logic.get_category_totals()
    
    if category_totals:
        df_cat = pd.DataFrame(list(category_totals.items()), columns=['Category', 'Total Amount'])
        df_cat = df_cat.sort_values('Total Amount', ascending=False)
        df_cat['Total Amount'] = df_cat['Total Amount'].apply(lambda x: f"PKR {x:.2f}")
        st.table(df_cat)
    else:
        st.info("No categories yet.")
    
    st.markdown("---")
    
    # Monthly summary
    st.subheader("Monthly Summary")
    monthly = logic.get_monthly_summary()
    
    if monthly:
        df_monthly = pd.DataFrame(list(monthly.items()), columns=['Month', 'Total Amount'])
        df_monthly = df_monthly.sort_values('Month')
        df_monthly['Total Amount'] = df_monthly['Total Amount'].apply(lambda x: f"PKR {x:.2f}")
        st.table(df_monthly)
    else:
        st.info("No monthly data yet.")


# Run the app
if __name__ == "__main__":
    main()
