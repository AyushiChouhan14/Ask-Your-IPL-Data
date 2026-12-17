"""Shared fixtures."""

from __future__ import annotations

import pytest

from ask_your_data.config import get_settings

_SETTINGS_ENV = (
    "GROQ_API_KEY",
    "GEMINI_API_KEY",
    "LLM_PROVIDER",
    "GROQ_MODEL",
    "GEMINI_MODEL",
    "OLLAMA_MODEL",
    "OLLAMA_API_BASE",
    "LLM_TIMEOUT_SECONDS",
    "LLM_MAX_RETRIES",
    "QUERY_ROW_LIMIT",
    "QUERY_TIMEOUT_SECONDS",
    "DATA_DIR",
)


@pytest.fixture(autouse=True)
def isolated_settings(monkeypatch: pytest.MonkeyPatch) -> None:
    """Drop provider env vars so tests do not read a developer machine's keys."""
    for key in _SETTINGS_ENV:
        monkeypatch.delenv(key, raising=False)
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()
