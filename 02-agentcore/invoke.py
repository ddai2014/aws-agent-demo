"""Invoke a previously deployed AgentCore Runtime with boto3."""
import json
import os
import uuid
import boto3

region = os.environ.get("AWS_REGION", "us-east-1")
arn = os.environ["AGENT_RUNTIME_ARN"]
client = boto3.client("bedrock-agentcore", region_name=region)
response = client.invoke_agent_runtime(
    agentRuntimeArn=arn,
    runtimeSessionId=str(uuid.uuid4()) + "-" + uuid.uuid4().hex,
    payload=json.dumps({"prompt": "Review architecture DEMO-001"}).encode(),
)
body = response["response"]
print(body.read().decode() if hasattr(body, "read") else body)
