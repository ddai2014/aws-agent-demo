param(
  [Parameter(Mandatory=$true)][string]$PoolId,
  [Parameter(Mandatory=$true)][string]$Username,
  [Parameter(Mandatory=$true)][string]$Password,
  [string]$Region = "us-east-1"
)

aws cognito-idp admin-create-user `
  --user-pool-id $PoolId `
  --username $Username `
  --message-action SUPPRESS `
  --region $Region | Out-Null

aws cognito-idp admin-set-user-password `
  --user-pool-id $PoolId `
  --username $Username `
  --password $Password `
  --permanent `
  --region $Region

Write-Host "Created Cognito demo user: $Username"
