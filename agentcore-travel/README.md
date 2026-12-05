# Travel Buddy - Amazon Bedrock AgentCore Demo

A hands-on **Strands + Amazon Bedrock AgentCore** learning project built around a fun travel-planning agent.

Everything in this demo uses **`us-east-1`** unless you deliberately change it.

## What you will learn

The same travel assistant is progressively enhanced with AgentCore capabilities:

1. **Runtime** - host and isolate the Strands agent.
2. **Inbound authentication / Identity** - protect the Runtime with Amazon Cognito JWTs.
3. **Gateway** - expose an ordinary API Gateway REST API as MCP tools for the agent.
4. **Memory** - remember travel preferences across completely different sessions.
5. **Browser** - let the agent browse public travel information when requested.
6. **Code Interpreter** - calculate budgets and compare itinerary scenarios in a managed sandbox.
7. **Observability** - inspect traces, model calls, tool calls, latency, and errors.
8. **Policy** - enforce deterministic authorization on travel tool calls outside the LLM.
9. **Evaluations** - score live travel-planning sessions for quality/helpfulness.

## Demo story

You are building **Travel Buddy**, a personal travel agent. A user can say:

> I love beaches, boutique hotels, vegetarian food, and I hate red-eye flights.

Later, in a brand-new session, the user can ask:

> Plan a 5-day trip for me under $2,500.

Travel Buddy can remember those preferences, call a Travel Deals API through AgentCore Gateway, browse public websites when asked, and use Code Interpreter for budget math.

## Architecture

```text
                         +----------------------+
                         | Amazon Cognito       |
                         | user + JWT issuer    |
                         +----------+-----------+
                                    |
                              Bearer access token
                                    |
                                    v
+-------------+        +-------------------------------+
| Demo client | -----> | AgentCore Runtime             |
+-------------+        | - JWT validation              |
                       | - session isolation            |
                       | - managed hosting/scaling      |
                       +---------------+---------------+
                                       |
                                       v
                       +-------------------------------+
                       | Strands Agent                 |
                       | - model                       |
                       | - reasoning loop              |
                       | - chooses tools               |
                       +------+-----------+------------+
                              |           |
                       memory |           | MCP tools
                              v           v
                    +---------------+  +--------------------+
                    | AgentCore     |  | AgentCore Gateway  |
                    | Memory        |  | managed MCP server |
                    +---------------+  +---------+----------+
                                                   |
                                                   v
                                         +------------------+
                                         | API Gateway      |
                                         | Travel Deals API |
                                         +--------+---------+
                                                  |
                                                  v
                                               Lambda

Optional tools directly available to Strands:
  - AgentCore Browser
  - AgentCore Code Interpreter

Operations:
  - AgentCore Observability
  - AgentCore Policy
  - AgentCore Evaluations
```

## The key idea

- **Strands** decides what to do and which tools to invoke.
- **AgentCore Runtime** runs the agent securely and at scale.
- **AgentCore Identity / JWT auth** controls who may invoke it.
- **AgentCore Gateway** converts your API into discoverable MCP tools.
- **AgentCore Memory** remembers facts/preferences across sessions.
- **AgentCore Browser** gives the agent a managed web browser.
- **AgentCore Code Interpreter** gives it managed code execution.
- **AgentCore Policy** can deny a tool call even when the model wants to make it.
- **Observability/Evaluations** tell you what happened and whether it worked well.

## Prerequisites

- AWS CLI configured with an AWS account you can use for a demo.
- Python 3.10+.
- Node.js 20.12+.
- `uv` recommended.
- AWS permissions to create CloudFormation, Lambda, API Gateway, Cognito, IAM, and AgentCore resources.
- Access to an Amazon Bedrock model supported by Strands in `us-east-1`.

Install the current AgentCore CLI:

```bash
npm install -g @aws/agentcore
agentcore --version
```

Set the Region:

```bash
export AWS_REGION=us-east-1
export AWS_DEFAULT_REGION=us-east-1
```

PowerShell:

```powershell
$env:AWS_REGION="us-east-1"
$env:AWS_DEFAULT_REGION="us-east-1"
```

Verify AWS credentials:

```bash
aws sts get-caller-identity
```

## Recommended path

Start with `labs/00-setup.md`, then complete the labs in order:

- `labs/01-runtime-and-strands.md`
- `labs/02-authentication.md`
- `labs/03-gateway-expose-api.md`
- `labs/04-long-term-memory.md`
- `labs/05-browser.md`
- `labs/06-code-interpreter.md`
- `labs/07-observability.md`
- `labs/08-policy.md`
- `labs/09-evaluations.md`

## Safe demo design

The Travel Deals API returns **synthetic demo data**. It does not book flights, hotels, charge cards, or perform any real-world purchase. This lets you focus on AgentCore architecture safely.

## Cleanup

Remove AgentCore resources declared in your AgentCore project:

```bash
agentcore remove all --yes
agentcore deploy --yes
```

Delete the support stack:

```bash
aws cloudformation delete-stack \
  --stack-name travel-buddy-support \
  --region us-east-1
```
