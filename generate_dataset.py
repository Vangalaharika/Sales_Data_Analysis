import pandas as pd
import random
import os

# Make random data reproducible
random.seed(42)

# Product details: Category, Selling Price, Cost Price
products = {
    "Laptop": ("Electronics", 55000, 42000),
    "Mobile": ("Electronics", 20000, 14000),
    "Headphones": ("Electronics", 2500, 1200),
    "Keyboard": ("Accessories", 1500, 700),
    "Mouse": ("Accessories", 800, 350), 
    "Chair": ("Furniture", 5000, 3200),
    "Table": ("Furniture", 8000, 5500),
    "Notebook": ("Stationery", 100, 45),
    "Pen": ("Stationery", 20, 8),
    "Bag": ("Accessories", 1800, 900)
}

regions = ["North", "South", "East", "West"]

customers = [
    "Rahul", "Priya", "Arjun", "Sneha",
    "Kiran", "Ananya", "Ravi", "Meena"
]

payment_modes = ["UPI", "Cash", "Credit Card", "Debit Card"]

records = []

# Generate 500 sales records
for i in range(1, 501):

    product = random.choice(list(products.keys()))

    category, price, cost = products[product]

    quantity = random.randint(1, 10)

    records.append({
        "Order_ID": f"ORD{i:04d}",
        "Order_Date": pd.Timestamp("2025-01-01")
                      + pd.Timedelta(days=random.randint(0, 364)),
        "Product": product,
        "Category": category,
        "Region": random.choice(regions),
        "Quantity": quantity,
        "Unit_Price": price,
        "Unit_Cost": cost,
        "Customer": random.choice(customers),
        "Payment_Mode": random.choice(payment_modes)
    })

# Convert records into a DataFrame
df = pd.DataFrame(records)

# Create dataset folder if it doesn't exist
os.makedirs("dataset", exist_ok=True)

# Save data as CSV
df.to_csv("dataset/sales_data.csv", index=False)

print("Dataset generated successfully!")
print("Total records:", len(df))
print(df.head())