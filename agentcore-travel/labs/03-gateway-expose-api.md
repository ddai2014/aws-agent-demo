# Lab 3 - Expose a REST API as agent tools with AgentCore Gateway

## Goal

Turn the ordinary API Gateway REST API from Lab 0 into MCP tools **without rewriting the REST API as an MCP server**.

Before:

```text
Travel Buddy -> ??? -> REST API
```

After:

```text
Strands -> AgentCore Gateway (MCP) -> API Gateway REST API -> Lambda
```

## 1. Add an AgentCore Gateway

From the generated `TravelBuddy` project:

```bash
agentcore add gateway \
  --name travelTools \
  --authorizer-type AWS_IAM
```

The Runtime will use its AWS role to sign MCP calls to this Gateway.

## 2. Add the API Gateway stage as a target

Get the REST API ID:

```bash
export TRAVEL_API_ID=<TravelApiId-from-CloudFormation>
```

Add the target:

```bash
agentcore add gateway-target \
  --gateway travelTools \
  --target-configuration "{\
\"name\":\"travelApi\",\
\"targetType\":\"apiGateway\",\
\"apiGateway\":{\
  \"restApiId\":\"$TRAVEL_API_ID\",\
  \"stage\":\"demo\",\
  \"apiGatewayToolConfiguration\":{\
    \"toolFilters\":[\
      {\"filterPath\":\"/destinations\",\"methods\":[\"GET\"]},\
      {\"filterPath\":\"/quote\",\"methods\":[\"POST\"]}\
    ],\
    \"toolOverrides\":[\
      {\"name\":\"find_destinations\",\"path\":\"/destinations\",\"method\":\"GET\",\"description\":\"Find synthetic demo destinations by travel style and budget.\"},\
      {\"name\":\"estimate_trip_cost\",\"path\":\"/quote\",\"method\":\"POST\",\"description\":\"Estimate synthetic ground costs for a trip.\"}\
    ]\
  }\
}}"
```

Deploy:

```bash
agentcore deploy
```

When a Gateway is in the same AgentCore project, deployment exposes its URL to the Runtime as an environment variable. This demo's `gateway_client.py` expects:

```text
AGENTCORE_GATEWAY_TRAVELTOOLS_URL
```

## 3. Prove the API became MCP tools

```bash
agentcore invoke --gateway travelTools \
  --path /mcp \
  --payload '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

Look for tools corresponding to `find_destinations` and `estimate_trip_cost`.

## 4. Let Strands choose the tool

Refresh your Cognito token if needed, then invoke the Runtime:

```bash
agentcore invoke --runtime agent \
  --bearer-token "$TOKEN" \
  --session-id travel-gateway-session-00000000000001 \
  --payload '{"prompt":"I want a medium-budget beach trip. Use the travel tools to suggest a destination."}'
```

Then:

```bash
agentcore invoke --runtime agent \
  --bearer-token "$TOKEN" \
  --session-id travel-gateway-session-00000000000001 \
  --payload '{"prompt":"Estimate the ground cost for 5 days for two people, hotel $190/night, food $70 per person/day, activities $55 per person/day and local transport $35/day."}'
```

## What to notice

- Strands decides **whether** to use a tool and which tool.
- Gateway presents the REST operations as MCP tools and handles the translation.
- The REST API itself remains an ordinary API Gateway API.
