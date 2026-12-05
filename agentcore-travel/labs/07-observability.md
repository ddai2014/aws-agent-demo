# Lab 7 - Observability

## Goal

See the actual agent trajectory instead of treating the agent as a black box.

Generate a request that uses Memory + Gateway:

```bash
agentcore invoke --runtime agent \
  --bearer-token "$TOKEN" \
  --session-id travel-observability-session-00000001 \
  --payload '{"prompt":"Using my preferences, find a destination and estimate a 5-day ground budget for two people."}'
```

## List recent traces

```bash
agentcore traces runtime list --since 2h
```

Inspect one:

```bash
agentcore traces runtime get <trace-id>
```

## Inspect logs

```bash
agentcore logs runtime --since 1h --level error
```

Or tail:

```bash
agentcore logs runtime --tail
```

For local development:

```bash
agentcore dev --mode browser
```

Use the Agent Inspector to examine local trajectories.

## Look for

- user/session identity
- model invocation
- remembered context
- tool selection
- MCP/Gateway call
- API result
- final model response
- latency and errors
