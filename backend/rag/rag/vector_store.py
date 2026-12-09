import faiss
import json

from pathlib import Path

from backend.rag.document_loader import load_documents
from backend.rag.document_loader import create_chunks
from backend.rag.embedding_service import generate_embeddings

BASE_DIR = Path(__file__).resolve().parents[2]

VECTOR_DIR = BASE_DIR / "data" / "vector_store"

VECTOR_DIR.mkdir(parents=True, exist_ok=True)

INDEX_PATH = VECTOR_DIR / "inventory.index"

CHUNKS_PATH = VECTOR_DIR / "chunks.json"

def create_vector_index(embeddings):

    dimensions = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimensions)

    index.add(embeddings)

    return index

def save_vector_store(index, chunks):

    faiss.write_index(index, str(INDEX_PATH))

    with open(CHUNKS_PATH, "w", encoding="utf-8") as file:

        json.dump(chunks, file, indent=4)

    print("FAISS index saved successfully")

    print("Chunk metadata saved successfully")
    
if __name__ == "__main__":

    documents = load_documents()

    chunks = create_chunks(documents)

    embeddings = generate_embeddings(chunks)

    index = create_vector_index(embeddings)

    print("Total vectors:", index.ntotal)

    print("Vector dimensions:", index.d)

    save_vector_store(index, chunks)

    print("\nIndex location:", INDEX_PATH)

    print("Metadata location:", CHUNKS_PATH)