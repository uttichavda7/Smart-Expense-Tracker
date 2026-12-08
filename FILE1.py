import pandas as pd

def load_data():
    df = pd.read_csv("smart_expense_dataset.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    return df

# Call the function
data = load_data()

# Display the dataset
print(data.head())

# Display total rows and columns
print(data.shape)