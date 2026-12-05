# Lab 4 - Long-term traveler memory

## Goal

Prove that the agent remembers preferences across separate Runtime sessions.

AgentCore Memory uses `actor_id + session_id` for short-term conversation history, and long-term strategies can extract durable preferences/facts for later sessions.

## 1. Store preferences

Use the authenticated user from Lab 2:

```bash
agentcore invoke --runtime agent \
  --bearer-token "$TOKEN" \
  --session-id travel-memory-preferences-session-0001 \
  --payload '{"prompt":"Remember this about me: I love beaches and boutique hotels, I am vegetarian, and I prefer relaxed itineraries with no more than two major activities per day."}'
```

The application derives the Memory actor from the validated JWT `sub`, so a second Cognito user will have a different memory namespace.

## 2. Inspect Memory

Get the Memory ID:

```bash
agentcore status --json
```

Then use the Memory browser:

```bash
agentcore memory
```

Or list records for the relevant actor/namespace with the CLI.

Long-term extraction is asynchronous, so records may not appear immediately.

## 3. Start a completely new session

```bash
agentcore invoke --runtime agent \
  --bearer-token "$TOKEN" \
  --session-id travel-memory-new-session-0000000002 \
  --payload '{"prompt":"Plan a 4-day vacation for me. Use what you remember about my preferences and tell me which preferences influenced your plan."}'
```

The important part is that the **session ID changed** while the authenticated user remained the same.

## Experiment

Create another Cognito user, obtain that user's token, and ask:

```text
What travel preferences do you remember about me?
```

The second user should not inherit Dana's long-term memories.
