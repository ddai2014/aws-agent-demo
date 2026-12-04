"""Remove resources created by deploy.py. Review names before running."""
import json
from pathlib import Path
import boto3
p = Path(__file__).parent / "deployment.json"
cfg = json.loads(p.read_text())
sfn = boto3.client("stepfunctions", region_name=cfg["region"])
lam = boto3.client("lambda", region_name=cfg["region"])
iam = boto3.client("iam")
sfn.delete_state_machine(stateMachineArn=cfg["machine_arn"])
for arn in cfg["functions"].values():
    lam.delete_function(FunctionName=arn)
for name in (cfg["sfn_role"], cfg["lambda_role"]):
    iam.delete_role_policy(RoleName=name, PolicyName="demo-permissions")
    iam.delete_role(RoleName=name)
p.unlink()
print("Deleted state machine, functions and roles. Check CloudWatch log groups separately.")
