from __future__ import annotations

import argparse
import asyncio

from src._shared.console import heading
from src._shared.env import load_environment


async def run_builder(builder: str) -> None:
    cfg = load_environment()
    from agent_framework.openai import OpenAIChatClient

    client = OpenAIChatClient(api_key=cfg.api_key, model=cfg.chat_model)
    from agent_framework.orchestrations import (
        ConcurrentBuilder,
        GroupChatBuilder,
        HandoffBuilder,
        MagenticBuilder,
        SequentialBuilder,
    )

    if builder == "sequential":
        flow = SequentialBuilder().add_agent(client.as_agent(name="s1")).add_agent(client.as_agent(name="s2")).build()
    elif builder == "concurrent":
        flow = ConcurrentBuilder().add_agent(client.as_agent(name="c1")).add_agent(client.as_agent(name="c2")).build()
    elif builder == "handoff":
        flow = HandoffBuilder().coordinator(client.as_agent(name="coord")).specialist(client.as_agent(name="spec")).build()
    elif builder == "groupchat":
        flow = GroupChatBuilder().add_agent(client.as_agent(name="g1")).add_agent(client.as_agent(name="g2")).build()
    else:
        flow = MagenticBuilder().add_agent(client.as_agent(name="m1")).build()

    print(await flow.run("Create a short release readiness summary."))


def main() -> None:
    heading("20 - Orchestrations Builders")
    parser = argparse.ArgumentParser()
    parser.add_argument("--builder", default="sequential", choices=["sequential", "concurrent", "handoff", "groupchat", "magentic"])
    args = parser.parse_args()
    asyncio.run(run_builder(args.builder))


if __name__ == "__main__":
    main()
