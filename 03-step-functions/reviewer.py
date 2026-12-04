"""Lambda handler for deterministic specialist reviews; synthetic input only."""
import os

def handler(event, context):
    category = os.environ["CATEGORY"]
    arch = event.get("architecture_id", "DEMO-001")
    findings = {
        "security": [{"severity": "HIGH", "finding": "SSH open to the Internet", "evidence": "0.0.0.0/0"}],
        "reliability": [{"severity": "MEDIUM", "finding": "Database is Single-AZ", "evidence": "multi_az=false"}],
        "cost": [{"severity": "LOW", "finding": "EC2 underutilized", "evidence": "avg CPU 8%"}],
    }
    return {"architecture_id": arch, "category": category, "findings": findings[category]}
