from __future__ import annotations

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="EDITH_", env_file=".env", extra="ignore")

    assistant_name: str = "EDITH"
    user_title: str = "Sir"
    ollama_base_url: str = "http://127.0.0.1:11434"
    primary_model: str = "qwen3:8b"
    fallback_model: str = "qwen3:14b"
    model_timeout_seconds: int = 300
    model_num_predict: int = 256
    database_path: Path = Path("data/edith.sqlite3")
    log_level: str = "INFO"
