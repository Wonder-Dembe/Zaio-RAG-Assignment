
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from rag import ask_handbook

app = FastAPI(
    title="Zaio Handbook RAG API",
    description="Ask questions about the Zaio Full-Stack AI Engineer Bootcamp Handbook.",
    version="1.0.0"
)

class QuestionRequest(BaseModel):
    question: str

class AnswerResponse(BaseModel):
    answer: str
    sources: list[int]

@app.get("/")
def home():
    return {
        "message": "Zaio Handbook RAG API is running!",
        "endpoint": "POST /ask"
    }

@app.post("/ask", response_model=AnswerResponse)
def ask_question(request: QuestionRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:
        result = ask_handbook(question)

        return AnswerResponse(
            answer=result["answer"],
            sources=result["sources"]
        )

    except Exception as error:
        print(f"Error generating answer: {error}")

        raise HTTPException(
            status_code=502,
            detail="Unable to generate an answer. Please try again."
        )