from __future__ import annotations

import asyncio

from src._shared.console import heading
from src._shared.env import load_environment


async def run() -> None:
    heading("12 - Multi-agent Handoff Roles")
    cfg = load_environment()
    from agent_framework.openai import OpenAIChatClient

    client = OpenAIChatClient(api_key=cfg.api_key, model=cfg.chat_model)
    writer = client.as_agent(name="writer", instructions="Draft 3 lines.")
    critic = client.as_agent(name="critic", instructions="Give 2 critiques.")
    checker = client.as_agent(name="fact_checker", instructions="Flag unverifiable claims.")

    draft = await writer.run("Draft copy for a task planner app.")
    critique = await critic.run(str(draft))
    facts = await checker.run(str(draft))
    coordinator = client.as_agent(name="coordinator", instructions="Produce final improved copy.")
    print(await coordinator.run(f"DRAFT:\n{draft}\nCRITIQUE:\n{critique}\nFACTS:\n{facts}"))


if __name__ == "__main__":
    asyncio.run(run())
