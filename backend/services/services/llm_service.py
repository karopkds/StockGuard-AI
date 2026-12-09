import ollama

MODEL_NAME = "qwen2.5:3b"


def generate_response(question):

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    answer = response.message.content

    return answer


if __name__ == "__main__":

    question = "What is a stockout in inventory management?"

    answer = generate_response(question)

    print("Question:", question)
    print("\nLLM Response:")
    print(answer)