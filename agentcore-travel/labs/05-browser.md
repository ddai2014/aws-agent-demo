# Lab 5 - AgentCore Browser

## Goal

Give the Strands agent a managed browser for public web research.

## 1. Enable the tool

The application adds Browser when this Runtime environment variable is `true`:

```text
ENABLE_BROWSER=true
```

Add the variable to your Runtime configuration using the AgentCore project/console workflow you prefer, then deploy.

You may also need Browser permissions on the Runtime execution role. `iam/runtime-managed-tools-policy.json` contains a demo policy to adapt to your role and security requirements.

## 2. Test

Ask the agent explicitly to browse:

```text
Browse the official tourism website for Iceland and give me three ideas for a winter trip. Tell me which pages you used.
```

## What AgentCore adds

Strands still decides that browsing is useful. AgentCore Browser supplies the managed browser session in which that web interaction occurs.

This is different from Gateway: Browser is a managed interactive browser tool, while Gateway exposes APIs/services as agent tools.
