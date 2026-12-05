"""Deploy demo Lambdas and a Step Functions Standard state machine using boto3.

Creates IAM roles with narrowly scoped Lambda/Step Functions permissions.
Run only in a sandbox account. Clean up with cleanup.py.
"""
import json
import os
import time
import zipfile
from io import BytesIO
from pathlib import Path
import boto3
from botocore.exceptions import ClientError

REGION = os.getenv("AWS_REGION", "us-east-1")
PREFIX = os.getenv("DEMO_PREFIX", "architecture-review-demo")
iam = boto3.client("iam")
lam = boto3.client("lambda", region_name=REGION)
sfn = boto3.client("stepfunctions", region_name=REGION)
account = boto3.client("sts").get_caller_identity()["Account"]
base = Path(__file__).parent

def role(name, principal, policy):
    trust = {"Version": "2012-10-17", "Statement": [{"Effect": "Allow", "Principal": {"Service": principal}, "Action": "sts:AssumeRole"}]}
    r = iam.create_role(RoleName=name, AssumeRolePolicyDocument=json.dumps(trust))["Role"]
    iam.put_role_policy(RoleName=name, PolicyName="demo-permissions", PolicyDocument=json.dumps(policy))
    return r["Arn"]

def zipped(file):
    b = BytesIO()
    with zipfile.ZipFile(b, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(base / file, arcname=file)
    return b.getvalue()

def main():
    lambda_role = role(PREFIX + "-lambda-role", "lambda.amazonaws.com", {
        "Version": "2012-10-17", "Statement": [{"Effect": "Allow", "Action": ["logs:CreateLogGroup", "logs:CreateLogStream", "logs:PutLogEvents"], "Resource": "arn:aws:logs:*:*:*"}]})
    print("Waiting for IAM propagation...")
    time.sleep(12)
    arns = {}
    for category in ("security", "reliability", "cost", "aggregate"):
        name = PREFIX + "-" + category
        file = "aggregate.py" if category == "aggregate" else "reviewer.py"
        env = {"Variables": {"CATEGORY": category}}
        result = lam.create_function(FunctionName=name, Runtime="python3.12", Role=lambda_role,
            Handler=file.removesuffix(".py") + ".handler", Code={"ZipFile": zipped(file)},
            Environment=env, Timeout=30, Publish=True)
        arns[category] = result["FunctionArn"]
    policy = {"Version": "2012-10-17", "Statement": [{"Effect": "Allow", "Action": "lambda:InvokeFunction", "Resource": list(arns.values())}]}
    sfn_role = role(PREFIX + "-sfn-role", "states.amazonaws.com", policy)
    branches = []
    for cat in ("security", "reliability", "cost"):
        state_name = f"Review_{cat.capitalize()}"
        branches.append({"StartAt": state_name, "States": {state_name: {
            "Type": "Task", "Resource": "arn:aws:states:::lambda:invoke",
            "Parameters": {"FunctionName": arns[cat], "Payload.$": "$"},
            "OutputPath": "$.Payload", "Retry": [{"ErrorEquals": ["Lambda.ServiceException", "Lambda.AWSLambdaException", "Lambda.SdkClientException"], "IntervalSeconds": 2, "MaxAttempts": 2, "BackoffRate": 2}], "End": True}}})
    definition = {"StartAt": "ParallelReviews", "States": {
        "ParallelReviews": {"Type": "Parallel", "Branches": branches, "ResultPath": "$.reviews", "Next": "Aggregate"},
        "Aggregate": {"Type": "Task", "Resource": "arn:aws:states:::lambda:invoke",
            "Parameters": {"FunctionName": arns["aggregate"], "Payload.$": "$"},
            "OutputPath": "$.Payload", "End": True}}}
    machine = sfn.create_state_machine(name=PREFIX, definition=json.dumps(definition), roleArn=sfn_role, type="STANDARD")
    config = {"region": REGION, "machine_arn": machine["stateMachineArn"], "functions": arns,
              "lambda_role": PREFIX + "-lambda-role", "sfn_role": PREFIX + "-sfn-role"}
    (base / "deployment.json").write_text(json.dumps(config, indent=2))
    print(json.dumps(config, indent=2))

if __name__ == "__main__":
    main()
