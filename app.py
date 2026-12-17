
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# Dashboard title
st.title("📊 Sales Data Analysis Dashboard")
st.write("Welcome to the Sales Data Analysis Project!")

# Load dataset (only once)
df = pd.read_csv("dataset/sales_data.csv")

# Convert order date
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Calculate sales, cost and profit
df["Sales"] = df["Quantity"] * df["Unit_Price"]
df["Cost"] = df["Quantity"] * df["Unit_Cost"]
df["Profit"] = df["Sales"] - df["Cost"]

# -------------------------------
# STEP 1: DASHBOARD FILTERS
# -------------------------------

st.sidebar.header("Filter Sales Data")

regions = ["All"] + sorted(df["Region"].unique().tolist())
selected_region = st.sidebar.selectbox("Select Region", regions)

categories = ["All"] + sorted(df["Category"].unique().tolist())
selected_category = st.sidebar.selectbox("Select Category", categories)

products = ["All"] + sorted(df["Product"].unique().tolist())
selected_product = st.sidebar.selectbox("Select Product", products)
# Date range filter
st.sidebar.subheader("Filter by Date")

start_date = st.sidebar.date_input(
    "Start Date",
    df["Order_Date"].min().date()
)

end_date = st.sidebar.date_input(
    "End Date",
    df["Order_Date"].max().date()
)

# Apply filters
filtered_df = df.copy()

if selected_region != "All":
    filtered_df = filtered_df[
        filtered_df["Region"] == selected_region
    ]

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == selected_category
    ]

if selected_product != "All":
    filtered_df = filtered_df[
        filtered_df["Product"] == selected_product
    ]
    
    # Apply date filter
if start_date > end_date:
    st.sidebar.error("Start date cannot be after end date.")
    filtered_df = filtered_df.iloc[0:0]
else:
    filtered_df = filtered_df[
        (filtered_df["Order_Date"].dt.date >= start_date)
        &
        (filtered_df["Order_Date"].dt.date <= end_date)
    ]

# -------------------------------
# STEP 2: KPI CALCULATIONS
# -------------------------------

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order_ID"].nunique()

average_order_value = (
    total_sales / total_orders if total_orders > 0 else 0
)

st.subheader("Business Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"₹{total_sales:,.2f}")
col2.metric("Total Profit", f"₹{total_profit:,.2f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Average Order Value", f"₹{average_order_value:,.2f}")

# -------------------------------
# STEP 3: MONTHLY SALES CHART
# -------------------------------

chart_df = filtered_df.copy()

chart_df["Month"] = (
    chart_df["Order_Date"].dt.to_period("M").astype(str)
)

monthly_sales = (
    chart_df.groupby("Month")["Sales"]
    .sum()
    .reset_index()
)

st.subheader("Monthly Sales Trend")

fig1 = px.line(
    monthly_sales,
    x="Month",
    y="Sales",
    markers=True,
    title="Month-wise Sales"
)

st.plotly_chart(fig1, use_container_width=True)

# -------------------------------
# STEP 4: CATEGORY-WISE SALES
# -------------------------------

category_sales = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
    .reset_index()
)

st.subheader("Category-wise Sales")

fig2 = px.bar(
    category_sales,
    x="Category",
    y="Sales",
    color="Category",
    title="Sales by Product Category"
)

st.plotly_chart(fig2, use_container_width=True)

# -------------------------------
# STEP 5: REGION-WISE SALES
# -------------------------------

region_sales = (
    filtered_df.groupby("Region")["Sales"]
    .sum()
    .reset_index()
)

st.subheader("Region-wise Sales")

fig3 = px.pie(
    region_sales,
    names="Region",
    values="Sales",
    title="Sales Distribution by Region"
)

st.plotly_chart(fig3, use_container_width=True)

# -------------------------------
# STEP 6: TOP 5 PRODUCTS
# -------------------------------

product_sales = (
    filtered_df.groupby("Product")["Sales"]
    .sum()
    .reset_index()
)

product_sales = product_sales.sort_values(
    by="Sales",
    ascending=False
)

top_products = product_sales.head(5)

st.subheader("Top 5 Products by Sales")

fig4 = px.bar(
    top_products,
    x="Product",
    y="Sales",
    color="Product",
    title="Top 5 Best-Selling Products"
)

st.plotly_chart(fig4, use_container_width=True)

# -------------------------------
# STEP 7: PAYMENT METHOD ANALYSIS
# -------------------------------

payment_data = (
    filtered_df.groupby("Payment_Mode")["Order_ID"]
    .nunique()
    .reset_index()
)

payment_data.columns = ["Payment Mode", "Total Orders"]

st.subheader("Payment Method Analysis")

fig5 = px.pie(
    payment_data,
    names="Payment Mode",
    values="Total Orders",
    title="Orders by Payment Method",
    hole=0.4
)

st.plotly_chart(fig5, use_container_width=True)

# -------------------------------
# STEP 8: DISPLAY FILTERED DATA
# -------------------------------

st.subheader("Filtered Sales Records")

st.dataframe(filtered_df, use_container_width=True)

st.write("Number of filtered records:", len(filtered_df))
# Download filtered sales data
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Sales Report",
    data=csv,
    file_name="sales_report.csv",
    mime="text/csv"
)
