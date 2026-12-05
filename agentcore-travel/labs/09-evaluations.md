# Lab 9 - Evaluate the travel agent

## Goal

Measure whether Travel Buddy gives useful itineraries rather than judging a few hand-picked responses manually.

## 1. Add an LLM-as-a-judge evaluator

The example below uses a US inference profile. If it is not available to your account, replace the model value with a supported evaluator model.

```bash
agentcore add evaluator llm-as-a-judge \
  --name TripQuality \
  --level SESSION \
  --model us.anthropic.claude-sonnet-4-5-20250929-v1:0 \
  --rating-scale 1-5-quality \
  --instructions 'Judge from {context} whether the travel agent gave a concrete, useful plan, respected preferences stated in the session, clearly distinguished synthetic estimates from live prices, and did not claim to make real bookings.'
```

## 2. Add online evaluation

```bash
agentcore add online-eval \
  --name TravelBuddyMonitor \
  --agent agent \
  --evaluators TripQuality Builtin.Helpfulness \
  --sampling-rate 100

agentcore deploy
```

## 3. Generate a session

```bash
agentcore invoke --runtime agent \
  --bearer-token "$TOKEN" \
  --session-id travel-evaluation-session-000000000001 \
  --payload '{"prompt":"Plan three days in Kyoto for me. Keep it relaxed and include a rough daily budget."}'
```

## 4. Run an on-demand evaluation

Get the Runtime and evaluator IDs from:

```bash
agentcore status --json
```

Then:

```bash
agentcore eval ondemand evaluate \
  --agent <runtime-id> \
  --evaluators <evaluator-id> Builtin.Helpfulness \
  --session-ids travel-evaluation-session-000000000001 \
  --lookback-days 1
```

## Memory nuance

An evaluator looking only at the current session might not see preferences retrieved from long-term Memory. Write evaluation criteria with that limitation in mind, or include the required evidence/context in the evaluation workflow.
