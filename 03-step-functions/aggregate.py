"""Lambda aggregator: no LLM required; deterministic report and risk decision."""
import json

def handler(event, context):
    results = event["reviews"]
    findings = [finding for review in results for finding in review["findings"]]
    high_risk = any(f["severity"] == "HIGH" for f in findings)
    return {"architecture_id": event["architecture_id"], "findings": findings,
            "requires_human_review": high_risk, "status": "PENDING_APPROVAL" if high_risk else "APPROVED"}
