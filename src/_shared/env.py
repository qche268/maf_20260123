from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class OpenAIConfig:
    api_key: str
    chat_model: str
    responses_model: str
    assistants_model: str
    base_url: str | None
    chat_base_url: str | None
    responses_base_url: str | None
    assistants_base_url: str | None

    def chat_client_kwargs(self) -> dict[str, str]:
        kwargs: dict[str, str] = {"api_key": self.api_key, "model": self.chat_model}
        base_url = self.chat_base_url or self.base_url
        if base_url:
            kwargs["base_url"] = base_url
        return kwargs

    def responses_client_kwargs(self) -> dict[str, str]:
        kwargs: dict[str, str] = {"api_key": self.api_key, "model": self.responses_model}
        base_url = self.responses_base_url or self.base_url
        if base_url:
            kwargs["base_url"] = base_url
        return kwargs

    def assistants_client_kwargs(self) -> dict[str, str]:
        kwargs: dict[str, str] = {"api_key": self.api_key, "model": self.assistants_model}
        base_url = self.assistants_base_url or self.base_url
        if base_url:
            kwargs["base_url"] = base_url
        return kwargs


def load_environment() -> OpenAIConfig:
    from dotenv import load_dotenv

    load_dotenv()
    api_key = _require("OPENAI_API_KEY")
    return OpenAIConfig(
        api_key=api_key,
        chat_model=_model_id("OPENAI_CHAT_MODEL_ID"),
        responses_model=_model_id("OPENAI_RESPONSES_MODEL_ID"),
        assistants_model=_model_id("OPENAI_ASSISTANTS_MODEL_ID"),
        base_url=_optional("OPENAI_BASE_URL"),
        chat_base_url=_optional("OPENAI_CHAT_BASE_URL"),
        responses_base_url=_optional("OPENAI_RESPONSES_BASE_URL"),
        assistants_base_url=_optional("OPENAI_ASSISTANTS_BASE_URL"),
    )


def _optional(name: str) -> str | None:
    value = os.getenv(name, "").strip()
    return value or None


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
