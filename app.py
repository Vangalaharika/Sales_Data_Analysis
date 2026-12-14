import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# Dashboard title
st.title("📊 Sales Data Analysis Dashboard")

st.write("Welcome to the Sales Data Analysis Project!")

# Load dataset
df = pd.read_csv("dataset/sales_data.csv")

# Calculate sales, cost and profit
df["Sales"] = df["Quantity"] * df["Unit_Price"]

df["Cost"] = df["Quantity"] * df["Unit_Cost"]

df["Profit"] = df["Sales"] - df["Cost"]

# Display dataset size
st.subheader("Dataset Overview")

st.write("Total Records:", len(df))

st.write("Total Columns:", len(df.columns))

# Display sales data
st.subheader("Sales Dataset")

st.dataframe(df.head(10))