# Project map

## Agent application

- `app/agent/main.py` - Runtime entrypoint and Strands orchestration.
- `app/agent/model/load.py` - Bedrock model configuration.
- `app/agent/memory/session.py` - AgentCore Memory integration.
- `app/agent/gateway_client.py` - IAM/SigV4 MCP client for AgentCore Gateway.
- `app/agent/pyproject.toml` - Python dependencies.

## Supporting AWS resources

- `infra/travel-buddy-support.yaml` - Cognito + mock Travel Deals REST API + Lambda.

## IAM examples

- `iam/runtime-managed-tools-policy.json` - permissions example for Browser and Code Interpreter.

## Policy

- `policies/README.md` - AgentCore Policy exercise and Cedar template.

## Helper scripts

- `scripts/create_demo_user.sh`
- `scripts/get_token.sh`
- `scripts/create_demo_user.ps1`
- `scripts/get_token.ps1`

## Labs

- `labs/00-setup.md` - support stack + AgentCore project skeleton.
- `labs/01-runtime-and-strands.md` - Strands versus Runtime.
- `labs/02-authentication.md` - Cognito JWT inbound auth.
- `labs/03-gateway-expose-api.md` - expose API Gateway as MCP tools.
- `labs/04-long-term-memory.md` - preferences across sessions.
- `labs/05-browser.md` - managed browser.
- `labs/06-code-interpreter.md` - sandboxed calculations.
- `labs/07-observability.md` - traces/logs.
- `labs/08-policy.md` - deterministic tool authorization.
- `labs/09-evaluations.md` - LLM-as-a-judge + online evaluation.
