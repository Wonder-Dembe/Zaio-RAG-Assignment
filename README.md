
# Zaio Handbook RAG Assistant

## Project Overview
This project is a Retrieval-Augmented Generation (RAG) assistant built using the Zaio Full-Stack AI Engineer Bootcamp Handbook.

It allows users to ask questions about the handbook and receive AI-generated answers based on relevant handbook content, with source page references.

## Technologies Used
- Python 3.12
- FastAPI
- ChromaDB
- Sentence Transformers
- Google Gemini API
- PyPDF
- Pytest

## Project Features
- Extracts text from the handbook PDF.
- Splits handbook text into smaller chunks.
- Generates embeddings using Sentence Transformers.
- Stores and retrieves information using ChromaDB.
- Uses Google Gemini to generate answers based only on retrieved handbook content.
- Returns answers and source page numbers through a REST API.
- Handles invalid and empty questions.
- Includes automated API tests.

## Project Structure

```text
RAG Assignment/
│
├── handbook/
│   └── handbook.pdf
│
├── tests/
│   └── test_api.py
│
├── chroma_db/
├── .venv/
├── .env
├── process_handbook.py
├── rag.py
├── main.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root and add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

Do not upload your actual API key to GitHub.

## Running the Project

First, process the handbook:

```bash
python process_handbook.py
```

Then start the API:

```bash
uvicorn main:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

## API Endpoint

### POST /ask

Example request:

```json
{
  "question": "How are students assessed in the bootcamp?"
}
```

Example response:

```json
{
  "answer": "The handbook explains the student assessment components...",
  "sources": [14]
}
```

The actual answer and source pages depend on the question and retrieved handbook content.

## Error Handling
- Empty questions return HTTP 400.
- Missing question fields return HTTP 422.
- Unexpected answer-generation errors return HTTP 502.

## Automated Testing

Run the tests:

```bash
python -m pytest tests/ -v
```

All three API tests passed during development.

## Author
Zaio Full-Stack AI Engineer Bootcamp RAG Assignment
