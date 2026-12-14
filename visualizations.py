import pandas as pd
import plotly.express as px

# Load dataset
df = pd.read_csv("dataset/sales_data.csv")

# Calculate sales and profit
df["Sales"] = df["Quantity"] * df["Unit_Price"]
df["Profit"] = (
    df["Quantity"] * df["Unit_Price"]
    - df["Quantity"] * df["Unit_Cost"]
)

# Convert order date into datetime format
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# 1. Monthly Sales Chart
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Sales"].sum().reset_index()

fig1 = px.line(
    monthly_sales,
    x="Month",
    y="Sales",
    title="Monthly Sales Trend",
    markers=True
)

fig1.show()

# 2. Category-wise Sales Chart
category_sales = df.groupby("Category")["Sales"].sum().reset_index()

fig2 = px.bar(
    category_sales,
    x="Category",
    y="Sales",
    title="Category-wise Sales"
)

fig2.show()

# 3. Region-wise Sales Chart
region_sales = df.groupby("Region")["Sales"].sum().reset_index()

fig3 = px.pie(
    region_sales,
    names="Region",
    values="Sales",
    title="Region-wise Sales Distribution"
)

fig3.show()

# 4. Top 5 Products
product_sales = (
    df.groupby("Product")["Sales"]
    .sum()
    .reset_index()
    .sort_values(by="Sales", ascending=False)
    .head(5)
)

fig4 = px.bar(
    product_sales,
    x="Product",
    y="Sales",
    title="Top 5 Products by Sales"
)

fig4.show()

print("All charts created successfully!")