from __future__ import annotations

import asyncio

from src._shared.console import heading
from src._shared.env import load_environment


async def run() -> None:
    from pydantic import BaseModel, ValidationError

    class TaskPlan(BaseModel):
        goal: str
        steps: list[str]
        risk: str

    heading("04 - Structured Output JSON")
    cfg = load_environment()
    from agent_framework.openai import OpenAIChatClient

    client = OpenAIChatClient(api_key=cfg.api_key, model=cfg.chat_model)
    agent = client.as_agent(name="json_agent", instructions="Return JSON only.")
    text = await agent.run("Create JSON with goal, steps[], risk for shipping a demo.")
    try:
        plan = TaskPlan.model_validate_json(str(text))
        print(plan.model_dump_json(indent=2))
    except ValidationError as exc:
        print(f"Validation failed:\n{exc}")


if __name__ == "__main__":
    asyncio.run(run())
