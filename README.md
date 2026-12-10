# DocOps AI Agent

DocOps is a small project for working with PDFs. The idea is to ingest documents, search them, and pull structured data out of them, with retrieval, output validation, and automated evaluation built in from the start.

> **Status: early active development.** The scaffold is in place: a FastAPI app with a health check, a project layout, and CI. PDF ingestion, hybrid search, LLM extraction, and the eval suite are planned, not yet implemented. See [What works today](#what-works-today).

## Overview

DocOps ingests PDFs and indexes them in PostgreSQL with pgvector, then answers extraction and search requests through FastAPI. Retrieval combines vector similarity with full-text search. Every extracted field is validated against a Pydantic v2 schema, and responses that cannot be grounded in the source are refused instead of guessed.

## What works today

- FastAPI application (`src/docops/main.py`) with a single `GET /health` endpoint returning `status`, `app_name`, and `environment`.
- One test (`tests/test_health.py`): the health check returns 200 with `status: "ok"`.
- Project layout (`src/docops/{api, core, agents, db, rag}`) with settings in `src/docops/core/config.py`; `pyproject.toml` (Python >= 3.12, FastAPI, Pydantic v2, SQLAlchemy, Alembic, psycopg, pgvector, Redis), Ruff, and GitHub Actions CI (`.github/workflows/ci.yml`).
- `agents/`, `db/`, and `rag/` are empty placeholder directories. `Dockerfile`, `docker-compose.yml`, and `.env.example` are empty files.

## What's next

1. PDF ingestion and chunking.
2. PostgreSQL + pgvector storage and hybrid search (vector + FTS).
3. LLM extraction with structured outputs, Pydantic validation, and safe refusal.
4. Eval suite in Pytest (see below) and a working `docker compose up` from a clean checkout.

## Architecture

Target architecture (planned; only the API shell exists today):

```mermaid
flowchart LR
    A[PDF upload] --> B[Ingestion & chunking]
    B --> C[(PostgreSQL + pgvector)]
    D[Query] --> E[Hybrid search: vector + FTS]
    C --> E
    E --> F[LLM extraction - structured output]
    F --> G[Pydantic validation & guardrails]
    G --> H[API response / safe refusal]
```

## Tech decisions / trade-offs

- **PostgreSQL + pgvector instead of a dedicated vector DB:** one database for documents, metadata, and vectors, so there is less to run. The trade-off is less specialised vector performance.
- **Hybrid search instead of vector-only:** full-text search catches exact terms, codes, and names that embeddings tend to blur.
- **Pydantic contracts:** an extraction that fails validation is an error, not a partial answer.
- **Safe refusal over best guess:** when the evidence is missing, the system says so. This is measured in the eval suite once it exists.

## Evals

Targets are goals. `Current` is `-` until a real run is measured. No numbers are claimed here.

| Metric | What it checks | Target | Current |
| --- | --- | --- | --- |
| Extraction accuracy | Fields matching ground truth | >= 90% | - |
| Safe refusal rate | Ungrounded questions refused | >= 95% | - |
| Hallucination rate | Unsupported claims in answers | <= 2% | - |
| Latency (p95) | End-to-end query time | <= 3 s | - |
| Cost per query | LLM spend per request | report only | - |

Run the suite (once implemented):

```bash
pytest
```

## Run

This project does not yet run end to end with one command. `Dockerfile` and `docker-compose.yml` are empty placeholder files (0 bytes) and `.env.example` is empty, so `docker compose up --build` will not work today. The intended run path, once the scaffold is completed, is:

```bash
cp .env.example .env  # add your API key
docker compose up --build
# API: http://localhost:8000 — Docs: /docs
```

Local checks (as configured in `pyproject.toml`):

```bash
pip install -e ".[dev]"
pytest
```
