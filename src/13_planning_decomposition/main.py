from __future__ import annotations

import asyncio

from src._shared.console import heading
from src._shared.env import load_environment


async def run() -> None:
    heading("13 - Planning Decomposition")
    cfg = load_environment()
    from agent_framework.openai import OpenAIChatClient

    client = OpenAIChatClient(api_key=cfg.api_key, model=cfg.chat_model)
    planner = client.as_agent(name="planner", instructions="Return 3 numbered steps.")
    executor = client.as_agent(name="executor", instructions="Execute one step succinctly.")
    finalizer = client.as_agent(name="finalizer", instructions="Summarize outcomes.")

    steps = await planner.run("Plan a small launch checklist for a CLI tool.")
    outputs = []
    for step in str(steps).splitlines()[:3]:
        outputs.append(await executor.run(step))
    print(await finalizer.run("\n".join(map(str, outputs))))


if __name__ == "__main__":
    asyncio.run(run())
