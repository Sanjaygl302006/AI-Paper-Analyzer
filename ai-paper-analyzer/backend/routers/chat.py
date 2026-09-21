"""
Routes for asking questions about a specific paper (Q&A over its content).
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from database import get_db
from models import Paper, ChatHistory
from services.ai_engine import answer_question

router = APIRouter(prefix="/chat", tags=["chat"])


class QuestionRequest(BaseModel):
    question: str


@router.post("/{paper_id}")
def ask_question(paper_id: int, request: QuestionRequest, db: Session = Depends(get_db)):
    paper = db.query(Paper).filter(Paper.id == paper_id).first()
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")

    answer = answer_question(paper.full_text, request.question)

    chat = ChatHistory(paper_id=paper.id, question=request.question, answer=answer)
    db.add(chat)
    db.commit()
    db.refresh(chat)

    return {"id": chat.id, "question": chat.question, "answer": chat.answer}


@router.get("/{paper_id}/history")
def get_chat_history(paper_id: int, db: Session = Depends(get_db)):
    history = (
        db.query(ChatHistory)
        .filter(ChatHistory.paper_id == paper_id)
        .order_by(ChatHistory.created_at.asc())
        .all()
    )
    return [{"question": h.question, "answer": h.answer, "created_at": h.created_at} for h in history]
