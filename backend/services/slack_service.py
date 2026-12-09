import os
import requests
from pathlib import Path
from dotenv import load_dotenv


# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Load environment variables
load_dotenv(BASE_DIR / ".env")

# Get Slack webhook URL
SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")


def send_slack_message(message):

    if not SLACK_WEBHOOK_URL:
        raise ValueError("Slack webhook URL is missing.")

    payload = {
        "text": message
    }

    response = requests.post(
        SLACK_WEBHOOK_URL,
        json=payload,
        timeout=15
    )

    response.raise_for_status()

    return {
        "status": "success",
        "message": "Slack notification sent successfully."
    }


if __name__ == "__main__":

    message = "StockGuard AI - Slack integration test successful."

    result = send_slack_message(message)

    print(result)