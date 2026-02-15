from __future__ import annotations

import asyncio

from src._shared.console import heading
from src._shared.env import load_environment
from src._shared.ids import new_correlation_id
from src._shared.tracing import span


async def run() -> None:
    heading("09 - Middleware / Logging")
    cfg = load_environment()
    from agent_framework.openai import OpenAIChatClient

    cid = new_correlation_id()
    client = OpenAIChatClient(api_key=cfg.api_key, model=cfg.chat_model)
    agent = client.as_agent(name="log_agent", instructions="Answer with one paragraph.")
    with span("model_call", cid):
        result = await agent.run("Explain middleware in agent systems.")
    print(result)


if __name__ == "__main__":
    asyncio.run(run())
