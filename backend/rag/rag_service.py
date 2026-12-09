import ollama

from backend.rag.retrieval_service import search_documents

def generate_rag_response(question):

    results = search_documents(question)
   # Check whether relevant documents are available
    if len(results) == 0:

        return {
            "question": question,
            "answer": "I could not find relevant information in the StockGuard AI knowledge base.",
            "sources": []
        }

    context = ""

    sources = []

    for result in results:

        context += "Source: " + result["source"] + "\n"

        context += result["content"] + "\n\n"

        source = {
            "source": result["source"],
            "heading": result["heading"],
            "similarity_score": result["similarity_score"]
        }

        sources.append(source)

    prompt = f"""
You are StockGuard AI, an inventory management assistant.

Answer the question using only the provided policy context.

Do not invent inventory quantities or company policies.

If the context does not contain the answer,
say that the information is not available.

Do not automatically approve purchase orders or send alerts.

Policy Context:
{context}

User Question:
{question}

Provide a clear and concise answer.
"""

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "temperature": 0.1
        }
    )

    answer = response["message"]["content"]

    return {
        "question": question,
        "answer": answer,
        "sources": sources
    }
    
if __name__ == "__main__":

    question = "What is safety stock?"

    result = generate_rag_response(question)

    print("Question:", result["question"])

    print("\nRAG Answer:")

    print(result["answer"])

    print("\nSources:")

    for source in result["sources"]:

        print("\nDocument:", source["source"])

        print("Heading:", source["heading"])

        print("Similarity:", round(source["similarity_score"], 4))