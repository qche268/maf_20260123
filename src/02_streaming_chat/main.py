from __future__ import annotations

import asyncio

from src._shared.console import heading
from src._shared.env import load_environment


async def run() -> None:
    heading("02 - Streaming Chat")
    cfg = load_environment()
    from agent_framework.openai import OpenAIChatClient

    client = OpenAIChatClient(api_key=cfg.api_key, model=cfg.chat_model)
    agent = client.as_agent(name="stream_agent", instructions="Stream short chunks.")
    async for event in agent.run_stream("Count from 1 to 5 with commas."):
        chunk = getattr(event, "text", None) or str(event)
        print(chunk, end="", flush=True)
    print()


if __name__ == "__main__":
    asyncio.run(run())
