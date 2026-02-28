from __future__ import annotations

import logging

import httpx

from rpa_ph.notifiers.base import Notification, Notifier

logger = logging.getLogger(__name__)


class FeishuWebhookNotifier(Notifier):
    def __init__(self, webhook_url: str) -> None:
        self._webhook_url = webhook_url

    async def send(self, note: Notification) -> None:
        if not self._webhook_url:
            return None

        payload = {
            "msg_type": "text",
            "content": {"text": f"[{note.level}] {note.title}\n{note.text}"},
        }
        async with httpx.AsyncClient(timeout=10.0) as client:
            resp = await client.post(self._webhook_url, json=payload)
            if resp.status_code >= 300:
                logger.warning("Feishu notify failed: %s %s", resp.status_code, resp.text)

