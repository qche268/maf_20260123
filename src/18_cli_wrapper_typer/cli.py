from __future__ import annotations

import asyncio
import importlib


def main() -> None:
    import typer

    app = typer.Typer(help="Run Microsoft Agent Framework OpenAI examples")

    @app.command()
    def run(example: str) -> None:
        module_name = f"src.{example}.main"
        module = importlib.import_module(module_name)
        print(f"Running {module_name}")
        asyncio.run(module.run())

    app()


if __name__ == "__main__":
    main()
