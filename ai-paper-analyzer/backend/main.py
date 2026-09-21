"""
FastAPI application entrypoint for the AI Paper Analyzer backend.

Run locally with:
    uvicorn main:app --reload --port 8000
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine
from routers import papers, analysis, chat

# Create all tables on startup if they don't already exist.
# (For production, prefer a migration tool like Alembic instead.)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Paper Analyzer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite dev server default
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(papers.router)
app.include_router(analysis.router)
app.include_router(chat.router)


@app.get("/")
def root():
    return {"status": "ok", "service": "AI Paper Analyzer API"}

# Trigger reload
