# Bit Brigade — AI-Powered Assignment Question Generation, Hallucination Detection & Reliability Scoring System

**HackWithAMYPO 2026 — Problem Statement (PS 8 + PS 2)**  
Team: Dhanshika R & Hemavarni S (Sri Ramakrishna Engineering College)

## Overview

This system takes a single **seed assignment question**, analyzes its domain, topic, learning objective, Bloom's taxonomy level, question type, key concepts, and difficulty, and generates **up to 60 diverse, reliability-scored variations within 5 minutes** using a **local / open-weight LLM** (zero paid third-party APIs).

Every generated question passes through a multi-layer **AI Reliability Validation Layer**:
1. **Hallucination Detection Engine**: Rule-based domain/scientific invariants + placeholder/contradiction detectors + LLM factual grounding check.
2. **Answer Validation Engine**: Symbolic math verification via **SymPy / AST** + answer-solution consistency + MCQ distractor alignment + LLM cross-audit.
3. **Syllabus & Learning Objective Validator**: Concept coverage, question-type preservation, and curriculum alignment.
4. **Difficulty & Equivalence Validator**: Cognitive depth, scope ratio, and difficulty equivalence checks.
5. **Duplicate & Equivalence Detector**: Local semantic embeddings (`nomic-embed-text`) + word/char TF-IDF + token Jaccard similarity keeping near-duplicate rate **< 10%**.
6. **Explainable Reliability Scorer (0–100)**: Transparent weighted breakdown with hard safety gates, auto-regeneration loop, and a human-in-the-loop **Low-Confidence Review Queue**.

## Architecture & Tech Stack

- **Frontend**: React + Vite (`frontend/`)
- **Backend**: FastAPI + SQLAlchemy 2.0 + SymPy + scikit-learn (`backend/`)
- **Local / Open-Weight LLM**: Ollama (`qwen2.5:3b`, `llama3.2:3b`, `mistral:7b`) or any OpenAI-compatible local server (`llama.cpp`, `vLLM`, `LM Studio`)
- **Semantic Embeddings**: Ollama `nomic-embed-text` + hybrid TF-IDF / structural similarity
- **Database**: PostgreSQL 16 (Docker Compose) with automatic SQLite fallback for local standalone testing
- **Deployment**: Docker & Docker Compose (`docker-compose.yml`)

## Quick Start (Docker — Full Stack with PostgreSQL + Ollama)

```bash
docker compose up --build
```
- Frontend Dashboard: `http://localhost:3000`
- FastAPI Backend & Swagger Docs: `http://localhost:8000/docs`
- `ollama-init` automatically pulls `qwen2.5:3b` and `nomic-embed-text`.

## Local Development (Without Docker)

### 1. Start Local Open-Weight LLM (Recommended)
Install [Ollama](https://ollama.com/) and run:
```bash
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
ollama serve
```

### 2. Start Backend & Frontend
From PowerShell:
```powershell
.\run_local.ps1
```
Or manually:
```powershell
# Backend
cd backend
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000

# Frontend (new terminal)
cd frontend
npm run dev
```
Open `http://localhost:5173`.

> **Testing without Ollama:** In the UI's **LLM Runtime** panel (or when Ollama is offline), you can select **Offline Validator Simulator** to run and verify the complete 15-step validation, SymPy math audit, duplicate filtering, review queue, and CSV/JSON export pipeline without an active Ollama daemon.

## Running Backend Tests

```powershell
cd backend
.\.venv\Scripts\python.exe -m pytest -v
```
