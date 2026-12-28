
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.qa import answer_question

app = FastAPI(title="FinBase AI Customer Support")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/health")
def health():
    return {"status": "Backend is running"}


@app.post("/ask")
def ask(request: QuestionRequest):
    try:
        return answer_question(request.question)

    except Exception as error:
        print("API ERROR:", repr(error))

        raise HTTPException(
            status_code=500,
            detail="Unable to generate an answer. Check backend logs."
        )
