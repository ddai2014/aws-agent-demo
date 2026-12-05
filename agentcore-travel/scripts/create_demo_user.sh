#!/usr/bin/env bash
set -euo pipefail
: "${POOL_ID:?Set POOL_ID}"
: "${USERNAME:?Set USERNAME}"
: "${PASSWORD:?Set PASSWORD}"
REGION=${AWS_REGION:-us-east-1}

aws cognito-idp admin-create-user \
  --user-pool-id "$POOL_ID" \
  --username "$USERNAME" \
  --message-action SUPPRESS \
  --region "$REGION" >/dev/null

aws cognito-idp admin-set-user-password \
  --user-pool-id "$POOL_ID" \
  --username "$USERNAME" \
  --password "$PASSWORD" \
  --permanent \
  --region "$REGION"

echo "Created Cognito demo user: $USERNAME"
