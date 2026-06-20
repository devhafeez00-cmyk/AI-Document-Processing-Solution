import json
from pathlib import Path
from backend.ai.llm_client import complete

PROMPT_FILE = Path(__file__).resolve().parents[2] / "prompts" / "contract_prompt.txt"


def _load_prompt() -> str:
    if PROMPT_FILE.exists():
        return PROMPT_FILE.read_text().strip()
    return (
        "Extract contract metadata and important clauses from the text below and return the result as JSON. "
        "Include contracting parties, effective_date, termination_conditions, governing_law, and a summary."
    )


def parse_contract(text: str) -> dict:
    prompt = f"{_load_prompt()}\n\nTEXT:\n{text.strip()}\n\nReturn only valid JSON."
    response = complete(prompt)
    try:
        return json.loads(response)
    except json.JSONDecodeError:
        return {
            "contract_text": text,
            "parsed_response": response,
        }
