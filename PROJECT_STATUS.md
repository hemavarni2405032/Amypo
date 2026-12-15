# Project Status — Bit Brigade AQG & Reliability Scoring System

Snapshot saved: 2026-12-15 09:59 IST
HackWithAMYPO 2026 — PS 8 + PS 2

## Done
- **Backend (FastAPI + SQLAlchemy)**: Question parser, schema-constrained single-variation generator, hallucination detector, SymPy answer validator (including parallel-resistor `//` notation handling), syllabus/difficulty validators, duplicate detector, 0–100 reliability scorer, review queue, CSV/JSON export.
- **CPU & Waiting-Time Optimizations**:
  - Serialized CPU concurrency (`LLM_CONCURRENCY=1`), `LLM_NUM_CTX=2048`, `LLM_KEEP_ALIVE="30m"`, and model `warm_up()` on startup.
  - One-by-one streaming pipeline so each variation is saved and shown in the UI immediately instead of waiting for a full batch.
  - Added `audit_mode` (`smart` | `all` | `off`) and reuse of analyzed seed profiles to avoid redundant LLM calls.
  - Tuned prompts for `qwen2.5:3b` to rewrite scenarios cleanly without copying the seed wording.
- **Frontend (React + Vite)**: Dashboard with live polling, **Validation Speed Mode** selector, `2 Variations` quick chip, explainable reliability breakdown, Low-Confidence Review Queue, and CSV/JSON export. Production build passes (`dist/`).
- **Testing & Live Verification**:
  - Backend tests: `11/11` passed (`pytest -v`).
  - Live Ollama (`qwen2.5:3b` + `nomic-embed-text`): Verified `2`-variation end-to-end run (`STATUS=completed`, `0` duplicates filtered, first question visible in `39.3s`, ~22s per LLM call on CPU).
- **Docker**: `docker-compose.yml` for PostgreSQL + Ollama + backend + frontend (untested locally since Docker is not installed on this PC).

## How to Run Again
From `C:\Users\hemav\Downloads\Assesment_question`:

```powershell
.\run_local.ps1
```
Then open `http://localhost:5173`. (Ensure Ollama is running with `qwen2.5:3b` and `nomic-embed-text` pulled.)

*(Optional faster CPU model: `ollama pull qwen2.5:1.5b` and set the model name in **LLM Runtime**.)*
