def validate(data: dict) -> dict:
    issues = []
    if not data:
        issues.append("No data extracted from document.")

    required_fields = [
        "invoice_number",
        "invoice_date",
        "vendor_name",
        "total_amount",
        "effective_date",
        "termination_conditions",
    ]

    for field in required_fields:
        if field in data and data[field] in (None, "", []):
            issues.append(f"Field '{field}' is present but empty.")

    if not data.get("invoice_number") and not data.get("effective_date"):
        issues.append("Neither invoice number nor contract effective date was found.")

    return {
        "valid": len(issues) == 0,
        "issues": issues,
    }
