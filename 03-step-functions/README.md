# Demo 3: Step Functions Standard + boto3 + Lambda

No Strands or AgentCore required. Three Lambda reviewers execute in **parallel**; a fourth Lambda aggregates findings. A high-risk result is marked `PENDING_APPROVAL` but **does not implement a human approval wait/callback**. This intentionally demonstrates deterministic orchestration without external approval infrastructure.

## Run (sandbox AWS account)
```bash
cd 03-step-functions
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export AWS_REGION=us-east-1
python deploy.py
python run.py
python cleanup.py
```

Windows PowerShell: `.venv\Scripts\Activate.ps1`; `$env:AWS_REGION='us-east-1'`.

The deployment uses boto3 to create IAM roles, Lambda functions and a Standard state machine. `run.py` starts and polls an execution. Review created IAM policies before deploying. The reviewer data is synthetic and no model is invoked, so this demo focuses on **Step Functions control flow** rather than GenAI inference.

## Expected result
Security HIGH, reliability MEDIUM, cost LOW; `requires_human_review=true`, `status=PENDING_APPROVAL`.

## Cleanup
`python cleanup.py` removes the state machine, functions and IAM roles; manually inspect CloudWatch log groups for remaining logs/costs.
