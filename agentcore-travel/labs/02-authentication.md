# Lab 2 - Cognito JWT authentication + AgentCore Runtime

## Goal

Require an authenticated Cognito user before AgentCore Runtime will execute the Strands agent.

This demonstrates **inbound authentication**. The LLM never gets a chance to decide whether authentication is required; Runtime validates the JWT first.

## 1. Create a demo Cognito user

Set values from the CloudFormation outputs:

```bash
export POOL_ID=<UserPoolId>
export CLIENT_ID=<UserPoolClientId>
export USERNAME=dana
export PASSWORD='TravelDemo#2026'
```

Run:

```bash
../agentcore-travel-buddy-demo/scripts/create_demo_user.sh
export TOKEN=$(../agentcore-travel-buddy-demo/scripts/get_token.sh)
```

PowerShell users can use `create_demo_user.ps1` and `get_token.ps1`.

## 2. Add the JWT-protected Runtime

From your generated `TravelBuddy` AgentCore project:

```bash
agentcore add runtime \
  --name agent \
  --language python \
  --protocol HTTP \
  --authorizer-type CUSTOM_JWT \
  --authorizer-configuration \
  "{\"customJwtAuthorizer\":{\"discoveryUrl\":\"https://cognito-idp.us-east-1.amazonaws.com/$POOL_ID/.well-known/openid-configuration\",\"allowedClients\":[\"$CLIENT_ID\"]}}" \
  --request-header-allowlist Authorization
```

Copy the supplied `app/agent` files into the generated `app/agent` if `agentcore add runtime` created or replaced that directory.

## 3. Deploy

```bash
agentcore build
agentcore deploy
agentcore status --json
```

## 4. Invoke with the bearer token

```bash
agentcore invoke --runtime agent \
  --bearer-token "$TOKEN" \
  --session-id travel-auth-session-000000000000001 \
  --payload '{"prompt":"Suggest a fun long-weekend destination."}'
```

Try the same invocation without `--bearer-token`. It should be rejected before the Strands agent runs.

## What the code does with identity

`main.py` reads the already-validated JWT from the allowlisted `Authorization` header and extracts its `sub` claim. That stable subject becomes the `actor_id` for AgentCore Memory.

The demo does **not** re-validate the token signature in Python because Runtime already performed inbound JWT validation.
