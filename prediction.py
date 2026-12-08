import streamlit as st
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

def show_prediction(df):

    st.title("🤖 AI Expense Prediction")

    expense_df = df[df['Type']=="Expense"].copy()

    expense_df["Month"] = expense_df["Date"].dt.month
    expense_df["Day"] = expense_df["Date"].dt.day

    X = expense_df[["Month","Day"]]
    y = expense_df["Amount"]

    X_train,X_test,y_train,y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train,y_train)

    month = st.selectbox(
        "Select Month",
        range(1,13)
    )

    day = st.selectbox(
        "Select Day",
        range(1,32)
    )

    if st.button("Predict Expense"):

        prediction = model.predict(
            [[month,day]]
        )

        st.success(
            f"Predicted Expense : ₹{prediction[0]:.2f}"
        )