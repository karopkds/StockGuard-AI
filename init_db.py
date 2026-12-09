from database import get_connection

connection = get_connection()

cursor = connection.cursor()

# Creating products table
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    city_id INTEGER NOT NULL,
    store_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    first_category_id INTEGER NOT NULL,
    second_category_id INTEGER NOT NULL,
    third_category_id INTEGER NOT NULL,
    UNIQUE(city_id, store_id, product_id)
)
""")

# Creating sales history table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_ref_id INTEGER NOT NULL,
    dt TEXT NOT NULL,
    sale_amount REAL NOT NULL,
    stockout_hours INTEGER NOT NULL,
    daily_stockout INTEGER NOT NULL,

    FOREIGN KEY (product_ref_id)
        REFERENCES products(id),

    UNIQUE(product_ref_id, dt),

    CHECK(daily_stockout IN (0, 1))
)
""")

# Creating predictions table
cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions (
    prediction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_ref_id INTEGER NOT NULL,
    prediction_date TEXT NOT NULL,
    risk_score REAL NOT NULL,
    threshold REAL NOT NULL,
    predicted_stockout INTEGER NOT NULL,
    model_name TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (product_ref_id)
        REFERENCES products(id),

    CHECK(risk_score BETWEEN 0 AND 1),
    CHECK(threshold BETWEEN 0 AND 1),
    CHECK(predicted_stockout IN (0, 1))
)
""")

# Creating alerts table
cursor.execute("""
CREATE TABLE IF NOT EXISTS alerts (
    alert_id INTEGER PRIMARY KEY AUTOINCREMENT,
    prediction_id INTEGER NOT NULL,
    message TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending',
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    approved_at TEXT,
    sent_at TEXT,

    FOREIGN KEY (prediction_id)
        REFERENCES predictions(prediction_id),

    CHECK(status IN (
        'pending',
        'approved',
        'rejected',
        'sent',
        'failed'
    ))
)
""")

# Create index for prediction history
cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_predictions_product
ON predictions(product_ref_id)
""")

# Create index for alert lookup
cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_alerts_prediction
ON alerts(prediction_id)
""")

connection.commit()

print("Products table created successfully")
print("Sales history table created successfully")
print("Predictions table created successfully")
print("Alerts table created successfully")
print("Database indexes created successfully")

connection.close()