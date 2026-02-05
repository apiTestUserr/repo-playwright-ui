from __future__ import annotations

import pytest
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page
from utils.config import get_settings, Settings

pytest_plugins = (
    "step_definitions.common_steps",
    "step_definitions.auth_steps",
    "step_definitions.cart_steps",
    "step_definitions.inventory_steps",
)

@pytest.fixture(scope="session")
def settings() -> Settings:
    return get_settings()


@pytest.fixture(scope="session")
def browser(settings: Settings) -> Browser:
    with sync_playwright() as p:
        browser_type = getattr(p, settings.browser)
        br = browser_type.launch(
            headless=settings.headless,
            slow_mo=settings.slow_mo_ms if settings.slow_mo_ms > 0 else None,
        )
        yield br
        br.close()


@pytest.fixture()
def context(browser: Browser) -> BrowserContext:
    ctx = browser.new_context()
    yield ctx
    ctx.close()


@pytest.fixture()
def page(context: BrowserContext, settings: Settings) -> Page:
    pg = context.new_page()
    pg.set_default_timeout(settings.timeout_ms)
    yield pg
    pg.close()
