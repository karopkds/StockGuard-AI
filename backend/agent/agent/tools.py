from backend.services.prediction_service import predict_stockout
from backend.services.prediction_service import save_prediction
from backend.rag.rag_service import generate_rag_response


def prediction_tool(product_ref_id):

    # Generate stockout prediction
    result = predict_stockout(product_ref_id)

    # Save prediction in database
    prediction_id = save_prediction(result)

    # Add prediction ID to result
    result["prediction_id"] = prediction_id

    return result

def knowledge_tool(question):

    # Get answer from RAG service
    result = generate_rag_response(question)

    return result

if __name__ == "__main__":

    question = "What is safety stock?"

    result = knowledge_tool(question)

    print("Knowledge Tool Result:")

    for key, value in result.items():
        print(key, ":", value)