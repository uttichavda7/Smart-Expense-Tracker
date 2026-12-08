import streamlit as st
import plotly.express as px

def show_analysis(df):

    st.title("📈 Expense Analysis")

    expense_df = df[df['Type']=="Expense"]

    category_data = expense_df.groupby(
        "Category"
    )["Amount"].sum().reset_index()

    fig = px.bar(
        category_data,
        x="Category",
        y="Amount",
        color="Amount",
        title="Category Wise Expense"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    fig2 = px.pie(
        category_data,
        values="Amount",
        names="Category",
        title="Expense Distribution"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )