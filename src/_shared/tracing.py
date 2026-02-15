from __future__ import annotations

import time
from contextlib import contextmanager
from typing import Iterator


@contextmanager
def span(name: str, correlation_id: str) -> Iterator[None]:
    started = time.perf_counter()
    print(f"[{correlation_id}] start {name}")
    try:
        yield
    finally:
        elapsed = time.perf_counter() - started
        print(f"[{correlation_id}] done {name} in {elapsed:.2f}s")
