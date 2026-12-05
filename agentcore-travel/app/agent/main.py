import json
import os
from typing import Any

import jwt
from bedrock_agentcore.runtime import BedrockAgentCoreApp
from strands import Agent

from gateway_client import get_gateway_client
from memory.session import get_memory_session_manager
from model.load import load_model

app = BedrockAgentCoreApp()

SYSTEM_PROMPT = """
You are Travel Buddy, a friendly travel-planning agent.

Your job is to help users choose destinations and build practical itineraries.
Use remembered preferences naturally when they are relevant.

Tool rules:
- Use Gateway travel tools for synthetic destination ideas and demo cost estimates.
- If Browser is enabled, use it only when the user asks for current/public web information.
- If Code Interpreter is enabled, use it for calculations, comparisons, tables, and budget math.
- Never claim that a real booking, reservation, payment, ticket purchase, or cancellation happened.
- The Travel Deals API contains synthetic demo data, not live prices.
""".strip()


def _enabled(name: str) -> bool:
    return os.getenv(name, "false").lower() in {"1", "true", "yes", "on"}


def _actor_from_context(payload: dict[str, Any], context: Any) -> str:
    """Use the validated Cognito token's subject as the Memory actor when available.

    AgentCore Runtime validates the JWT before this code runs. Because Authorization
    is allowlisted, the demo decodes the already-validated token only to read claims.
    """
    auth_header = (getattr(context, "request_headers", None) or {}).get("Authorization")
    if auth_header:
        token = auth_header.removeprefix("Bearer ")
        try:
            claims = jwt.decode(token, options={"verify_signature": False})
            return str(claims.get("sub") or claims.get("username") or "authenticated-user")
        except jwt.InvalidTokenError:
            pass

    return str(payload.get("actorId") or "local-demo-user")


def _managed_tools():
    tools = []
    region = os.getenv("AWS_REGION", "us-east-1")

    if _enabled("ENABLE_BROWSER"):
        from strands_tools.browser import AgentCoreBrowser
        browser = AgentCoreBrowser(region=region)
        tools.append(browser.browser)

    if _enabled("ENABLE_CODE_INTERPRETER"):
        from strands_tools.code_interpreter import AgentCoreCodeInterpreter
        code = AgentCoreCodeInterpreter(region=region)
        tools.append(code.code_interpreter)

    return tools


@app.entrypoint
async def invoke(payload, context):
    prompt = str(payload.get("prompt", "Help me plan a fun trip."))
    session_id = getattr(context, "session_id", None) or str(
        payload.get("sessionId") or "local-travel-session-000000000000000001"
    )
    actor_id = _actor_from_context(payload, context)

    tools = _managed_tools()
    gateway = get_gateway_client()
    if gateway:
        # Strands treats MCPClient as a tool provider.
        tools.append(gateway)

    agent = Agent(
        model=load_model(),
        tools=tools,
        session_manager=get_memory_session_manager(session_id, actor_id),
        system_prompt=SYSTEM_PROMPT,
    )

    app.logger.info(
        "Travel Buddy invocation: actor=%s session=%s gateway=%s browser=%s code=%s",
        actor_id,
        session_id,
        bool(gateway),
        _enabled("ENABLE_BROWSER"),
        _enabled("ENABLE_CODE_INTERPRETER"),
    )

    async for event in agent.stream_async(prompt):
        yield event


if __name__ == "__main__":
    app.run()
