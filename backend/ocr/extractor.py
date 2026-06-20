import io
from pathlib import Path
from fastapi import UploadFile
from PIL import Image
import pytesseract


def extract_text(file: UploadFile) -> str:
    """Extract plain text from an uploaded document image using Tesseract OCR."""
    content = file.file.read()
    if not content:
        return ""

    try:
        image = Image.open(io.BytesIO(content))
        image = image.convert("RGB")
        return pytesseract.image_to_string(image)
    except Exception:
        try:
            return content.decode("utf-8", errors="ignore")
        except Exception:
            return ""
