# Demo 2: Bedrock AgentCore Runtime

This project shows the distinction between the **Strands SDK** (agent reasoning) and **AgentCore Runtime** (managed hosting). It uses the AgentCore Python SDK for the HTTP entrypoint and **boto3** for the AWS APIs.

## Build
```bash
cd 02-agentcore
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m py_compile agent.py invoke.py
```

## Deploy (container-based AgentCore Runtime)
1. Build an **ARM64** container image (AgentCore Runtime container requirements are platform-specific; verify the current runtime requirements):
   `docker buildx build --platform linux/arm64 -t architecture-agentcore --load .`
2. Create an Amazon ECR repository, log Docker into ECR, tag and push the image using boto3/ECR or AWS CLI. Record the image URI.
3. Create an IAM execution role trusted by `bedrock-agentcore.amazonaws.com`, with `bedrock:InvokeModel` for the chosen Bedrock model and permission for `sts:GetCallerIdentity` if your IAM policies restrict it.
4. Register the image with **boto3 `bedrock-agentcore-control.create_agent_runtime`**. Supply `agentRuntimeName`, `agentRuntimeArtifact` (container configuration), `roleArn`, and `networkConfiguration` according to your installed boto3 service model. AgentCore API fields and resource requirements can change; consult the live AWS API reference before deployment.
5. Set `AGENT_RUNTIME_ARN` from the created runtime and invoke:
   `python invoke.py`

This demo intentionally **does not** automatically create IAM roles, push images, or register runtime resources, because those actions require account-specific ECR URI, permissions and a verified AgentCore API contract. It is a runnable agent/invocation starter once deployed, not a one-command infrastructure installer.

## Clean up
Delete the AgentCore Runtime, ECR image/repository, IAM execution role, and CloudWatch logs you created.
