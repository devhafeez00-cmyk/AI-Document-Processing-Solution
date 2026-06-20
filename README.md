# AI Document Processing Solution

## Overview

A professional document automation platform for extracting and validating invoice and contract data with OCR and AI.
It combines FastAPI, PostgreSQL, Celery, Tesseract OCR, and OpenAI-based validation to support automated enterprise workflows.

## Features

- OCR extraction for scanned invoices and contracts
- AI-based parser for invoice fields and contract clauses
- Validation of extracted document data
- Anomaly detection and risk assessment reports
- PostgreSQL persistence for processed document records
- Celery worker support for asynchronous processing

## Architecture

- `backend/api` — FastAPI endpoints and database integration
- `backend/ocr` — Tesseract OCR extraction layer
- `backend/ai` — AI parsing, validation, anomaly, and risk services
- `backend/workers` — Celery configuration and asynchronous processing
- `prompts` — prompt templates for invoice and contract extraction

## Setup

1. Create a Python virtual environment:

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Configure environment variables in `.env.example` and copy it to `.env`.

4. Ensure PostgreSQL and Redis are running.

5. Start the FastAPI app:

```bash
uvicorn backend.api.main:app --reload
```

## Environment Variables

- `DATABASE_URL` — PostgreSQL connection string
- `OPENAI_API_KEY` — OpenAI API key for LLM extraction
- `OPENAI_MODEL` — Optional OpenAI model (default `gpt-3.5-turbo`)
- `CELERY_BROKER_URL` — Celery broker URL
- `CELERY_RESULT_BACKEND` — Celery result backend URL
- `TESSERACT_CMD` — Optional Tesseract binary path

## Usage

- `POST /extract/invoice` — Upload an invoice image or PDF to extract invoice data
- `POST /extract/contract` — Upload a contract document to extract metadata and clauses
- `GET /health` — Service health check

## Author

ABDUL HAFEEZ AI ENGINEER
