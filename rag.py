
import os

import chromadb
from dotenv import load_dotenv
from google import genai
from sentence_transformers import SentenceTransformer

# Load API key from .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing from your .env file.")

# Connect to Gemini
gemini_client = genai.Client(api_key=API_KEY)

# Connect to existing ChromaDB
CHROMA_PATH = "chroma_db"
COLLECTION_NAME = "zaio_handbook"

client = chromadb.PersistentClient(path=CHROMA_PATH)

collection = client.get_collection(name=COLLECTION_NAME)

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

def retrieve_relevant_chunks(question, n_results=3):
    """Find relevant handbook sections."""

    question_embedding = model.encode([question]).tolist()

    results = collection.query(
        query_embeddings=question_embedding,
        n_results=n_results
    )

    retrieved_chunks = []

    for i in range(len(results["documents"][0])):
        retrieved_chunks.append({
            "text": results["documents"][0][i],
            "page": results["metadatas"][0][i]["page"]
        })

    return retrieved_chunks

def generate_answer(question, retrieved_chunks):
    """Generate an answer using Gemini and handbook context."""

    if not retrieved_chunks:
        return {
            "answer": "I could not find relevant information in the handbook.",
            "sources": []
        }

    context = ""

    for chunk in retrieved_chunks:
        context += (
            f"\nPage {chunk['page']}:\n"
            f"{chunk['text']}\n"
        )

    prompt = f"""
You are a helpful assistant answering questions about the
Zaio Full-Stack AI Engineer Bootcamp Handbook.

Answer the question using ONLY the handbook information below.

If the answer is not available in the provided information,
say that you could not find the answer in the handbook.

Do not invent information.

Include the relevant page numbers in your answer.

HANDBOOK INFORMATION:
{context}

QUESTION:
{question}

ANSWER:
"""

    response = gemini_client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    sources = sorted({
        chunk["page"] for chunk in retrieved_chunks
    })

    return {
        "answer": response.text,
        "sources": sources
    }

def ask_handbook(question):
    """Retrieve information and generate an AI answer."""

    chunks = retrieve_relevant_chunks(question)

    return generate_answer(question, chunks)

if __name__ == "__main__":

    question = input("Ask a question about the Zaio handbook: ")

    result = ask_handbook(question)

    print("\nAI ANSWER:")
    print(result["answer"])

    print("\nSOURCE PAGES:")
    print(result["sources"])