import sqlite3
import pytest

from unittest.mock import Mock
from fastapi.testclient import TestClient

from backend.api.main import app
from backend import database
from backend.services import alert_service
from backend.services import slack_service


client = TestClient(app)


# Create a temporary database for each test
@pytest.fixture(autouse=True)
def setup_test_database(tmp_path, monkeypatch):

    original_db = database.db_path
    test_db = tmp_path / "test_stockguard.db"

    assert original_db.exists(), "Original database not found"

    source = sqlite3.connect(original_db)
    destination = sqlite3.connect(test_db)

    try:
        source.backup(destination)
    finally:
        destination.close()
        source.close()

    monkeypatch.setattr(database, "db_path", test_db)


# Helper function to create a prediction
def create_test_prediction():

    response = client.post(
        "/predict",
        json={"product_ref_id": 1}
    )

    assert response.status_code == 201

    return response.json()["prediction_id"]


# Helper function to create an alert
def create_test_alert():

    prediction_id = create_test_prediction()

    response = client.post(
        "/alerts",
        json={
            "prediction_id": prediction_id,
            "message": "StockGuard AI test alert"
        }
    )

    assert response.status_code == 200

    return response.json()["alert_id"]


# Test 1 - Health endpoint
def test_health():

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert response.json()["application"] == "StockGuard AI"


# Test 2 - Get products
def test_get_products():

    response = client.get("/products")

    assert response.status_code == 200

    data = response.json()

    assert data["total_products"] > 0
    assert len(data["products"]) == data["total_products"]


# Test 3 - Product history
def test_product_history():

    response = client.get("/products/1/history")

    assert response.status_code == 200

    data = response.json()

    assert data["product"]["id"] == 1
    assert data["total_records"] > 0
    assert len(data["history"]) == data["total_records"]


# Test 4 - Valid ML prediction
def test_valid_prediction():

    response = client.post(
        "/predict",
        json={"product_ref_id": 1}
    )

    assert response.status_code == 201

    data = response.json()

    assert data["product_ref_id"] == 1
    assert data["prediction_id"] > 0
    assert 0 <= data["risk_score"] <= 1
    assert data["prediction"] in [0, 1]

    expected_prediction = int(
        data["risk_score"] >= data["threshold"]
    )

    assert data["prediction"] == expected_prediction


# Test 5 - Invalid product prediction
def test_invalid_prediction():

    response = client.post(
        "/predict",
        json={"product_ref_id": 999999}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"


# Test 6 - Create alert
def test_create_alert():

    prediction_id = create_test_prediction()

    response = client.post(
        "/alerts",
        json={
            "prediction_id": prediction_id,
            "message": "Test stockout alert"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["alert_id"] > 0
    assert data["prediction_id"] == prediction_id
    assert data["status"] == "pending"


# Test 7 - Approve alert
def test_approve_alert():

    alert_id = create_test_alert()

    response = client.post(
        f"/alerts/{alert_id}/approve"
    )

    assert response.status_code == 200
    assert response.json()["status"] == "approved"


# Test 8 - Reject alert
def test_reject_alert():

    alert_id = create_test_alert()

    response = client.post(
        f"/alerts/{alert_id}/reject"
    )

    assert response.status_code == 200
    assert response.json()["status"] == "rejected"


# Test 9 - Prevent sending a rejected alert
def test_send_rejected_alert(monkeypatch):

    alert_id = create_test_alert()

    response = client.post(
        f"/alerts/{alert_id}/reject"
    )

    assert response.status_code == 200

    mock_slack = Mock()

    monkeypatch.setattr(
        alert_service,
        "send_slack_message",
        mock_slack
    )

    with pytest.raises(
        ValueError,
        match="Alert not found or not approved"
    ):
        alert_service.send_approved_alert(alert_id)

    mock_slack.assert_not_called()


# Test 10 - Real Slack integration
def test_slack_notification():

    prediction_id = create_test_prediction()

    response = client.post(
        "/alerts",
        json={
            "prediction_id": prediction_id,
            "message": "StockGuard AI - Pytest Slack integration test successful."
        }
    )

    assert response.status_code == 200

    alert_id = response.json()["alert_id"]

    # Approve the alert
    response = client.post(
        f"/alerts/{alert_id}/approve"
    )

    assert response.status_code == 200
    assert response.json()["status"] == "approved"

    # Send actual Slack notification
    response = client.post(
        f"/alerts/{alert_id}/send"
    )

    assert response.status_code == 200
    assert response.json()["status"] == "sent"