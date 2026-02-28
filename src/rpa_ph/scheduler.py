from __future__ import annotations

import asyncio
import logging

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger

from rpa_ph.config import Settings
from rpa_ph.runner import run_discovery

logger = logging.getLogger(__name__)


def _build_trigger(settings: Settings) -> CronTrigger:
    if settings.discover_cron:
        return CronTrigger.from_crontab(settings.discover_cron)
    if settings.discover_interval_minutes:
        return CronTrigger(minute=f"*/{settings.discover_interval_minutes}")
    raise ValueError("No schedule configured. Provide cron or interval minutes.")


async def start_scheduler(settings: Settings, limit: int, max_scrolls: int) -> None:
    scheduler = AsyncIOScheduler()
    trigger = _build_trigger(settings)
    scheduler.add_job(run_discovery, trigger, args=[settings, limit, max_scrolls])
    scheduler.start()
    logger.info("Scheduler started.")

    try:
        await asyncio.Event().wait()
    except (KeyboardInterrupt, SystemExit):
        logger.info("Scheduler stopped.")
        scheduler.shutdown()
