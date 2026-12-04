"""Start workflow and poll for results using boto3."""
import json
import time
from pathlib import Path
import boto3
cfg = json.loads((Path(__file__).parent / "deployment.json").read_text())
client = boto3.client("stepfunctions", region_name=cfg["region"])
started = client.start_execution(stateMachineArn=cfg["machine_arn"], input=json.dumps({"architecture_id": "DEMO-001"}))
arn = started["executionArn"]
print("Execution:", arn)
while True:
    execution = client.describe_execution(executionArn=arn)
    if execution["status"] != "RUNNING":
        print("Status:", execution["status"])
        print(execution.get("output", execution.get("error", "No output")))
        break
    time.sleep(2)
