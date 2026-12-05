# Lab 1 - Strands versus AgentCore Runtime

## Goal

Understand the boundary:

- **Strands** owns the model/tool reasoning loop.
- **AgentCore Runtime** hosts the code, isolates sessions, and gives it a managed endpoint.

## What to inspect

Open `app/agent/main.py`.

The Strands object is:

```python
agent = Agent(
    model=load_model(),
    tools=tools,
    session_manager=...,
    system_prompt=SYSTEM_PROMPT,
)
```

The Runtime integration is:

```python
app = BedrockAgentCoreApp()

@app.entrypoint
async def invoke(payload, context):
    ...
```

That distinction is the main lesson of this lab.

## Local model configuration

Set a Bedrock model/inference profile available to your account:

```bash
export MODEL_ID=<your-supported-bedrock-model-or-inference-profile>
```

PowerShell:

```powershell
$env:MODEL_ID="<your-supported-bedrock-model-or-inference-profile>"
```

For the initial local test, Memory/Gateway/Browser/Code Interpreter can all be absent. The agent should still answer general travel questions.
