from __future__ import annotations

from pathlib import Path

from rpa_ph.config import Settings


def test_settings_override_from_env(monkeypatch) -> None:
    monkeypatch.setenv("RPA_PH_HEADLESS", "false")
    monkeypatch.setenv("RPA_PH_NAV_TIMEOUT_MS", "45000")
    monkeypatch.setenv("RPA_PH_STORAGE_STATE_PATH", "state/custom.json")
    monkeypatch.setenv("RPA_PH_DISCOVER_INTERVAL_MINUTES", "30")

    settings = Settings()

    assert settings.headless is False
    assert settings.nav_timeout_ms == 45000
    assert settings.storage_state_path == Path("state/custom.json")
    assert settings.discover_interval_minutes == 30
