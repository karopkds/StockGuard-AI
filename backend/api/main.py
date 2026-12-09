from fastapi import FastAPI, HTTPException
from backend.database import get_connection
from pydantic import BaseModel, Field
import logging
from backend.agent.agent_service import run_agent
from fastapi.middleware.cors import CORSMiddleware

from backend.services.alert_service import (
    create_alert,
    approve_alert,
    reject_alert,
    send_approved_alert,
    get_alerts
)

from backend.services.prediction_service import (
    predict_stockout,
    save_prediction
)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="StockGuard AI",
    description="Inventory Stockout Prediction API",
    version="1.0.0"
)

# Allow React frontend to access the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"]
)

# Prediction request schema
class PredictionRequest(BaseModel):

    product_ref_id: int = Field(gt=0)

class ChatRequest(BaseModel):

    question: str = Field(min_length=1)

class AlertRequest(BaseModel):

    prediction_id: int
    message: str
    
@app.post("/alerts")
def create_new_alert(request: AlertRequest):

    result = create_alert(
        request.prediction_id,
        request.message
    )

    return result

@app.post("/alerts/{alert_id}/approve")
def approve_existing_alert(alert_id: int):

    result = approve_alert(alert_id)

    return result

@app.post("/alerts/{alert_id}/reject")
def reject_existing_alert(alert_id: int):

    result = reject_alert(alert_id)

    return result

@app.post("/alerts/{alert_id}/send")
def send_existing_alert(alert_id: int):

    result = send_approved_alert(alert_id)

    return result
    
# Retrieve all alerts
@app.get("/alerts")
def list_alerts():

    result = get_alerts()

    return result


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "application": "StockGuard AI"
    }
    
# Retrieve all products
@app.get("/products")
def get_products():

    connection = get_connection()

    cursor = connection.cursor()

    try:
        cursor.execute("""
        SELECT *
        FROM products
        ORDER BY store_id, product_id
        """)

        rows = cursor.fetchall()

        products = []

        for row in rows:
            products.append(dict(row))

        return {
            "total_products": len(products),
            "products": products
        }
        

    finally:
        connection.close()
        
# Retrieve historical sales for a product
@app.get("/products/{id}/history")
def get_product_history(id: int):

    connection = get_connection()

    cursor = connection.cursor()

    try:
        # Check whether the product exists
        cursor.execute("""
        SELECT *
        FROM products
        WHERE id = ?
        """, (id,))

        product = cursor.fetchone()

        if product is None:
            raise HTTPException(
                status_code=404,
                detail="Product not found"
            )

        # Retrieve historical sales
        cursor.execute("""
        SELECT dt, sale_amount, stockout_hours, daily_stockout
        FROM sales_history
        WHERE product_ref_id = ?
        ORDER BY dt ASC
        """, (id,))

        rows = cursor.fetchall()

        history = []

        for row in rows:
            history.append(dict(row))

        return {
            "product": dict(product),
            "total_records": len(history),
            "history": history
        }

    finally:
        connection.close()
        
# Retrieve dashboard statistics
@app.get("/dashboard")
def get_dashboard():

    connection = get_connection()

    cursor = connection.cursor()

    try:
        # Total product-store combinations
        cursor.execute("SELECT COUNT(*) FROM products")
        total_products = cursor.fetchone()[0]

        # Total unique products
        cursor.execute("""
        SELECT COUNT(DISTINCT product_id)
        FROM products
        """)
        unique_products = cursor.fetchone()[0]

        # Total stores
        cursor.execute("""
        SELECT COUNT(DISTINCT store_id)
        FROM products
        """)
        total_stores = cursor.fetchone()[0]

        # Total historical records
        cursor.execute("SELECT COUNT(*) FROM sales_history")
        total_records = cursor.fetchone()[0]

        # Total stockout records
        cursor.execute("""
        SELECT COUNT(*)
        FROM sales_history
        WHERE daily_stockout = 1
        """)
        stockout_records = cursor.fetchone()[0]

        # Total non-stockout records
        non_stockout_records = total_records - stockout_records

        # Calculate historical stockout rate
        stockout_rate = 0

        if total_records > 0:
            stockout_rate = round(
                (stockout_records / total_records) * 100, 2
            )

        # Total predictions
        cursor.execute("SELECT COUNT(*) FROM predictions")
        total_predictions = cursor.fetchone()[0]

        # Total alerts
        cursor.execute("SELECT COUNT(*) FROM alerts")
        total_alerts = cursor.fetchone()[0]

        return {
            "total_products": total_products,
            "unique_products": unique_products,
            "total_stores": total_stores,
            "total_records": total_records,
            "stockout_records": stockout_records,
            "non_stockout_records": non_stockout_records,
            "stockout_rate": stockout_rate,
            "total_predictions": total_predictions,
            "total_alerts": total_alerts
        }

    finally:
        connection.close()
        
# Generate and save stockout prediction
@app.post("/predict", status_code=201)
def create_prediction(request: PredictionRequest):

    try:

        # Generate prediction
        result = predict_stockout(
            request.product_ref_id
        )

        # Save prediction to database
        prediction_id = save_prediction(result)

        # Add prediction ID to response
        result["prediction_id"] = prediction_id

        return result

    except ValueError as error:

        if str(error) == "Product not found":
            raise HTTPException(
                status_code=404,
                detail="Product not found"
            )

        if str(error) in [
            "Insufficient historical data",
            "Historical data contains missing dates"
        ]:
            raise HTTPException(
                status_code=422,
                detail=str(error)
            )

        logger.exception("Prediction processing failed")

        raise HTTPException(
            status_code=500,
            detail="Prediction failed"
        )

    except Exception:

        logger.exception("Prediction processing failed")

        raise HTTPException(
            status_code=500,
            detail="Prediction failed"
        )
        
@app.post("/chat")
def chat_with_agent(request: ChatRequest):

    result = run_agent(request.question)

    return result