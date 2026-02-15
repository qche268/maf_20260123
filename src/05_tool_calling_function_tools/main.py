from __future__ import annotations

import asyncio
from datetime import UTC, datetime

from src._shared.console import heading
from src._shared.env import load_environment


def get_current_time() -> str:
    """Return the current UTC time in ISO-8601 format."""
    return datetime.now(UTC).isoformat()


def simple_calculator(expression: str) -> str:
    """Evaluate a safe arithmetic expression with +,-,*,/ and numbers."""
    allowed = set("0123456789+-*/(). ")
    if not set(expression) <= allowed:
        return "Invalid characters in expression"
    return str(eval(expression, {"__builtins__": {}}, {}))


def summarize_text(text: str, max_words: int = 12) -> str:
    """Return first N words from text as naive summary."""
    return " ".join(text.split()[:max_words])


async def run() -> None:
    heading("05 - Tool Calling")
    cfg = load_environment()
    from agent_framework.openai import OpenAIResponsesClient

    client = OpenAIResponsesClient(api_key=cfg.api_key, model=cfg.responses_model)
    agent = client.as_agent(
        name="tools_agent",
        instructions="Use tools when useful.",
        tools=[get_current_time, simple_calculator, summarize_text],
    )
    result = await agent.run("What time is it and what is 22/7? summarize in one line.")
    print(result)


if __name__ == "__main__":
    asyncio.run(run())
