from backend.database import get_connection
from backend.services.slack_service import send_slack_message


# Create a new pending alert
def create_alert(prediction_id, message):

    connection = get_connection()

    cursor = connection.cursor()

    try:

        # Check whether the prediction exists
        cursor.execute("""
        SELECT prediction_id
        FROM predictions
        WHERE prediction_id = ?
        """, (prediction_id,))

        prediction = cursor.fetchone()

        if prediction is None:
            raise ValueError("Prediction not found")

        # Insert a pending alert
        cursor.execute("""
        INSERT INTO alerts (
            prediction_id,
            message,
            status
        )
        VALUES (?, ?, ?)
        """, (prediction_id, message, "pending"))

        alert_id = cursor.lastrowid

        connection.commit()

        return {
            "alert_id": alert_id,
            "prediction_id": prediction_id,
            "message": message,
            "status": "pending"
        }

    finally:

        connection.close()
        
# Approve a pending alert
def approve_alert(alert_id):

    connection = get_connection()

    cursor = connection.cursor()

    try:

        # Approve only pending alerts
        cursor.execute("""
        UPDATE alerts
        SET status = 'approved',
            approved_at = CURRENT_TIMESTAMP
        WHERE alert_id = ?
        AND status = 'pending'
        """, (alert_id,))

        if cursor.rowcount == 0:
            raise ValueError("Alert not found or not pending")

        connection.commit()

        return {
            "alert_id": alert_id,
            "status": "approved",
            "message": "Alert approved successfully"
        }

    finally:

        connection.close()
        
# Reject a pending alert
def reject_alert(alert_id):

    connection = get_connection()

    cursor = connection.cursor()

    try:

        cursor.execute("""
        UPDATE alerts
        SET status = 'rejected'
        WHERE alert_id = ?
        AND status = 'pending'
        """, (alert_id,))

        if cursor.rowcount == 0:
            raise ValueError("Alert not found or not pending")

        connection.commit()

        return {
            "alert_id": alert_id,
            "status": "rejected",
            "message": "Alert rejected successfully"
        }

    finally:

        connection.close()
        
# Send an approved alert to Slack
def send_approved_alert(alert_id):

    connection = get_connection()

    cursor = connection.cursor()

    try:

        # Retrieve the approved alert
        cursor.execute("""
        SELECT message
        FROM alerts
        WHERE alert_id = ?
        AND status = 'approved'
        """, (alert_id,))

        alert = cursor.fetchone()

        if alert is None:
            raise ValueError("Alert not found or not approved")

        message = alert[0]

        # Send the message to Slack
        result = send_slack_message(message)

        # Update the delivery status
        if result["status"] == "success":

            cursor.execute("""
            UPDATE alerts
            SET status = 'sent',
                sent_at = CURRENT_TIMESTAMP
            WHERE alert_id = ?
            """, (alert_id,))

            status = "sent"

        else:

            cursor.execute("""
            UPDATE alerts
            SET status = 'failed'
            WHERE alert_id = ?
            """, (alert_id,))

            status = "failed"

        connection.commit()

        return {
            "alert_id": alert_id,
            "status": status,
            "message": result["message"]
        }

    finally:

        connection.close()
        
# Retrieve all alerts from the database
def get_alerts():

    connection = get_connection()

    cursor = connection.cursor()

    try:

        cursor.execute("""
        SELECT alert_id,
               prediction_id,
               message,
               status,
               created_at,
               approved_at,
               sent_at
        FROM alerts
        ORDER BY alert_id DESC
        """)

        alerts = cursor.fetchall()

        result = []

        for alert in alerts:

            result.append(dict(alert))

        return result

    finally:

        connection.close()
        
if __name__ == "__main__":

    alerts = get_alerts()

    for alert in alerts:

        print(alert)

        print("-------------------------")