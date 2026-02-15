from __future__ import annotations

import asyncio

from src._shared.console import heading
from src._shared.env import load_environment


class TransientError(RuntimeError):
    pass


async def call_with_retry(agent, prompt: str, retries: int = 3) -> str:
    for attempt in range(1, retries + 1):
        try:
            if attempt == 1:
                raise TransientError("simulated transient failure")
            return await asyncio.wait_for(agent.run(prompt), timeout=30)
        except TransientError as exc:
            if attempt == retries:
                raise
            print(f"retrying after transient error: {exc}")


async def run() -> None:
    heading("10 - Errors / Retries / Timeouts")
    cfg = load_environment()
    from agent_framework.openai import OpenAIChatClient

    client = OpenAIChatClient(api_key=cfg.api_key, model=cfg.chat_model)
    agent = client.as_agent(name="retry_agent", instructions="Be robust.")
    print(await call_with_retry(agent, "Give one resilience tip."))


if __name__ == "__main__":
    asyncio.run(run())
