"""Settings load from the environment and refuse a missing cloud key."""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from ask_your_data.config import Settings, get_settings


def test_defaults_select_groq() -> None:
    settings = Settings(_env_file=None)
    assert settings.llm_provider == "groq"
    assert settings.model_name() == "openai/gpt-oss-120b"
    assert settings.query_row_limit == 1000
    assert settings.data_dir.name == "processed"


def test_model_name_follows_provider() -> None:
    gemini = Settings(_env_file=None, llm_provider="gemini")
    ollama = Settings(_env_file=None, llm_provider="ollama", ollama_model="llama3.1")
    assert gemini.model_name() == "gemini-3.8-flash"
    assert ollama.model_name() == "llama3.1"


def test_unknown_provider_is_rejected() -> None:
    with pytest.raises(ValidationError):
        Settings(_env_file=None, llm_provider="openai")


def test_cloud_provider_requires_a_key() -> None:
    settings = Settings(_env_file=None, llm_provider="groq", groq_api_key="")
    with pytest.raises(ValueError, match="GROQ_API_KEY"):
        settings.require_api_key()


def test_require_api_key_returns_the_configured_key() -> None:
    settings = Settings(_env_file=None, llm_provider="gemini", gemini_api_key="test-key")
    assert settings.require_api_key() == "test-key"


def test_ollama_does_not_need_a_key() -> None:
    settings = Settings(_env_file=None, llm_provider="ollama")
    assert settings.require_api_key() == ""


def test_get_settings_reads_the_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_PROVIDER", "ollama")
    monkeypatch.setenv("OLLAMA_MODEL", "qwen2.5-coder:7b")
    get_settings.cache_clear()
    settings = get_settings()
    assert settings.llm_provider == "ollama"
    assert settings.model_name() == "qwen2.5-coder:7b"
