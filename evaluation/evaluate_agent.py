import csv
import json
import sqlite3
import tempfile
import time
from pathlib import Path

from backend import database
from backend.agent.agent_service import run_agent


# Project directory
project_dir = Path(__file__).resolve().parent.parent

questions_path = project_dir / "evaluation" / "agent_questions.csv"
results_path = project_dir / "evaluation" / "agent_results.csv"
metrics_path = project_dir / "evaluation" / "evaluation_metrics.json"


# Read evaluation questions
with open(questions_path, "r", encoding="utf-8-sig") as file:

    reader = csv.DictReader(file, delimiter="\t")

    print("CSV columns:", reader.fieldnames)

    questions = list(reader)


# Store evaluation results
results = []

correct_routes = 0
correct_products = 0
total_product_questions = 0
valid_predictions = 0
total_prediction_questions = 0
knowledge_responses = 0
total_knowledge_questions = 0
service_errors = 0


# Create a temporary database
original_db = database.db_path

with tempfile.TemporaryDirectory() as temp_dir:

    test_db = Path(temp_dir) / "evaluation.db"

    source = sqlite3.connect(original_db)
    destination = sqlite3.connect(test_db)

    source.backup(destination)

    source.close()
    destination.close()

    database.db_path = test_db

    try:

        for item in questions:

            question_id = item["id"]
            question = item["question"]
            expected_tool = item["expected_tool"]
            expected_product_id = item["expected_product_id"]

            print("\nEvaluating question:", question_id)
            print("Question:", question)

            # Measure response time
            start_time = time.perf_counter()

            response = run_agent(question)

            end_time = time.perf_counter()

            response_time = round(end_time - start_time, 2)

            # Extract agent response
            actual_tool = response["selected_tool"]
            answer = response["answer"]
            reason = response["reason"]

            prediction = response["prediction"]
            knowledge = response["knowledge"]

            # Detect service failures
            service_error = reason in [
                "Unable to process your request.",
                "A required service is unavailable. Please try again.",
                "The AI assistant returned an invalid response."
            ]

            if service_error:
                service_errors += 1

            # Check tool selection
            route_correct = (
                expected_tool == actual_tool
                and not service_error
            )

            if route_correct:
                correct_routes += 1

            # Check product identification
            product_correct = "N/A"
            actual_product_id = ""

            if prediction is not None:
                actual_product_id = prediction["product_ref_id"]

            if expected_product_id != "":

                total_product_questions += 1

                product_correct = (
                    actual_product_id == int(expected_product_id)
                )

                if product_correct:
                    correct_products += 1

            # Check prediction consistency
            prediction_correct = "N/A"

            if expected_tool in ["prediction_tool", "both"]:

                total_prediction_questions += 1

                prediction_correct = False

                if prediction is not None:

                    risk_score = prediction["risk_score"]
                    threshold = prediction["threshold"]

                    expected_class = int(risk_score >= threshold)

                    prediction_correct = (
                        0 <= risk_score <= 1
                        and 0 <= threshold <= 1
                        and prediction["prediction"] == expected_class
                    )

                if prediction_correct:
                    valid_predictions += 1

            # Check knowledge response availability
            knowledge_available = "N/A"

            if expected_tool in ["knowledge_tool", "both"]:

                total_knowledge_questions += 1

                knowledge_available = False

                if knowledge is not None:

                    knowledge_available = bool(
                        knowledge.get("answer", "").strip()
                    )

                if knowledge_available:
                    knowledge_responses += 1

            # Save individual evaluation result
            result = {
                "id": question_id,
                "category": item["category"],
                "question": question,
                "expected_tool": expected_tool,
                "actual_tool": actual_tool,
                "route_correct": route_correct,
                "expected_product_id": expected_product_id,
                "actual_product_id": actual_product_id,
                "product_correct": product_correct,
                "prediction_correct": prediction_correct,
                "knowledge_available": knowledge_available,
                "service_error": service_error,
                "expected_answer": item["expected_answer"],
                "actual_answer": answer,
                "reason": reason,
                "knowledge_details": json.dumps(knowledge),
                "response_time_seconds": response_time,
                "answer_accuracy": "Pending Review",
                "source_grounding": "Pending Review"
            }

            results.append(result)

            print("Expected tool:", expected_tool)
            print("Actual tool:", actual_tool)
            print("Routing correct:", route_correct)
            print("Response time:", response_time, "seconds")

    finally:

        # Restore original database
        database.db_path = original_db


# Calculate evaluation metrics
total_questions = len(questions)

routing_accuracy = round(
    correct_routes / total_questions * 100, 2
)

product_accuracy = round(
    correct_products / total_product_questions * 100, 2
)

prediction_consistency = round(
    valid_predictions / total_prediction_questions * 100, 2
)

knowledge_response_rate = round(
    knowledge_responses / total_knowledge_questions * 100, 2
)

total_response_time = 0

for result in results:
    total_response_time += result["response_time_seconds"]

average_response_time = round(
    total_response_time / total_questions, 2
)


# Store evaluation metrics
metrics = {
    "total_questions": total_questions,
    "correct_routes": correct_routes,
    "incorrect_routes": total_questions - correct_routes,
    "routing_accuracy": routing_accuracy,
    "product_identification_accuracy": product_accuracy,
    "prediction_consistency": prediction_consistency,
    "knowledge_response_rate": knowledge_response_rate,
    "service_errors": service_errors,
    "average_response_time_seconds": average_response_time,
    "answer_accuracy": "Pending Manual Review",
    "source_grounding": "Pending Manual Review"
}


# Save evaluation results to CSV
with open(results_path, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=results[0].keys()
    )

    writer.writeheader()
    writer.writerows(results)


# Save metrics to JSON
with open(metrics_path, "w", encoding="utf-8") as file:

    json.dump(metrics, file, indent=4)


# Display final evaluation summary
print("\n================================")
print("STOCKGUARD AI - AGENT EVALUATION")
print("================================")

for key, value in metrics.items():
    print(key, ":", value)

print("\nEvaluation completed successfully.")
print("Results saved to:", results_path)
print("Metrics saved to:", metrics_path)