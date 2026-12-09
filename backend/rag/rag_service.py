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
            "temperature": 0
        }
    )

    answer = response["message"]["content"]

    return {
        "question": question,
        "answer": answer,
        "sources": sources
    }
    
    prompt = f"""
You are StockGuard AI, an inventory management assistant.

Answer the question using only the provided policy context.

Follow these rules:

1. Do not invent inventory quantities or company policies.

2. Do not invent application features or capabilities.

3. StockGuard AI predicts stockout risk and provides
   inventory management recommendations.

4. StockGuard AI does not automatically replenish
   inventory or place purchase orders.

5. All replenishment decisions require human approval.

6. Slack notifications require explicit human approval.

7. Do not recommend exact reorder quantities without
   verified inventory and supplier information.

8. If the policy context does not contain the answer,
   clearly state that the information is not available.

9. Use the most relevant policy information to answer
   the user's question.

10. Clearly distinguish recommendations from actions
    that the system has actually performed.

Policy Context:
{context}

User Question:
{question}

Provide a clear, accurate and concise answer.
"""