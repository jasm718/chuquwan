from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path
from typing import Literal

from agents import OpenAIProvider, RunConfig
from dotenv import load_dotenv


ApiMode = Literal["responses", "chat_completions"]


def _load_env() -> None:
    project_root = Path(__file__).resolve().parents[3]
    load_dotenv(project_root / ".env", override=False)
    load_dotenv(project_root / "backend" / ".env", override=False)


@lru_cache(maxsize=1)
def get_openai_api_key() -> str:
    _load_env()
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("请先设置 OPENAI_API_KEY。")
    return api_key


@lru_cache(maxsize=1)
def get_openai_base_url() -> str | None:
    _load_env()
    base_url = os.getenv("OPENAI_BASE_URL", "").strip()
    return base_url or None


@lru_cache(maxsize=1)
def get_openai_model() -> str:
    _load_env()
    return os.getenv("OPENAI_MODEL", "gpt-4.1-mini").strip()


@lru_cache(maxsize=1)
def get_openai_api_mode() -> ApiMode:
    _load_env()
    raw = os.getenv("OPENAI_API_MODE", "responses").strip().lower()
    if raw not in {"responses", "chat_completions"}:
        raise RuntimeError("OPENAI_API_MODE 只支持 responses 或 chat_completions。")
    return raw  # type: ignore[return-value]


def build_agent_run_config() -> RunConfig:
    api_mode = get_openai_api_mode()
    provider = OpenAIProvider(
        api_key=get_openai_api_key(),
        base_url=get_openai_base_url(),
        use_responses=api_mode == "responses",
    )
    return RunConfig(
        model=get_openai_model(),
        model_provider=provider,
    )
