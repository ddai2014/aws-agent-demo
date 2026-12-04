"""Model-driven Strands agent: the model chooses tools, which return synthetic findings."""
import json
import os
import boto3
from strands import Agent, tool
from strands.models import BedrockModel

REGION = os.getenv("AWS_REGION", "us-east-1")
MODEL_ID = os.getenv("BEDROCK_MODEL_ID", "us.amazon.nova-pro-v1:0")

# Explicit boto3 client to demonstrate the Bedrock connection and credentials.
bedrock_runtime = boto3.client("bedrock-runtime", region_name=REGION)

@tool
def inspect_network(architecture_id: str) -> str:
    """Inspect the sample network posture for an architecture ID. Read-only mock data."""
    return json.dumps({"architecture_id": architecture_id, "ssh_cidr": "0.0.0.0/0", "public_alb": True})

@tool
def inspect_database(architecture_id: str) -> str:
    """Inspect the sample database resilience posture. Read-only mock data."""
    return json.dumps({"architecture_id": architecture_id, "multi_az": False, "backup_days": 1, "encrypted": True})

@tool
def inspect_cost(architecture_id: str) -> str:
    """Inspect synthetic monthly cost and utilization metrics for an architecture."""
    return json.dumps({"architecture_id": architecture_id, "monthly_usd": 850, "ec2_cpu_avg_pct": 8})

def main():
    model = BedrockModel(model_id=MODEL_ID, region_name=REGION, boto_client_config=None)
    agent = Agent(
        model=model,
        system_prompt=("You are a read-only AWS architecture reviewer. Use tools to collect "
                       "evidence. Clearly label synthetic evidence. Report findings by "
                       "severity, evidence, and recommendation. Do not invent tool results."),
        tools=[inspect_network, inspect_database, inspect_cost],
    )
    print(agent("Review architecture DEMO-001 for security, reliability and cost. Call relevant tools."))

if __name__ == "__main__":
    main()
