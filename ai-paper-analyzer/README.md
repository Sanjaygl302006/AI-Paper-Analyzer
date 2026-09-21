# AI Paper Analyzer

A full-stack app for uploading research papers (PDF), generating AI summaries/analysis, and asking questions about them via chat.

**Stack:** React (Vite) + Python (FastAPI) + MySQL

## Project structure
```
ai-paper-analyzer/
├── schema.sql              # MySQL schema (or let FastAPI auto-create tables)
├── backend/
│   ├── main.py              # FastAPI entrypoint
│   ├── database.py          # SQLAlchemy + MySQL connection
│   ├── models.py            # ORM models (Paper, Analysis, ChatHistory)
│   ├── routers/
│   │   ├── papers.py        # upload / list / get / delete papers
│   │   ├── analysis.py      # run + fetch AI analysis
│   │   └── chat.py          # ask questions about a paper
│   ├── services/
│   │   ├── pdf_parser.py    # PDF text/metadata extraction
│   │   └── ai_engine.py     # LLM calls (summarization + Q&A)
│   ├── requirements.txt
│   └── .env.example
└── frontend/
    ├── src/
    │   ├── api/client.js     # axios API calls
    │   ├── components/       # UploadPaper, PaperCard, AnalysisView, ChatBox
    │   ├── pages/             # Dashboard, PaperDetail
    │   ├── App.jsx
    │   └── main.jsx
    ├── package.json
    └── vite.config.js
```

## Setup

### 1. MySQL
Create the database (or skip this — FastAPI auto-creates tables on startup):
```bash
mysql -u root -p < schema.sql
```

### 2. Backend
```bash
cd   ai-paper-analyzer\backend
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env      # fill in your DB credentials + ANTHROPIC_API_KEY
uvicorn main:app --reload --port 8000
```
API docs available at http://localhost:8000/docs

### 3. Frontend
```bash
cd frontend
npm install
npm run dev
```
App available at http://localhost:5173

## Notes / next steps
- `services/ai_engine.py` uses the Anthropic API — swap in OpenAI or another provider if preferred.
- `services/pdf_parser.py` uses simple heuristics for title/authors/abstract detection; consider a dedicated metadata-extraction library (e.g. GROBID) for more accuracy on diverse paper formats.
- No authentication is included — add a user/auth layer before deploying publicly.
- For production, replace `Base.metadata.create_all()` with Alembic migrations.
