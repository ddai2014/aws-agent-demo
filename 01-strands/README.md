# Demo 1: Strands agent loop

## Run
```bash
cd 01-strands
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
export AWS_REGION=us-east-1
export BEDROCK_MODEL_ID=us.amazon.nova-pro-v1:0
python app.py
```

**How it works:** Strands sends instructions and tool schemas to Bedrock. The model chooses which tool to call. Strands executes it and sends the result back to the model until it returns a final answer. Tools deliberately use synthetic data; the `boto3` Bedrock client illustrates AWS SDK setup, while the Strands Bedrock provider manages actual model invocations.

**IAM:** `bedrock:InvokeModel` for the selected model/inference profile (and any required underlying resources). No AWS infrastructure modifications.
