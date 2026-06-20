import json
from pathlib import Path
from backend.ai.llm_client import complete

PROMPT_FILE = Path(__file__).resolve().parents[2] / "prompts" / "invoice_prompt.txt"


def _load_prompt() -> str:
    if PROMPT_FILE.exists():
        return PROMPT_FILE.read_text().strip()
    return (
        "Extract invoice fields from the text below and return the result as JSON. "
        "Provide invoice_number, invoice_date, vendor_name, total_amount, currency, due_date, and line_items."
    )


def parse_invoice(text: str) -> dict:
    prompt = f"{_load_prompt()}\n\nTEXT:\n{text.strip()}\n\nReturn only valid JSON."
    response = complete(prompt)
    try:
        return json.loads(response)
    except json.JSONDecodeError:
        return {
            "invoice_text": text,
            "parsed_response": response,
        }
