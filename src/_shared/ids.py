from __future__ import annotations

import uuid


def new_correlation_id(prefix: str = "run") -> str:
    return f"{prefix}-{uuid.uuid4().hex[:8]}"
