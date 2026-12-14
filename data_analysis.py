import pandas as pd

# Load the sales dataset
df = pd.read_csv("dataset/sales_data.csv")

# Display first 5 records
print("FIRST 5 RECORDS:")
print(df.head())

# Display dataset information
print("\nDATASET INFORMATION:")
print(df.info())

# Display number of rows and columns
print("\nDATASET SHAPE:")
print(df.shape)

# Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Calculate total sales
df["Sales"] = df["Quantity"] * df["Unit_Price"]

# Calculate total cost
df["Cost"] = df["Quantity"] * df["Unit_Cost"]

# Calculate profit
df["Profit"] = df["Sales"] - df["Cost"]

# Display sales summary
print("\nSALES SUMMARY:")
print("Total Sales:", df["Sales"].sum())
print("Total Cost:", df["Cost"].sum())
print("Total Profit:", df["Profit"].sum())
print("Total Orders:", df["Order_ID"].nunique())
print("Average Order Value:", df["Sales"].sum() / df["Order_ID"].nunique())