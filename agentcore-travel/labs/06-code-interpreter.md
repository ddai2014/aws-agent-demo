# Lab 6 - AgentCore Code Interpreter

## Goal

Give the agent a managed sandbox for calculations and analysis.

## 1. Enable the tool

Set on the Runtime:

```text
ENABLE_CODE_INTERPRETER=true
```

Adapt `iam/runtime-managed-tools-policy.json` if the Runtime execution role needs additional permissions.

## 2. Test budget math

Prompt:

```text
I have a $3,200 budget for two people for 6 days. Assume flights are $650 each, hotel is $180/night, food is $65 per person/day, activities are $50 per person/day, and local transport is $30/day. Use code to calculate the total, remaining budget, and average daily discretionary budget.
```

Then try a comparison:

```text
Use code to compare three hotel options at $140, $180 and $230 per night for the same 6-day trip. Show a compact table and identify which options stay under $3,200.
```

## What AgentCore adds

The LLM/Strands decides when code execution helps. Code Interpreter runs that code in a managed execution environment instead of inside your agent process.
