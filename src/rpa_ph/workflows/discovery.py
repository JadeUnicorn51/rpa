from __future__ import annotations

import json
import logging
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from rpa_ph.browser import close_page, open_page
from rpa_ph.config import Settings
from rpa_ph.models import ProductItem, utc_now

logger = logging.getLogger(__name__)


EXTRACT_SCRIPT = """
() => {
  const links = Array.from(document.querySelectorAll("a[href*='/posts/']"));
  const items = [];
  for (const link of links) {
    const href = link.getAttribute("href");
    const text = (link.textContent || "").trim().replace(/\\s+/g, " ");
    if (!href || !text) continue;
    const abs = href.startsWith("http") ? href : `https://www.producthunt.com${href}`;
    items.push({ title: text, url: abs });
  }
  return items;
}
"""


def _timestamp_suffix() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def _dedupe(raw_items: list[dict[str, Any]], limit: int) -> list[ProductItem]:
    seen: set[str] = set()
    result: list[ProductItem] = []
    now = utc_now()
    for item in raw_items:
        url = item.get("url", "").strip()
        title = item.get("title", "").strip()
        if not url or not title or url in seen:
            continue
        seen.add(url)
        result.append(ProductItem(title=title, url=url, captured_at_utc=now))
        if len(result) >= limit:
            break
    return result


async def collect_discovery(settings: Settings, limit: int = 30, max_scrolls: int = 5) -> Path:
    logger.info("Collecting discovery feed from Product Hunt.")
    pw_manager, browser, context, page = await open_page(settings)
    try:
        await page.goto(settings.base_url, wait_until="domcontentloaded")

        harvested: list[dict[str, Any]] = []
        for _ in range(max_scrolls):
            chunk = await page.evaluate(EXTRACT_SCRIPT)
            harvested.extend(chunk)
            if len(harvested) >= limit:
                break
            await page.mouse.wheel(0, 1500)
            await page.wait_for_timeout(1200)

        items = _dedupe(harvested, limit=limit)
        payload = {
            "source": "producthunt",
            "captured_at_utc": utc_now().isoformat(),
            "count": len(items),
            "items": [item.model_dump(mode="json") for item in items],
        }
        output_path = settings.output_dir / f"discovery-{_timestamp_suffix()}.json"
        output_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        logger.info("Saved %s items to %s", len(items), output_path)
        return output_path
    finally:
        await close_page(pw_manager, browser, context)
