# Three AWS agent demos (Python + boto3)

Independent projects sharing a **sample AWS architecture review** use case.

1. `01-strands/`: local Strands agent with model-driven tool calls.
2. `02-agentcore/`: Strands agent hosted on Bedrock AgentCore Runtime using a container image.
3. `03-step-functions/`: deterministic Step Functions Parallel workflow with three Lambda reviewers and a report aggregator.

## Prerequisites
- Python 3.11+; AWS credentials configured (`aws sts get-caller-identity`).
- An AWS Region with Amazon Bedrock model access, and permission to invoke the model.
- For project 2, Docker, ECR permissions, IAM role creation and AgentCore Runtime availability.
- For project 3, IAM, Lambda, Step Functions and CloudFormation permissions.

Set `AWS_REGION` and `BEDROCK_MODEL_ID` as needed. The default model ID is an example; select a model supported by your account/Region. Some models require an inference-profile ID rather than a base model ID.

**Costs:** Bedrock inference, AgentCore Runtime, Lambda, CloudWatch and Step Functions can incur charges. Clean up after use.

**Security:** Sample findings are based on synthetic architecture data, not live account scanning. Never attach administrator permissions to agents. The AgentCore demo is a learning example, not a hardened production deployment.

Each project is independently deployable; no shared modules are required.
