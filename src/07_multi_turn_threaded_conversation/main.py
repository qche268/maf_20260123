from __future__ import annotations

import asyncio

from src._shared.console import heading
from src._shared.env import load_environment


async def run() -> None:
    heading("07 - Multi-turn Threaded Conversation")
    cfg = load_environment()
    from agent_framework.openai import OpenAIChatClient

    client = OpenAIChatClient(api_key=cfg.api_key, model=cfg.chat_model)
    agent = client.as_agent(name="thread_agent", instructions="Remember context in this thread.")
    thread = agent.new_thread()
    while True:
        text = input("you> ").strip()
        if text.lower() in {"exit", "quit"}:
            break
        reply = await thread.run(text)
        print(f"agent> {reply}")


if __name__ == "__main__":
    asyncio.run(run())
