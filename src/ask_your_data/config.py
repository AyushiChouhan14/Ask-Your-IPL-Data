"""Runtime settings for Ask Your Data.

Secrets and the provider choice come from the environment or a local ``.env``
file. This module never hardcodes an API key.
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

LLMProvider = Literal["groq", "gemini", "ollama"]

# src/ask_your_data/config.py → parents[2] is the repository root.
_REPO_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    """Process configuration loaded by :func:`get_settings`."""

    model_config = SettingsConfigDict(
        env_file=_REPO_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    groq_api_key: str = ""
    gemini_api_key: str = ""
    llm_provider: LLMProvider = "groq"

    # llama-3.3-70b-versatile left Groq's free and developer tiers on 2026-08-16.
    groq_model: str = "openai/gpt-oss-120b"
    gemini_model: str = "gemini-3.8-flash"
    ollama_model: str = "qwen2.5-coder"
    ollama_api_base: str = "http://localhost:11434"

    llm_timeout_seconds: float = Field(default=60.0, gt=0)
    llm_max_retries: int = Field(default=2, ge=0)
    query_row_limit: int = Field(default=1000, gt=0)
    query_timeout_seconds: float = Field(default=30.0, gt=0)
    data_dir: Path = _REPO_ROOT / "data" / "processed"

    def model_name(self) -> str:
        """Return the model id configured for the active provider."""
        names = {
            "groq": self.groq_model,
            "gemini": self.gemini_model,
            "ollama": self.ollama_model,
        }
        return names[self.llm_provider]

    def require_api_key(self) -> str:
        """Return the API key for the active cloud provider.

        Ollama runs locally and returns an empty string. A cloud provider
        with a blank key raises ``ValueError``.
        """
        if self.llm_provider == "ollama":
            return ""
        key_by_provider = {
            "groq": (self.groq_api_key, "GROQ_API_KEY"),
            "gemini": (self.gemini_api_key, "GEMINI_API_KEY"),
        }
        key, env_name = key_by_provider[self.llm_provider]
        if not key.strip():
            raise ValueError(f"Set {env_name} when LLM_PROVIDER is {self.llm_provider}.")
        return key


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Load settings from the environment. Cached for the process lifetime."""
    return Settings()
