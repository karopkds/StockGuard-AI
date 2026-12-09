import pandas as pd
from pathlib import Path
from database import get_connection

# Project directory
project_dir = Path(__file__).resolve().parent.parent

# Cleaned dataset location
data_path = project_dir / "data" / "processed" / "retail_cleaned.parquet"

# Read the dataset
df = pd.read_parquet(data_path)

print("Dataset loaded successfully")

print("Dataset shape:", df.shape)

# Select product-related columns
product_columns = [
    "city_id",
    "store_id",
    "product_id",
    "first_category_id",
    "second_category_id",
    "third_category_id"
]

products = df[product_columns].copy()

# Remove duplicate product records
products = products.drop_duplicates()

products = products.reset_index(drop=True)

print("Unique product records:", len(products))

print(products.head())

# Connect to the database
connection = get_connection()

cursor = connection.cursor()

# Convert DataFrame records into tuples
product_records = list(products.itertuples(index=False, name=None))

# Insert product records
cursor.executemany("""
INSERT INTO products (
    city_id,
    store_id,
    product_id,
    first_category_id,
    second_category_id,
    third_category_id
)
VALUES (?, ?, ?, ?, ?, ?)
ON CONFLICT(city_id, store_id, product_id) DO NOTHING
""", product_records)

connection.commit()

# Verify the number of records
cursor.execute("SELECT COUNT(*) FROM products")

total_products = cursor.fetchone()[0]

print("Total products in database:", total_products)

#connection.close()

# Retrieve product IDs from database
product_mapping = pd.read_sql_query("""
SELECT id, city_id, store_id, product_id
FROM products
""", connection)

# Rename primary key column
product_mapping = product_mapping.rename(
    columns={"id": "product_ref_id"}
)

print(product_mapping.head())

# Match historical records with database product IDs
sales = df.merge(
    product_mapping,
    on=["city_id", "store_id", "product_id"],
    how="left",
    validate="many_to_one"
)

print("Sales records:", len(sales))

print("Missing product references:",
      sales["product_ref_id"].isnull().sum())

# Convert dates to SQLite-friendly format
sales["dt"] = pd.to_datetime(sales["dt"])

sales["dt"] = sales["dt"].dt.strftime("%Y-%m-%d")

# Rename stockout hours column
sales = sales.rename(
    columns={"stock_hour6_22_cnt": "stockout_hours"}
)

# Create daily stockout indicator
sales["daily_stockout"] = (
    sales["stockout_hours"] > 0
).astype(int)

# Select required database columns
sales_columns = [
    "product_ref_id",
    "dt",
    "sale_amount",
    "stockout_hours",
    "daily_stockout"
]

sales_history = sales[sales_columns].copy()

print(sales_history.head())

print("Final sales history shape:", sales_history.shape)

#connection.close()

# Check for missing product references
if sales_history["product_ref_id"].isnull().sum() > 0:
    connection.close()
    raise ValueError("Missing product references found")

# Convert sales records into tuples
sales_records = list(
    sales_history.itertuples(index=False, name=None)
)

# Insert historical sales records
cursor.executemany("""
INSERT INTO sales_history (
    product_ref_id,
    dt,
    sale_amount,
    stockout_hours,
    daily_stockout
)
VALUES (?, ?, ?, ?, ?)
ON CONFLICT(product_ref_id, dt) DO NOTHING
""", sales_records)

connection.commit()

# Verify total sales records
cursor.execute("SELECT COUNT(*) FROM sales_history")

total_sales = cursor.fetchone()[0]

print("Total sales records in database:", total_sales)

connection.close()