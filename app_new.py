import streamlit as st
import database
import pandas as pd
import plotly.express as px


# -------------------------------
# DATABASE FUNCTIONS
# -------------------------------

# -------------------------------
# DATABASE FUNCTIONS
# -------------------------------

create_table = database.create_table
add_expense = database.add_expense
get_expenses = database.get_expenses
get_total_expense = database.get_total_expense
get_category_expense = database.get_category_expense
get_highest_category = database.get_highest_category

create_budget_table = database.create_budget_table
set_budget = database.set_budget
get_budget = database.get_budget


# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="FinTrack AI",
    page_icon="💰",
    layout="wide"
)


# Create tables

create_table()
create_budget_table()


# -------------------------------
# SIDEBAR
# -------------------------------

st.sidebar.title("💰 FinTrack AI")


page = st.sidebar.selectbox(
    "Navigation",
    [
        "🏠 Home",
        "➕ Add Expense",
        "📋 View Expenses",
        "📊 Analytics",
        "💵 Budget",
        "📑 Reports",
        "⚙ Settings"
    ]
)


# -------------------------------
# HOME PAGE
# -------------------------------

if page == "🏠 Home":

    st.title("💰 FinTrack AI")

    st.subheader(
        "Track Smart • Save Smart • Analyze Smart"
    )


    col1, col2, col3 = st.columns(3)


    with col1:

        st.metric(
            "Today's Expense",
            "₹0"
        )


    with col2:

        total = get_total_expense()

        st.metric(
            "Total Expense",
            f"₹{total}"
        )


    with col3:

        budget = get_budget()

        remaining = budget - total

        st.metric(
            "Budget Remaining",
            f"₹{remaining}"
        )


    st.divider()


    st.header("👋 Welcome")

    st.write(
    """
    Welcome to **FinTrack AI**

    Manage your expenses easily.

    Features:
    - Add Expenses
    - View Expenses
    - Analytics Dashboard
    - Budget Tracking
    - Reports
    """
    )


# -------------------------------
# ADD EXPENSE
# -------------------------------

elif page == "➕ Add Expense":


    st.title("➕ Add Expense")


    expense_name = st.text_input(
        "Expense Name"
    )


    category = st.selectbox(
        "Category",
        [
            "Food",
            "Travel",
            "Shopping",
            "Bills",
            "Education",
            "Health",
            "Entertainment",
            "Other"
        ]
    )


    amount = st.number_input(
        "Amount (₹)",
        min_value=0,
        step=1
    )


    expense_date = st.date_input(
        "Expense Date"
    )


    if st.button("💾 Save Expense"):


        if expense_name.strip() == "":

            st.error(
                "Please enter expense name"
            )


        else:

            add_expense(
                str(expense_date),
                category,
                amount,
                expense_name
            )


            st.success(
                "✅ Expense saved successfully"
            )



# -------------------------------
# VIEW EXPENSES
# -------------------------------

elif page == "📋 View Expenses":


    st.title("📋 View Expenses")


    expenses = get_expenses()


    if expenses:


        df = pd.DataFrame(
            expenses,
            columns=[
                "ID",
                "Date",
                "Category",
                "Amount",
                "Description"
            ]
        )


        st.dataframe(
            df,
            hide_index=True,
            use_container_width=True
        )


    else:

        st.info(
            "No expenses found"
        )
# -------------------------------
# ANALYTICS
# -------------------------------

# -------------------------------
# ANALYTICS
# -------------------------------

elif page == "📊 Analytics":

    st.title("📊 Analytics Dashboard")

    expenses = get_expenses()

    if expenses:

        df = pd.DataFrame(
            expenses,
            columns=[
                "ID",
                "Date",
                "Category",
                "Amount",
                "Description"
            ]
        )

        total = df["Amount"].sum()

        st.metric(
            "💰 Total Spending",
            f"₹{total}"
        )


        category_df = (
            df.groupby("Category")["Amount"]
            .sum()
            .reset_index()
        )


        fig = px.pie(
            category_df,
            names="Category",
            values="Amount",
            title="Category Wise Expense"
        )

        st.plotly_chart(fig)


        st.subheader("Expense History")

        st.dataframe(
            df,
            hide_index=True,
            use_container_width=True
        )


        st.divider()

        st.subheader("🤖 AI Expense Insights")


        highest = get_highest_category()


        if highest:

            category = highest[0]
            amount = highest[1]

            st.success(
                f"Highest spending category: {category} - ₹{amount}"
            )


            st.write(
                f"💡 Suggestion: Reduce {category} expenses to save money."
            )

        else:

            st.info(
                "No AI insights available"
            )


    else:

        st.info(
            "No expense data available"
        )

       
# -------------------------------
# BUDGET
# -------------------------------

elif page == "💵 Budget":


    st.title(
        "💵 Budget Management"
    )


    budget_amount = st.number_input(
        "Set Monthly Budget (₹)",
        min_value=0,
        step=500
    )


    if st.button("Save Budget"):


        set_budget(
            budget_amount
        )


        st.success(
            "✅ Budget saved"
        )


    total_expense = get_total_expense()


    current_budget = get_budget()


    remaining = current_budget - total_expense


    col1, col2, col3 = st.columns(3)


    with col1:

        st.metric(
            "Total Expense",
            f"₹{total_expense}"
        )


    with col2:

        st.metric(
            "Budget",
            f"₹{current_budget}"
        )


    with col3:

        st.metric(
            "Remaining",
            f"₹{remaining}"
        )


    if remaining < 0:

        st.error(
            "⚠ Budget exceeded"
        )



# -------------------------------
# REPORTS
# -------------------------------

elif page == "📑 Reports":

    st.title("📑 Expense Reports")


    expenses = get_expenses()


    if expenses:


        df = pd.DataFrame(
            expenses,
            columns=[
                "ID",
                "Date",
                "Category",
                "Amount",
                "Description"
            ]
        )


        st.subheader("Expense Report")


        st.dataframe(
            df,
            hide_index=True,
            use_container_width=True
        )


        csv = df.to_csv(
            index=False
        )


        st.download_button(
            label="⬇ Download Report CSV",
            data=csv,
            file_name="expense_report.csv",
            mime="text/csv"
        )


    else:

        st.info(
            "No expenses available for report"
        )


# -------------------------------
# SETTINGS
# -------------------------------

# -------------------------------
# SETTINGS
# -------------------------------

elif page == "⚙ Settings":

    st.title("⚙ Settings")

    st.subheader("Application Settings")

    st.divider()

    theme = st.selectbox(
        "Select Theme",
        ["Light", "Dark"]
    )

    currency = st.selectbox(
        "Currency",
        ["₹ Indian Rupee", "$ US Dollar", "€ Euro"]
    )

    notifications = st.checkbox(
        "Enable Budget Notifications",
        value=True
    )

    st.divider()

    if st.button("💾 Save Settings"):
        st.success("✅ Settings saved successfully!")

    st.divider()

    st.subheader("About FinTrack AI")

    st.write("""
**Application:** FinTrack AI

**Version:** 1.0

**Developer:** Srija

**Purpose:** Smart Expense Tracking and Budget Management

### Technologies Used
- Python
- Streamlit
- SQLite
- Pandas
- Plotly
""")
    