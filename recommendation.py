import streamlit as st

def show_recommendation(df):

    st.title("🧠 Smart Recommendations")

    expense_df = df[df['Type']=="Expense"]

    category_expense = expense_df.groupby(
        "Category"
    )['Amount'].sum()

    highest = category_expense.idxmax()

    st.subheader(
        f"Highest Expense Category : {highest}"
    )

    if highest == "Food":

        st.warning(
            "Food spending is high. Reduce online orders."
        )

    elif highest == "Shopping":

        st.warning(
            "Shopping expenses are high. Set monthly limits."
        )

    elif highest == "Rent":

        st.warning(
            "Rent is consuming most expenses."
        )

    else:

        st.info(
            "Maintain current spending pattern."
        )

    st.subheader("Top Categories")

    st.table(
        category_expense.sort_values(
            ascending=False
        ).head(10)
    )