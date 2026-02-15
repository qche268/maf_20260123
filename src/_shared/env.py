from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class OpenAIConfig:
    api_key: str
    chat_model: str
    responses_model: str
    assistants_model: str


def load_environment() -> OpenAIConfig:
    from dotenv import load_dotenv

    load_dotenv()
    api_key = _require("OPENAI_API_KEY")
    return OpenAIConfig(
        api_key=api_key,
        chat_model=_model_id("OPENAI_CHAT_MODEL_ID"),
        responses_model=_model_id("OPENAI_RESPONSES_MODEL_ID"),
        assistants_model=_model_id("OPENAI_ASSISTANTS_MODEL_ID"),
    )


def _require(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


def _model_id(primary: str) -> str:
    for name in [primary, "OPENAI_MODEL", "MODEL_ID"]:
        value = os.getenv(name, "").strip()
        if value:
            return value
    raise RuntimeError(f"Missing model id for {primary}")
