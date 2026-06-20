# Architecture

This solution is built as a modular document automation platform.

- `backend/api` contains the FastAPI application, SQLAlchemy database models, and Pydantic schemas.
- `backend/ocr` handles OCR extraction with Tesseract and Pillow.
- `backend/ai` includes OpenAI integration for document parsing, validation rules, anomaly detection, and risk analysis.
- `backend/workers` defines a Celery worker for asynchronous document processing.
- `prompts` stores reusable extraction prompts for invoices and contracts.

The service persists each processed document to PostgreSQL and exposes extraction endpoints for invoices and contracts.
