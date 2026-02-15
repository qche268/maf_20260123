from __future__ import annotations

import asyncio

from src._shared.console import heading
from src._shared.env import load_environment


async def run() -> None:
    heading("11 - Parallel Agents Fan-out / Fan-in")
    cfg = load_environment()
    from agent_framework.openai import OpenAIChatClient

    client = OpenAIChatClient(api_key=cfg.api_key, model=cfg.chat_model)
    prompts = [
        "Give one security concern for LLM apps.",
        "Give one UX concern for LLM apps.",
        "Give one reliability concern for LLM apps.",
    ]
    agents = [client.as_agent(name=f"sub{i}", instructions="One concise bullet.") for i in range(3)]
    results = await asyncio.gather(*[agent.run(p) for agent, p in zip(agents, prompts, strict=True)])
    aggregator = client.as_agent(name="aggregator", instructions="Merge bullets into a short paragraph.")
    print(await aggregator.run("\n".join(map(str, results))))


if __name__ == "__main__":
    asyncio.run(run())
