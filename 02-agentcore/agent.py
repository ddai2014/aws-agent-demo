"""AgentCore Runtime entrypoint; hosts a Strands agent behind invoke_agent_runtime."""
import json
import os
import boto3
from bedrock_agentcore.runtime import BedrockAgentCoreApp
from strands import Agent, tool
from strands.models import BedrockModel

app = BedrockAgentCoreApp()
REGION = os.getenv("AWS_REGION", "us-east-1")
MODEL_ID = os.getenv("BEDROCK_MODEL_ID", "us.amazon.nova-pro-v1:0")

@tool
def inspect_architecture(architecture_id: str) -> str:
    """Return read-only synthetic architecture configuration for a given ID."""
    return json.dumps({"id": architecture_id, "ssh_open_to_world": True,
                       "database_multi_az": False, "backup_days": 1})

@app.entrypoint
def invoke(payload, context):
    # boto3 credentials are provided by the AgentCore runtime execution role.
    sts = boto3.client("sts", region_name=REGION)
    account = sts.get_caller_identity()["Account"]
    agent = Agent(model=BedrockModel(model_id=MODEL_ID, region_name=REGION),
                  system_prompt="Review AWS architecture using tools. Clearly label mock evidence.",
                  tools=[inspect_architecture])
    prompt = payload.get("prompt", "Review DEMO-001")
    return {"response": str(agent(prompt)), "aws_account": account}

if __name__ == "__main__":
    app.run()
