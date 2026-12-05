# Lab 8 - Deterministic authorization with AgentCore Policy

## Goal

Demonstrate a critical distinction:

> The model may decide it wants to call a tool, but AgentCore Policy can still deny that action.

## 1. Add a Policy Engine

```bash
agentcore add policy-engine \
  --name travelGuard \
  --attach-to-gateways travelTools
```

## 2. Inspect the exact generated tool names

```bash
agentcore invoke --gateway travelTools \
  --path /mcp \
  --payload '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

Copy the exact quote-tool name and the Gateway ARN from `agentcore status --json`.

## 3. Generate a starter policy

AgentCore can draft Cedar based on natural language:

```bash
agentcore gateway policy generate \
  --gateway-id <gateway-arn> \
  --prompt "Permit the destination lookup tool. Permit the trip estimate tool only for demo planning requests; deny everything else by default."
```

Review the generated Cedar. Do not blindly deploy generated authorization rules.

## 4. Add reviewed policy statements

Save each reviewed Cedar statement to a file and add it:

```bash
agentcore add policy \
  --engine travelGuard \
  --name TravelToolRule \
  --statement file://policies/<your-reviewed-policy>.cedar

agentcore deploy
```

## What to notice

Policy runs at the Gateway boundary, outside the LLM reasoning loop. This is where deterministic governance belongs.
