#!/usr/bin/env bash
set -euo pipefail
: "${CLIENT_ID:?Set CLIENT_ID}"
: "${USERNAME:?Set USERNAME}"
: "${PASSWORD:?Set PASSWORD}"
REGION=${AWS_REGION:-us-east-1}

aws cognito-idp initiate-auth \
  --client-id "$CLIENT_ID" \
  --auth-flow USER_PASSWORD_AUTH \
  --auth-parameters "USERNAME=$USERNAME,PASSWORD=$PASSWORD" \
  --region "$REGION" \
  --query 'AuthenticationResult.AccessToken' \
  --output text
