from __future__ import annotations

import asyncio

from src._shared.console import heading


async def run() -> None:
    heading("16 - Image Input")
    print("Not supported in current package version for this gallery environment.")


if __name__ == "__main__":
    asyncio.run(run())
