from __future__ import annotations

from datetime import datetime, timezone

from pydantic import BaseModel, HttpUrl


class ProductItem(BaseModel):
    title: str
    url: HttpUrl
    captured_at_utc: datetime


def utc_now() -> datetime:
    return datetime.now(timezone.utc)

