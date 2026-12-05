param(
  [Parameter(Mandatory=$true)][string]$ClientId,
  [Parameter(Mandatory=$true)][string]$Username,
  [Parameter(Mandatory=$true)][string]$Password,
  [string]$Region = "us-east-1"
)

aws cognito-idp initiate-auth `
  --client-id $ClientId `
  --auth-flow USER_PASSWORD_AUTH `
  --auth-parameters "USERNAME=$Username,PASSWORD=$Password" `
  --region $Region `
  --query 'AuthenticationResult.AccessToken' `
  --output text
