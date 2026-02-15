from __future__ import annotations

import asyncio
from dataclasses import dataclass, field

from src._shared.console import heading
from src._shared.env import load_environment


@dataclass
class MemoryStore:
    data: dict[str, dict[str, str]] = field(default_factory=dict)

    def put(self, conversation_id: str, key: str, value: str) -> None:
        self.data.setdefault(conversation_id, {})[key] = value

    def get(self, conversation_id: str, key: str) -> str | None:
        return self.data.get(conversation_id, {}).get(key)


async def run() -> None:
    heading("08 - Memory and State")
    cfg = load_environment()
    from agent_framework.openai import OpenAIChatClient

    memory = MemoryStore()
    cid = "demo-1"
    memory.put(cid, "favorite_color", "blue")
    client = OpenAIChatClient(api_key=cfg.api_key, model=cfg.chat_model)
    agent = client.as_agent(name="memory_agent", instructions="Use supplied memory context.")
    prompt = f"User favorite color is {memory.get(cid, 'favorite_color')}. Suggest a logo palette."
    print(await agent.run(prompt))


if __name__ == "__main__":
    asyncio.run(run())
