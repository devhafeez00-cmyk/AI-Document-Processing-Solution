def analyze(document: dict) -> dict:
    issues = []
    if not document:
        issues.append("Parsed document is empty.")

    if document.get("termination_conditions") in (None, "", []):
        issues.append("Termination conditions are missing or unclear.")

    if document.get("governing_law") in (None, ""):
        issues.append("Governing law is not specified.")

    risk_level = "low"
    if issues:
        risk_level = "medium"
    if len(issues) >= 2:
        risk_level = "high"

    return {
        "risk_level": risk_level,
        "issues": issues,
    }
