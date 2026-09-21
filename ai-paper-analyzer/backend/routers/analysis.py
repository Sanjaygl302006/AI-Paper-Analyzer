"""
Routes for triggering and retrieving AI analysis of a paper.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Paper, Analysis
from services.ai_engine import analyze_paper

router = APIRouter(prefix="/analysis", tags=["analysis"])


@router.post("/{paper_id}")
def run_analysis(paper_id: int, db: Session = Depends(get_db)):
    paper = db.query(Paper).filter(Paper.id == paper_id).first()
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")

    result = analyze_paper(paper.full_text)

    analysis = Analysis(
        paper_id=paper.id,
        summary=result["summary"],
        key_points=result["key_points"],
        methodology=result["methodology"],
        keywords=result["keywords"],
    )
    db.add(analysis)
    db.commit()
    db.refresh(analysis)

    return {
        "id": analysis.id,
        "paper_id": paper.id,
        "summary": analysis.summary,
        "key_points": analysis.key_points,
        "methodology": analysis.methodology,
        "keywords": analysis.keywords,
    }


@router.get("/{paper_id}")
def get_analysis(paper_id: int, db: Session = Depends(get_db)):
    analysis = (
        db.query(Analysis)
        .filter(Analysis.paper_id == paper_id)
        .order_by(Analysis.id.desc())
        .first()
    )
    if not analysis:
        raise HTTPException(status_code=404, detail="No analysis found for this paper yet")

    return {
        "id": analysis.id,
        "paper_id": analysis.paper_id,
        "summary": analysis.summary,
        "key_points": analysis.key_points,
        "methodology": analysis.methodology,
        "keywords": analysis.keywords,
    }
