import os
from celery import Celery
from backend.api.database import Base, SessionLocal, engine
from backend.api.crud import create_document_record
from backend.ai.anomaly_detection import detect as detect_anomaly
from backend.ai.contract_parser import parse_contract
from backend.ai.invoice_parser import parse_invoice
from backend.ai.risk_analysis import analyze as analyze_risk
from backend.ai.validator import validate
from backend.ocr.extractor import extract_text

Base.metadata.create_all(bind=engine)

CELERY_BROKER_URL = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0")
CELERY_RESULT_BACKEND = os.getenv("CELERY_RESULT_BACKEND", CELERY_BROKER_URL)

celery = Celery(
    "document_processor",
    broker=CELERY_BROKER_URL,
    backend=CELERY_RESULT_BACKEND,
)


@celery.task(name="process_document")
def process_document(document_type: str, file_bytes: bytes) -> dict:
    if document_type not in {"invoice", "contract"}:
        raise ValueError("Unsupported document type")

    from io import BytesIO
    from fastapi import UploadFile

    upload_file = UploadFile(filename=f"upload_{document_type}.bin", file=BytesIO(file_bytes))
    raw_text = extract_text(upload_file)
    parsed_data = parse_invoice(raw_text) if document_type == "invoice" else parse_contract(raw_text)
    validation = validate(parsed_data)
    anomaly_report = detect_anomaly(parsed_data)
    risk_report = analyze_risk(parsed_data)

    with SessionLocal() as db:
        create_document_record(
            db,
            document_type=document_type,
            raw_text=raw_text,
            parsed_data=parsed_data,
            validation=validation,
            anomaly_report=anomaly_report,
            risk_report=risk_report,
        )

    return {
        "document_type": document_type,
        "parsed_data": parsed_data,
        "validation": validation,
        "anomaly_report": anomaly_report,
        "risk_report": risk_report,
    }
