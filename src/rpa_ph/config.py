from __future__ import annotations

from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="RPA_PH_", env_file=".env", extra="ignore")

    base_url: str = "https://www.producthunt.com"
    headless: bool = True
    nav_timeout_ms: int = Field(default=30_000, ge=1_000, le=120_000)
    storage_state_path: Path = Path("state/producthunt.json")
    output_dir: Path = Path("data/raw")
    discover_cron: str | None = None
    discover_interval_minutes: int | None = Field(default=None, ge=1, le=1440)
    notify_wecom_webhook: str | None = None
    notify_feishu_webhook: str | None = None
    notify_on_failure_only: bool = True

    def ensure_paths(self) -> None:
        self.storage_state_path.parent.mkdir(parents=True, exist_ok=True)
        self.output_dir.mkdir(parents=True, exist_ok=True)


def get_settings() -> Settings:
    settings = Settings()
    settings.ensure_paths()
    return settings
