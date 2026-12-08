import streamlit as st

def show_dashboard(df):

    st.title("📊 Dashboard")

    total_income = df[df['Type']=='Income']['Amount'].sum()

    total_expense = df[df['Type']=='Expense']['Amount'].sum()

    savings = total_income - total_expense

    col1,col2,col3 = st.columns(3)

    col1.metric(
        "Total Income",
        f"₹{total_income:,.2f}"
    )

    col2.metric(
        "Total Expense",
        f"₹{total_expense:,.2f}"
    )

    col3.metric(
        "Savings",
        f"₹{savings:,.2f}"
    )

    st.subheader("Transactions")

    st.dataframe(df.tail(10))