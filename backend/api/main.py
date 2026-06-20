import os
import io
from fastapi import Depends, FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from backend.api.database import Base, SessionLocal, engine
from backend.api.crud import create_document_record
from backend.api.schemas import ExtractResponse
from backend.ai.anomaly_detection import detect as detect_anomaly
from backend.ai.contract_parser import parse_contract
from backend.ai.invoice_parser import parse_invoice
from backend.ai.risk_analysis import analyze as analyze_risk
from backend.ai.validator import validate
from backend.ocr.extractor import extract_text

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Document Processing",
    description="OCR-driven invoice and contract extraction with AI validation and PostgreSQL persistence.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("ALLOWED_ORIGINS", "*")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/extract/invoice", response_model=ExtractResponse)
async def extract_invoice(file: UploadFile = File(...), db: Session = Depends(get_db)):
    try:
        raw_text = extract_text(file)
        parsed_data = parse_invoice(raw_text)
        validation = validate(parsed_data)
        anomaly_report = detect_anomaly(parsed_data)
        risk_report = analyze_risk(parsed_data)
        create_document_record(
            db,
            document_type="invoice",
            raw_text=raw_text,
            parsed_data=parsed_data,
            validation=validation,
            anomaly_report=anomaly_report,
            risk_report=risk_report,
        )
        return ExtractResponse(
            document_type="invoice",
            parsed_data=parsed_data,
            validation=validation,
            anomaly_report=anomaly_report,
            risk_report=risk_report,
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.post("/extract/contract", response_model=ExtractResponse)
async def extract_contract(file: UploadFile = File(...), db: Session = Depends(get_db)):
    try:
        raw_text = extract_text(file)
        parsed_data = parse_contract(raw_text)
        validation = validate(parsed_data)
        anomaly_report = detect_anomaly(parsed_data)
        risk_report = analyze_risk(parsed_data)
        create_document_record(
            db,
            document_type="contract",
            raw_text=raw_text,
            parsed_data=parsed_data,
            validation=validation,
            anomaly_report=anomaly_report,
            risk_report=risk_report,
        )
        return ExtractResponse(
            document_type="contract",
            parsed_data=parsed_data,
            validation=validation,
            anomaly_report=anomaly_report,
            risk_report=risk_report,
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
