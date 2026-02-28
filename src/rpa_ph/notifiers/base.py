from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Notification:
    title: str
    text: str
    level: str = "info"


class Notifier:
    async def send(self, note: Notification) -> None:
        raise NotImplementedError


class NullNotifier(Notifier):
    async def send(self, note: Notification) -> None:
        return None


class CompositeNotifier(Notifier):
    def __init__(self, notifiers: Iterable[Notifier]) -> None:
        self._notifiers = list(notifiers)

    async def send(self, note: Notification) -> None:
        for notifier in self._notifiers:
            await notifier.send(note)

