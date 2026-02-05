from __future__ import annotations

from playwright.sync_api import Page
from .base_page import BasePage


class CartPage(BasePage):
    _title = "//span[@class='title']"
    _cart_items = "//div[contains(@class,'cart_item')]"
    _continue_shopping = "//button[@id='continue-shopping']"
    _checkout = "//button[@id='checkout']"
    _remove_buttons = "//button[starts-with(@id,'remove')]"

    def __init__(self, page: Page, timeout_ms: int = 10000):
        super().__init__(page, timeout_ms=timeout_ms)

    def on_cart_page(self) -> bool:
        return self.is_visible(self._title) and self.text(self._title).strip().lower() == "your cart"

    def items_count(self) -> int:
        return self.page.locator(f"xpath={self._cart_items}").count()

    def continue_shopping(self) -> None:
        self.click(self._continue_shopping)

    def remove_first_item(self) -> None:
        self.page.locator(f"xpath=({self._remove_buttons})[1]").click(timeout=self.timeout_ms)
