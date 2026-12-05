import os

import httpx
from botocore.auth import SigV4Auth
from botocore.awsrequest import AWSRequest
from botocore.session import Session
from mcp.client.streamable_http import streamablehttp_client
from strands.tools.mcp import MCPClient

GATEWAY_URL = os.getenv("AGENTCORE_GATEWAY_TRAVELTOOLS_URL")
REGION = os.getenv("AWS_REGION", "us-east-1")


class GatewayAuth(httpx.Auth):
    """Sign MCP requests to AgentCore Gateway with the Runtime role."""

    requires_request_body = True

    def __init__(self, region: str):
        self._credentials = Session().get_credentials()
        self._region = region

    def auth_flow(self, request: httpx.Request):
        signed = AWSRequest(
            method=request.method,
            url=str(request.url),
            data=request.content,
            headers={
                "host": request.url.host,
                "content-type": request.headers.get("content-type", ""),
            },
        )
        SigV4Auth(
            self._credentials.get_frozen_credentials(),
            "bedrock-agentcore",
            self._region,
        ).add_auth(signed)
        request.headers.update(dict(signed.headers))
        yield request


def get_gateway_client() -> MCPClient | None:
    if not GATEWAY_URL:
        return None

    return MCPClient(
        lambda: streamablehttp_client(
            GATEWAY_URL,
            auth=GatewayAuth(REGION),
        )
    )
