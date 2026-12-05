# Lab 0 - Setup

## Goal

Create the synthetic Travel Deals API, Cognito user pool, and an empty AgentCore project in `us-east-1`.

## 1. Set the Region

```bash
export AWS_REGION=us-east-1
export AWS_DEFAULT_REGION=us-east-1
```

PowerShell:

```powershell
$env:AWS_REGION="us-east-1"
$env:AWS_DEFAULT_REGION="us-east-1"
```

## 2. Deploy the support stack

From this demo folder:

```bash
aws cloudformation deploy \
  --template-file infra/travel-buddy-support.yaml \
  --stack-name travel-buddy-support \
  --capabilities CAPABILITY_IAM \
  --region us-east-1
```

Get the outputs:

```bash
aws cloudformation describe-stacks \
  --stack-name travel-buddy-support \
  --region us-east-1 \
  --query 'Stacks[0].Outputs'
```

Record:

- `UserPoolId`
- `UserPoolClientId`
- `CognitoDiscoveryUrl`
- `TravelApiId`
- `TravelApiStage` (`demo`)
- `TravelApiBaseUrl`

## 3. Test the ordinary REST API before AgentCore

```bash
curl "$TRAVEL_API_BASE_URL/destinations?style=beach&budget=medium"
```

```bash
curl -X POST "$TRAVEL_API_BASE_URL/quote" \
  -H 'Content-Type: application/json' \
  -d '{"days":5,"travelers":2,"hotelNightly":190,"foodPerPersonPerDay":70,"activitiesPerPersonPerDay":55,"localTransportPerDay":35}'
```

At this point there is **no agent and no MCP**. It is just an API.

## 4. Create the AgentCore project

```bash
agentcore create --name TravelBuddy --template empty
cd TravelBuddy
```

Copy this demo's `app/agent` directory into the generated project's `app/agent` directory.

Add Memory:

```bash
agentcore add memory \
  --name agentMemory \
  --strategies SEMANTIC,USER_PREFERENCE,SUMMARIZATION,EPISODIC
```

Do not deploy yet. Lab 2 adds JWT authentication to the Runtime before the first cloud deployment.
