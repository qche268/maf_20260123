from __future__ import annotations

import asyncio
from pathlib import Path

from src._shared.console import heading
from src._shared.env import load_environment


async def run() -> None:
    heading("21 - Declarative YAML")
    cfg = load_environment()
    from agent_framework.declarative import load_entities_from_yaml
    from agent_framework.openai import OpenAIChatClient

    client = OpenAIChatClient(api_key=cfg.api_key, model=cfg.chat_model)
    base = Path(__file__).parent
    entities = load_entities_from_yaml([base / "agent.yaml", base / "workflow.yaml"], client=client)
    workflow = entities["yaml_workflow"]
    print(await workflow.run())


if __name__ == "__main__":
    asyncio.run(run())
