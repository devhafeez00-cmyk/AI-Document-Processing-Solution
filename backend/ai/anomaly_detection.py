def detect(document: dict) -> dict:
    findings = []
    if not document:
        findings.append("Document extraction returned empty data.")

    total = document.get("total_amount")
    if total is not None:
        try:
            amount = float(str(total).replace(",", ""))
            if amount <= 0:
                findings.append("Invoice total amount is zero or negative.")
            if amount > 1_000_000:
                findings.append("Invoice total amount is unusually large.")
        except ValueError:
            findings.append("Invoice total amount could not be parsed as a number.")

    if document.get("invoice_date") is None and document.get("effective_date") is None:
        findings.append("No invoice date or effective date found.")

    return {
        "anomaly_detected": bool(findings),
        "issues": findings,
    }
