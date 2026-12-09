from database import get_connection

connection = get_connection()

cursor = connection.cursor()

# Check total records in each table
tables = [
    "products",
    "sales_history",
    "predictions",
    "alerts"
]

for table in tables:

    cursor.execute(f"SELECT COUNT(*) FROM {table}")

    count = cursor.fetchone()[0]

    print(table, ":", count)
    
# Check foreign key violations
cursor.execute("PRAGMA foreign_key_check")

violations = cursor.fetchall()

print("Foreign key violations:", len(violations))

# Check database integrity
cursor.execute("PRAGMA integrity_check")

result = cursor.fetchone()[0]

print("Database integrity:", result)

# Check historical records per product
cursor.execute("""
SELECT products.id, COUNT(sales_history.id)
FROM products
LEFT JOIN sales_history
ON products.id = sales_history.product_ref_id
GROUP BY products.id
HAVING COUNT(sales_history.id) != 90
""")

invalid_products = cursor.fetchall()

print("Products with incorrect history count:",
      len(invalid_products))

# Check stockout indicator consistency
cursor.execute("""
SELECT COUNT(*)
FROM sales_history
WHERE daily_stockout !=
    CASE
        WHEN stockout_hours > 0 THEN 1
        ELSE 0
    END
""")

invalid_stockouts = cursor.fetchone()[0]

print("Invalid stockout records:", invalid_stockouts)

connection.close()