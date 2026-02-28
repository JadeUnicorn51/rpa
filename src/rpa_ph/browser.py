from __future__ import annotations

import asyncio
import logging

from playwright.async_api import Browser, BrowserContext, Page, Playwright, async_playwright

from rpa_ph.config import Settings

logger = logging.getLogger(__name__)


async def manual_login(settings: Settings) -> None:
    logger.info("Starting manual login flow.")
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()
        await page.goto(f"{settings.base_url}/login", wait_until="domcontentloaded")

        loop = asyncio.get_running_loop()
        await loop.run_in_executor(
            None,
            input,
            "Complete login in browser, then press Enter here to save state...",
        )

        await context.storage_state(path=str(settings.storage_state_path))
        await browser.close()
    logger.info("Saved auth state to %s", settings.storage_state_path)


async def open_page(settings: Settings) -> tuple[Playwright, Browser, BrowserContext, Page]:
    pw_manager = async_playwright()
    pw = await pw_manager.start()
    browser = await pw.chromium.launch(headless=settings.headless)

    context = await browser.new_context(
        storage_state=str(settings.storage_state_path) if settings.storage_state_path.exists() else None
    )
    context.set_default_navigation_timeout(settings.nav_timeout_ms)
    page = await context.new_page()
    return pw, browser, context, page


async def close_page(pw_manager: Playwright, browser: Browser, context: BrowserContext) -> None:
    await context.close()
    await browser.close()
    await pw_manager.stop()
