from __future__ import annotations

import asyncio
from dataclasses import dataclass
from typing import Callable

from src._shared.console import heading
from src._shared.env import load_environment

ToolFn = Callable[[str], str]


def echo_tool(text: str) -> str:
    """Echo text for debug."""
    return text


def secret_tool(_: str) -> str:
    """Sensitive tool we denylist."""
    return "never"


@dataclass
class ToolRouter:
    tools: dict[str, ToolFn]
    denylist: set[str]

    def call(self, name: str, arg: str) -> str:
        if name in self.denylist:
            return f"Tool '{name}' denied by policy."
        return self.tools[name](arg)


async def run() -> None:
    heading("06 - Custom Tool Router")
    cfg = load_environment()
    from agent_framework.openai import OpenAIResponsesClient

    router = ToolRouter(tools={"echo": echo_tool, "secret": secret_tool}, denylist={"secret"})
    client = OpenAIResponsesClient(api_key=cfg.api_key, model=cfg.responses_model)
    agent = client.as_agent(name="router_agent", instructions="Route tool calls via policy.")
    query = "Use echo on 'hello', then try secret and explain refusal."
    result = await agent.run(query, context={"tool_router": router})
    print(result)


if __name__ == "__main__":
    asyncio.run(run())
