from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"


def load_documents():

    documents = []

    for file_path in sorted(KNOWLEDGE_BASE_DIR.glob("*.md")):

        content = file_path.read_text(encoding="utf-8")

        document = {
            "source": file_path.name,
            "content": content
        }

        documents.append(document)

    return documents

def create_chunks(documents):

    chunks = []

    for document in documents:

        sections = document["content"].split("\n## ")

        title = sections[0].splitlines()[0]
        title = title.replace("# ", "").strip()

        for section in sections[1:]:

            lines = section.strip().split("\n")

            heading = lines[0]

            content = "\n".join(lines[1:]).strip()

            if content:

                chunk = {
                    "chunk_id": len(chunks) + 1,
                    "source": document["source"],
                    "heading": heading,
                    "content": title + "\n" + heading + "\n" + content
                }

                chunks.append(chunk)

    return chunks


if __name__ == "__main__":

    documents = load_documents()

    chunks = create_chunks(documents)

    print("Total documents:", len(documents))

    print("Total chunks:", len(chunks))

    for chunk in chunks:

        print("\nChunk ID:", chunk["chunk_id"])
        print("Source:", chunk["source"])
        print("Heading:", chunk["heading"])

    print("\nSample chunk:")
    print(chunks[0])