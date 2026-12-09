from sentence_transformers import SentenceTransformer

from backend.rag.document_loader import load_documents
from backend.rag.document_loader import create_chunks

model_name = "all-MiniLM-L6-v2"

embedding_model = SentenceTransformer(model_name)

def generate_embeddings(chunks):

    texts = []

    for chunk in chunks:

        texts.append(chunk["content"])

    embeddings = embedding_model.encode(
        texts,
        normalize_embeddings=True
    )

    return embeddings

if __name__ == "__main__":

    documents = load_documents()

    chunks = create_chunks(documents)

    embeddings = generate_embeddings(chunks)

    print("Total documents:", len(documents))

    print("Total chunks:", len(chunks))

    print("Embedding shape:", embeddings.shape)

    print("Embedding data type:", embeddings.dtype)

    print("\nFirst 10 values of the first embedding:")

    print(embeddings[0][:10])