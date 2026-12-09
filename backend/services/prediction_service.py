import joblib
from pathlib import Path
import pandas as pd
from backend.database import get_connection

# Locate the project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Locate the saved model
MODEL_PATH = BASE_DIR / "models" / "stockout_model.joblib"

# Load the saved model artifact
model_artifact = joblib.load(MODEL_PATH)

# Retrieve product details and historical sales
def get_prediction_data(product_ref_id):

    connection = get_connection()

    cursor = connection.cursor()

    try:
        # Retrieve product details
        cursor.execute("""
        SELECT *
        FROM products
        WHERE id = ?
        """, (product_ref_id,))

        product = cursor.fetchone()

        if product is None:
            raise ValueError("Product not found")

        # Retrieve latest 14 historical records
        history = pd.read_sql_query("""
        SELECT dt, sale_amount, stockout_hours, daily_stockout
        FROM sales_history
        WHERE product_ref_id = ?
        ORDER BY dt DESC
        LIMIT 14
        """, connection, params=(product_ref_id,))

        # Check sufficient historical data
        if len(history) < 14:
            raise ValueError("Insufficient historical data")

        # Convert date column
        history["dt"] = pd.to_datetime(history["dt"])

        # Arrange from oldest to newest
        history = history.sort_values("dt")

        history = history.reset_index(drop=True)
        
        # Check whether historical dates are consecutive
        date_difference = history["dt"].diff().dropna()

        if not (date_difference == pd.Timedelta(days=1)).all():
         raise ValueError("Historical data contains missing dates")

        return dict(product), history

    finally:
        connection.close()
# Generate features for model inference
def generate_features(product, history):

    # Calculate prediction anchor date
    prediction_date = history["dt"].iloc[-1] + pd.Timedelta(days=1)

    features = {}

    # Product and store features
    features["store_id"] = product["store_id"]
    features["product_id"] = product["product_id"]

    features["first_category_id"] = product["first_category_id"]
    features["second_category_id"] = product["second_category_id"]
    features["third_category_id"] = product["third_category_id"]

    # Historical sales features
    features["sales_lag_1"] = history["sale_amount"].iloc[-1]
    features["sales_lag_7"] = history["sale_amount"].iloc[-7]
    features["sales_lag_14"] = history["sale_amount"].iloc[-14]

    features["sales_avg_7"] = history["sale_amount"].tail(7).mean()
    features["sales_avg_14"] = history["sale_amount"].mean()

    # Historical stockout features
    features["stockout_lag_1"] = history["daily_stockout"].iloc[-1]

    features["stockout_count_7"] = history["daily_stockout"].tail(7).sum()

    features["stockout_count_14"] = history["daily_stockout"].sum()

    features["stockout_hours_avg_7"] = history["stockout_hours"].tail(7).mean()

    # Calendar features
    features["day_of_week"] = prediction_date.day_of_week
    features["month"] = prediction_date.month

    features["is_weekend"] = int(prediction_date.day_of_week >= 5)

    # Convert features into a DataFrame
    input_data = pd.DataFrame([features])

    # Maintain the original training feature order
    input_data = input_data[feature_cols]

    return input_data, prediction_date

# Generate stockout prediction
def predict_stockout(product_ref_id):

    # Retrieve product and historical data
    product, history = get_prediction_data(product_ref_id)

    # Generate model input features
    input_data, prediction_date = generate_features(
        product, history
    )

    # Generate stockout risk score
    risk_score = model.predict_proba(input_data)[0][1]

    # Compare risk score with threshold
    if risk_score >= threshold:
        prediction = 1
        risk_level = "High Risk"

    else:
        prediction = 0
        risk_level = "Below Threshold"

    # Calculate forecast period
    forecast_start = prediction_date + pd.Timedelta(days=1)
    forecast_end = prediction_date + pd.Timedelta(days=7)

    # Prepare prediction result
    result = {
        "product_ref_id": product_ref_id,
        "store_id": product["store_id"],
        "product_id": product["product_id"],
        "prediction_date": str(prediction_date.date()),
        "forecast_start": str(forecast_start.date()),
        "forecast_end": str(forecast_end.date()),
        "risk_score": float(risk_score),
        "threshold": float(threshold),
        "prediction": prediction,
        "risk_level": risk_level,
        "model_name": model_name
    }

    return result

# Save prediction to database
def save_prediction(result):

    connection = get_connection()

    cursor = connection.cursor()

    try:

        cursor.execute("""
        INSERT INTO predictions (
            product_ref_id,
            prediction_date,
            risk_score,
            threshold,
            predicted_stockout,
            model_name
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
            result["product_ref_id"],
            result["prediction_date"],
            result["risk_score"],
            result["threshold"],
            result["prediction"],
            result["model_name"]
        ))

        connection.commit()

        prediction_id = cursor.lastrowid

        return prediction_id

    finally:
        connection.close()

# Extract model information
model = model_artifact["model"]

model_name = model_artifact["model_name"]

threshold = model_artifact["threshold"]

feature_cols = model_artifact["features"]

# Display model information
print("Model loaded successfully")
print("Model name:", model_name)
#print("Prediction threshold:", threshold)
print("Total features:", len(feature_cols))
print("Prediction threshold:", round(threshold, 2))

# Test prediction and database insertion
if __name__ == "__main__":

    result = predict_stockout(1)

    prediction_id = save_prediction(result)

    print("\nStockout Prediction Result:")

    for key, value in result.items():
        print(key, ":", value)

    print("\nPrediction saved successfully")

    print("Prediction ID:", prediction_id)