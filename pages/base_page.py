from __future__ import annotations

from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page, timeout_ms: int = 10000):
        self.page = page
        self.timeout_ms = timeout_ms

    def goto(self, url: str) -> None:
        self.page.goto(url, wait_until="domcontentloaded", timeout=self.timeout_ms)

    def click(self, xpath: str) -> None:
        self.page.locator(f"xpath={xpath}").click(timeout=self.timeout_ms)

    def fill(self, xpath: str, value: str) -> None:
        self.page.locator(f"xpath={xpath}").fill(value, timeout=self.timeout_ms)

    def text(self, xpath: str) -> str:
        return self.page.locator(f"xpath={xpath}").inner_text(timeout=self.timeout_ms)

    def is_visible(self, xpath: str) -> bool:
        return self.page.locator(f"xpath={xpath}").is_visible(timeout=self.timeout_ms)
