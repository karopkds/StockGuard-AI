import ollama
import json
from pathlib import Path
from backend.agent.tools import prediction_tool, knowledge_tool
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)


# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Agent prompt location
PROMPT_PATH = BASE_DIR / "prompts" / "agent_prompt_v3.txt"

# Load agent prompt
with open(PROMPT_PATH, "r", encoding="utf-8") as file:
    agent_prompt = file.read()


def select_tool(question):

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "system",
                "content": agent_prompt
            },
            {
                "role": "user",
                "content": question
            }
        ],
        format="json",
        options={"temperature": 0}
    )

    response_text = response["message"]["content"]

    result = json.loads(response_text)

    result = validate_decision(result)

    return result


def validate_decision(decision):

    if not isinstance(decision, dict):
        return {
            "tool": "none",
            "product_ref_id": None,
            "reason": "Invalid agent response."
        }

    tool = decision.get("tool")
    product_ref_id = decision.get("product_ref_id")
    reason = decision.get("reason")

    allowed_tools = [
        "prediction_tool",
        "knowledge_tool",
        "both",
        "none"
    ]

    # Check whether the selected tool is valid
    if tool not in allowed_tools:
        return {
            "tool": "none",
            "product_ref_id": None,
            "reason": "Invalid tool selected."
        }

    # Validate product ID for prediction requests
    if tool == "prediction_tool" or tool == "both":

        if type(product_ref_id) is not int or product_ref_id <= 0:
            return {
                "tool": "none",
                "product_ref_id": None,
                "reason": "A valid product reference ID is required."
            }

    # Check whether the agent provided a reason
    if not isinstance(reason, str) or not reason.strip():
        return {
            "tool": "none",
            "product_ref_id": None,
            "reason": "Agent did not provide a valid reason."
        }

    return {
        "tool": tool,
        "product_ref_id": product_ref_id,
        "reason": reason
    }
    
    
    
def execute_tool(question, decision):

    tool = decision["tool"]
    product_ref_id = decision["product_ref_id"]

    prediction_result = None
    knowledge_result = None

    # Execute prediction tool
    if tool == "prediction_tool" or tool == "both":

        prediction_result = prediction_tool(product_ref_id)
        
    

    # Execute knowledge tool
    if tool == "knowledge_tool":

        knowledge_result = knowledge_tool(question)

    # Generate recommendations based on predicted risk
    if tool == "both":

        risk_level = prediction_result["risk_level"]

        knowledge_question = (
            "What actions should be taken when a product has "
            + risk_level
            + " of stockout?"
        )

        knowledge_result = knowledge_tool(knowledge_question)

    return {
        "question": question,
        "selected_tool": tool,
        "reason": decision["reason"],
        "prediction": prediction_result,
        "knowledge": knowledge_result
    }
    
def generate_final_response(result):

    tool = result["selected_tool"]

    prediction = result["prediction"]

    knowledge = result["knowledge"]

    answer = ""

    # Generate prediction answer
    if tool == "prediction_tool" or tool == "both":

        product_id = prediction["product_ref_id"]

        risk_score = prediction["risk_score"] * 100

        risk_level = prediction["risk_level"]

        forecast_start = prediction["forecast_start"]

        forecast_end = prediction["forecast_end"]

        answer = (
            f"Product reference {product_id} is classified "
            f"as {risk_level} with a risk score "
            f"of {risk_score:.2f}%.\n\n"
            f"Forecast period: {forecast_start} "
            f"to {forecast_end}.\n\n"
            "This prediction is based on historical data."
        )

    # Generate knowledge answer
    if tool == "knowledge_tool":

        answer = knowledge["answer"]

    # Combine prediction and recommendations
    if tool == "both":

        answer = answer + "\n\nRecommended Actions:\n"

        answer = answer + knowledge["answer"]

    # Handle unsupported questions
    if tool == "none":

        answer = result["reason"]

    result["answer"] = answer

    return result

def create_error_response(question, message):

    return {
        "question": question,
        "selected_tool": "none",
        "reason": message,
        "prediction": None,
        "knowledge": None,
        "answer": message
    }

def run_agent(question):

    # Validate the user question
    if not isinstance(question, str) or not question.strip():

        return create_error_response(
            question,
            "Please enter a valid question."
        )

    try:

        decision = select_tool(question)

        result = execute_tool(question, decision)

        result = generate_final_response(result)

        return result

    except json.JSONDecodeError:

        logger.exception("Invalid JSON response from LLM")

        return create_error_response(
            question,
            "The AI assistant returned an invalid response."
        )

    except ConnectionError:

        logger.exception("Service connection failed")

        return create_error_response(
            question,
            "A required service is unavailable. Please try again."
        )
    except ValueError as error:

        if str(error) == "Product not found":

            logger.warning("Requested product was not found")

            return create_error_response(
                question,
                "Product not found. Please enter a valid product reference ID."
            )

        logger.exception("Unexpected value error")

        return create_error_response(
                question,
                "Unable to process your request."
            )

    except Exception:

            logger.exception("Agent execution failed")

            return create_error_response(
                question,
                "Unable to process your request."
            )
    
if __name__ == "__main__":

    question = "Predict stockout risk for product reference 999999"

    result = run_agent(question)

    print("Agent Result:")

    print(json.dumps(result, indent=4))

    print("\nFinal Answer:")

    print(result["answer"])