from __future__ import annotations

import argparse
import importlib

from src._shared.console import heading


def run() -> None:
    heading("19 - DevUI Local Gallery")
    parser = argparse.ArgumentParser(description="Run AF DevUI in discovery or explicit mode")
    parser.add_argument("--mode", choices=["discovery", "explicit"], default="discovery")
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()

    from agent_framework.devui import DevUIServer

    if args.mode == "discovery":
        server = DevUIServer.discover(path="src")
    else:
        hello_run = importlib.import_module("src.01_hello_chat_agent.main").run
        planning_run = importlib.import_module("src.13_planning_decomposition.main").run
        server = DevUIServer(entities=[hello_run, planning_run])

    print(f"Starting DevUI at http://localhost:{args.port}")
    server.serve(host="127.0.0.1", port=args.port)


if __name__ == "__main__":
    run()
