from __future__ import annotations

import asyncio
from pathlib import Path

import typer

from rpa_ph.browser import manual_login
from rpa_ph.config import get_settings
from rpa_ph.logging import setup_logging
from rpa_ph.runner import run_discovery
from rpa_ph.scheduler import start_scheduler

app = typer.Typer(help="Product Hunt automation CLI.")
auth_app = typer.Typer(help="Authentication and session commands.")
run_app = typer.Typer(help="Workflow execution commands.")
schedule_app = typer.Typer(help="Scheduler commands.")

app.add_typer(auth_app, name="auth")
app.add_typer(run_app, name="run")
app.add_typer(schedule_app, name="schedule")


@auth_app.command("login")
def auth_login() -> None:
    """Open a browser for manual login and persist storage state."""
    setup_logging()
    settings = get_settings()
    asyncio.run(manual_login(settings))
    typer.echo(f"Saved storage state: {settings.storage_state_path}")


@run_app.command("discover")
def run_discover(
    limit: int = typer.Option(30, min=1, max=200),
    max_scrolls: int = typer.Option(6, min=1, max=30),
) -> None:
    """Collect products from Product Hunt discovery page."""
    setup_logging()
    settings = get_settings()
    output: Path = asyncio.run(run_discovery(settings, limit=limit, max_scrolls=max_scrolls))
    typer.echo(f"Discovery data written to: {output}")


@schedule_app.command("discover")
def schedule_discover(
    limit: int = typer.Option(30, min=1, max=200),
    max_scrolls: int = typer.Option(6, min=1, max=30),
    cron: str = typer.Option("", help="Crontab format, e.g. '0 * * * *'"),
    interval_minutes: int = typer.Option(0, min=0, max=1440),
) -> None:
    """Run discovery workflow on a schedule."""
    setup_logging()
    settings = get_settings()
    if cron.strip():
        settings.discover_cron = cron.strip()
        settings.discover_interval_minutes = None
    if interval_minutes > 0:
        settings.discover_interval_minutes = interval_minutes
        settings.discover_cron = None
    asyncio.run(start_scheduler(settings, limit=limit, max_scrolls=max_scrolls))


if __name__ == "__main__":
    app()
