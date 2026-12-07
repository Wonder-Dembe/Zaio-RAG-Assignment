
from pathlib import Path

from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import chromadb


# File locations
PDF_PATH = Path("handbook/handbook.pdf")
CHROMA_PATH = "chroma_db"

# Text chunk settings
CHUNK_SIZE = 800
CHUNK_OVERLAP = 150

# Embedding model
EMBEDDING_MODEL = "all-MiniLM-L6-v2"


def extract_text(pdf_path):
    """Extract text from every page of the PDF."""

    reader = PdfReader(str(pdf_path))
    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            documents.append({
                "text": text,
                "page": page_number
            })

    return documents


def split_into_chunks(documents):
    """Split extracted page text into overlapping chunks."""

    chunks = []

    for document in documents:
        text = document["text"]
        page = document["page"]

        start = 0

        while start < len(text):
            end = start + CHUNK_SIZE
            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "text": chunk_text,
                    "page": page
                })

            start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks


def create_vector_database(chunks):
    """Generate embeddings and store them in ChromaDB."""

    print("Loading embedding model...")

    model = SentenceTransformer(EMBEDDING_MODEL)

    client = chromadb.PersistentClient(path=CHROMA_PATH)

    collection = client.get_or_create_collection(
        name="zaio_handbook"
    )

    ids = [f"chunk_{i}" for i in range(len(chunks))]
    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(texts).tolist()

    metadatas = [
        {"page": chunk["page"]}
        for chunk in chunks
    ]

    # Avoid duplicate records when rerunning the script
    if ids:
        existing = collection.get(ids=ids)["ids"]
        if existing:
            collection.delete(ids=existing)

    collection.add(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return collection.count()


def main():
    if not PDF_PATH.exists():
        print("Error: Handbook PDF not found.")
        return

    print("Extracting handbook text...")

    documents = extract_text(PDF_PATH)

    print(f"Pages containing text: {len(documents)}")

    print("Splitting text into chunks...")

    chunks = split_into_chunks(documents)

    print(f"Total chunks created: {len(chunks)}")

    print("Creating vector database...")

    total = create_vector_database(chunks)

    print(f"Successfully stored {total} chunks in ChromaDB!")


if __name__ == "__main__":
    main()
