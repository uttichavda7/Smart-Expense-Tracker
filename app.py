import streamlit as st

from data_loader import load_data
from dashboard import show_dashboard
from analysis import show_analysis
from prediction import show_prediction
from recommendation import show_recommendation

st.set_page_config(
    page_title="AI Smart Expense Tracker",
    page_icon="💰",
    layout="wide"
)

df = load_data()

st.sidebar.title("💰 Smart Expense Tracker")

menu = st.sidebar.radio(
    "Choose Page",
    [
        "Dashboard",
        "Expense Analysis",
        "AI Prediction",
        "Recommendations"
    ]
)

if menu == "Dashboard":
    show_dashboard(df)

elif menu == "Expense Analysis":
    show_analysis(df)

elif menu == "AI Prediction":
    show_prediction(df)

elif menu == "Recommendations":
    show_recommendation(df)