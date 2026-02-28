from __future__ import annotations

import logging
from pathlib import Path

from tenacity import RetryError, retry, stop_after_attempt, wait_exponential_jitter

from rpa_ph.config import Settings
from rpa_ph.models import utc_now
from rpa_ph.notifications import build_notifier
from rpa_ph.notifiers.base import Notification
from rpa_ph.workflows.discovery import collect_discovery

logger = logging.getLogger(__name__)


@retry(stop=stop_after_attempt(3), wait=wait_exponential_jitter(initial=1.0, max=30.0))
async def _collect_discovery_with_retry(settings: Settings, limit: int, max_scrolls: int) -> Path:
    return await collect_discovery(settings, limit=limit, max_scrolls=max_scrolls)


async def run_discovery(settings: Settings, limit: int, max_scrolls: int) -> Path:
    notifier = build_notifier(settings)
    try:
        output = await _collect_discovery_with_retry(settings, limit=limit, max_scrolls=max_scrolls)
        if not settings.notify_on_failure_only:
            await notifier.send(
                Notification(
                    title="discover.success",
                    text=f"Saved discovery feed to {output} at {utc_now().isoformat()}",
                    level="info",
                )
            )
        return output
    except RetryError as exc:
        await notifier.send(
            Notification(
                title="discover.failed",
                text=f"Retry exhausted: {exc}",
                level="error",
            )
        )
        raise
    except Exception as exc:
        await notifier.send(
            Notification(
                title="discover.failed",
                text=f"Unhandled error: {exc}",
                level="error",
            )
        )
        raise
