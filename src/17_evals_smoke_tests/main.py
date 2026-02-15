from __future__ import annotations

import asyncio
import importlib

from src._shared.console import heading

TARGETS = [
    "src.01_hello_chat_agent.main",
    "src.03_system_and_developer_messages.main",
    "src.04_structured_output_json.main",
]


async def run() -> None:
    heading("17 - Evals Smoke Tests")
    for target in TARGETS:
        module = importlib.import_module(target)
        print(f"running: {target}")
        await module.run()


if __name__ == "__main__":
    asyncio.run(run())
