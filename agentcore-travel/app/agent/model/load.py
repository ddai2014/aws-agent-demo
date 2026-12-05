import os
from strands.models.bedrock import BedrockModel


def load_model() -> BedrockModel:
    """Load a Bedrock model for Strands.

    MODEL_ID is intentionally configurable because model availability changes.
    Example in us-east-1: a supported US inference profile for Claude.
    """
    model_id = os.getenv("MODEL_ID")
    if not model_id:
        raise RuntimeError(
            "MODEL_ID is required. Set it to a Bedrock model or inference profile "
            "available to your account in us-east-1."
        )

    return BedrockModel(
        model_id=model_id,
        region_name=os.getenv("AWS_REGION", "us-east-1"),
    )
