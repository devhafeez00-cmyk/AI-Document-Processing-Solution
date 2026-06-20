from sqlalchemy.orm import Session
from backend.api import models


def create_document_record(
    db: Session,
    document_type: str,
    raw_text: str,
    parsed_data: dict,
    validation: dict,
    anomaly_report: dict | None = None,
    risk_report: dict | None = None,
):
    record = models.DocumentRecord(
        document_type=document_type,
        raw_text=raw_text,
        parsed_data=parsed_data,
        validation=validation,
        anomaly_report=anomaly_report,
        risk_report=risk_report,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record
