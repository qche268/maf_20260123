from __future__ import annotations

import asyncio

from src._shared.console import heading
from src._shared.env import load_environment


async def run() -> None:
    heading("01 - Hello Chat Agent")
    cfg = load_environment()
    from agent_framework.openai import OpenAIChatClient

    client = OpenAIChatClient(api_key=cfg.api_key, model=cfg.chat_model)
    agent = client.as_agent(name="hello_agent", instructions="Be concise and friendly.")
    result = await agent.run("Say hello from Microsoft Agent Framework examples.")
    print(result)


if __name__ == "__main__":
    asyncio.run(run())
