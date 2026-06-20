from typing import Any, Dict, Optional
from pydantic import BaseModel


class ExtractResponse(BaseModel):
    document_type: str
    parsed_data: Dict[str, Any]
    validation: Dict[str, Any]
    anomaly_report: Optional[Dict[str, Any]] = None
    risk_report: Optional[Dict[str, Any]] = None


class DocumentRecordResponse(ExtractResponse):
    id: int
    created_at: str

    class Config:
        orm_mode = True
