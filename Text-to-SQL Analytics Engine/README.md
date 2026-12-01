# Text-to-SQL Analytics Engine

A full-stack analytics platform that translates natural language questions into executable SQL queries. Built with a focus on speed, safety, and modern design, it allows users to gain insights from their data without writing a single line of code.

![Premium UI Dashboard](https://img.shields.io/badge/UI-Premium-blueviolet)
![Backend FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688)
![Frontend Next.js](https://img.shields.io/badge/Frontend-Next.js-000000)
![AI Gemini](https://img.shields.io/badge/AI-Gemini_2.0_Flash-4285F4)

---

## Key Features

- **Natural Language Interface**: Ask questions like "Who are my top 5 customers by spend?" or "Show monthly revenue for 2025."
- **AI-Powered SQL Generation**: Leverages **Google Gemini 2.0 Flash** with a dynamic context-aware pipeline (Schema + Data Dictionary).
- **Premium Analytics UI**: A high-fidelity, glassmorphic dashboard built with Next.js and custom CSS.
- **Security Guardrails**: 
  - **SELECT-only**: Enforced by `sqlglot` parser to prevent data modification.
  - **Automatic LIMIT**: Prevents large data dumps and protects performance.
  - **Table Allowlist**: Only permits queries against authorized tables.
- **Few-Shot Learning**: Integrated **ChromaDB** vector store to retrieve relevant Q&A examples for higher accuracy.

---

## Architecture

- **Frontend**: Next.js 14 (TypeScript) + Vanilla CSS (Premium Glassmorphism).
- **Backend**: FastAPI (Python) + Uvicorn.
- **Database**: SQLite (Local file-based).
- **Embeddings**: `sentence-transformers/all-MiniLM-L6-v2` for semantic retrieval.
- **Vector Store**: ChromaDB for managing few-shot examples.

---

## Setup & Installation

### Prerequisites
- Python 3.9+
- Node.js 18+
- Google API Key (for Gemini)

### 1. Clone & Environment
```bash
# Set up Python virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install backend dependencies
pip install -r requirements.txt

# Create your .env file
cp .env.example .env
# Edit .env and add your GOOGLE_API_KEY
```

### 2. Database Initialization
Seed the SQLite database with 5,000+ rows of synthetic e-commerce data:
```bash
python backend/app/db/seed_db.py
```

### 3. Start the Engines
**Run Backend API (Port 8000):**
```bash
uvicorn backend.app.main:app --reload --port 8000
```

**Run Frontend Dashboard (Port 3001):**
```bash
cd frontend/nextjs
npm install
npm run dev
```

---

## Project Structure

```text
├── backend/app/
│   ├── core/           # SQL generation, validation, and execution logic
│   ├── db/             # Schema, seeding scripts, and data dictionary
│   ├── models/         # Pydantic DTOs
│   ├── routers/        # FastAPI endpoints
│   ├── services/       # External services (Gemini, ChromaDB, Embeddings)
│   └── tests/          # Accuracy evaluation harness
├── frontend/nextjs/
│   ├── app/            # Next.js App Router (Pages & Layout)
│   ├── components/     # React components (Chat UI, Data Table)
│   └── lib/            # API client
├── README.md
├── requirements.txt
└── .env
```

---

## Testing & Evaluation

The project includes a built-in evaluation harness to measure the accuracy of SQL generation against ground-truth queries.

```bash
python -m backend.app.tests.eval_harness
```

---

## Notes on Safety

This engine uses a strict validation layer:
1. **Parsing**: Every generated query is parsed using `sqlglot`.
2. **Analysis**: It ensures the query is a `SELECT` statement and checks all referenced tables against an allowlist.
3. **Modification**: If a `LIMIT` clause is missing or exceeds the configured maximum, it is automatically injected/clamped.
