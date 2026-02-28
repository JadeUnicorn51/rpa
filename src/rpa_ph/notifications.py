from __future__ import annotations

from rpa_ph.config import Settings
from rpa_ph.notifiers.base import CompositeNotifier, Notifier, NullNotifier
from rpa_ph.notifiers.feishu import FeishuWebhookNotifier
from rpa_ph.notifiers.wecom import WeComWebhookNotifier


def build_notifier(settings: Settings) -> Notifier:
    notifiers: list[Notifier] = []
    if settings.notify_wecom_webhook:
        notifiers.append(WeComWebhookNotifier(settings.notify_wecom_webhook))
    if settings.notify_feishu_webhook:
        notifiers.append(FeishuWebhookNotifier(settings.notify_feishu_webhook))

    if notifiers:
        return CompositeNotifier(notifiers)
    return NullNotifier()

