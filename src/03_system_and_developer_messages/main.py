from __future__ import annotations

import asyncio

from src._shared.console import heading
from src._shared.env import load_environment


async def run() -> None:
    heading("03 - System and Developer Messages")
    cfg = load_environment()
    from agent_framework.openai import OpenAIChatClient

    client = OpenAIChatClient(api_key=cfg.api_key, model=cfg.chat_model)
    agent = client.as_agent(
        name="role_demo",
        instructions="System: You produce JSON bullet points only.",
        developer_message="Developer: keep outputs under 60 tokens.",
    )
    result = await agent.run("Explain why typed tools are useful.")
    print(result)


if __name__ == "__main__":
    asyncio.run(run())
