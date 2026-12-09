import faiss
import json

from backend.rag.embedding_service import embedding_model

from backend.rag.vector_store import INDEX_PATH
from backend.rag.vector_store import CHUNKS_PATH

index = faiss.read_index(str(INDEX_PATH))

with open(CHUNKS_PATH, "r", encoding="utf-8") as file:

    chunks = json.load(file)

if index.ntotal != len(chunks):

    raise ValueError("Vector index and metadata do not match")

def search_documents(question, top_k=5):

    question_embedding = embedding_model.encode(
        [question],
        normalize_embeddings=True
    )

    # Retrieve all available chunks
    scores, indices = index.search(
        question_embedding,
        index.ntotal
    )

    results = []

    question_text = question.lower()

    for i in range(len(indices[0])):

        chunk_index = int(indices[0][i])

        if chunk_index == -1:
            continue

        chunk = chunks[chunk_index]

        similarity_score = float(scores[0][i])

        ranking_score = similarity_score

        # Keyword-assisted retrieval for escalation
        if "escalat" in question_text:

            if chunk["source"] == "escalation_policy.md":

                ranking_score += 0.25

                if chunk["heading"] == "Escalation Criteria":

                    ranking_score += 0.15

        result = {
            "chunk_id": chunk["chunk_id"],
            "source": chunk["source"],
            "heading": chunk["heading"],
            "content": chunk["content"],
            "similarity_score": similarity_score,
            "ranking_score": ranking_score
        }

        results.append(result)

    # Filter relevant results
    filtered_results = []

    for result in results:

        if result["ranking_score"] >= 0.40:

            filtered_results.append(result)

    # Rank results using the combined score
    filtered_results.sort(
        key=lambda item: item["ranking_score"],
        reverse=True
    )

    return filtered_results[:top_k]


if __name__ == "__main__":

    questions = [
        "What should I do when a product has a high stockout risk?",
        "What is the stockout risk threshold?",
        "Can StockGuard automatically place purchase orders?",
        "What is safety stock?",
        "When should I notify the inventory manager?",
        "How do I deploy Kubernetes?",
        "Who is the prime minister of Canada?",
        "How do I cook pasta?",
        "What is the current price of Bitcoin?",
        "How many employees work at our company?"
    ]

    for question in questions:

        results = search_documents(question)

        print("\nQuestion:", question)

        for result in results:

            print("Heading:", result["heading"])

            print(
                "Similarity:",
                round(result["similarity_score"], 4)
            )

        print("-" * 50)