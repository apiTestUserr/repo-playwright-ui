from __future__ import annotations

from playwright.sync_api import Page
from .base_page import BasePage


class ProductsPage(BasePage):
    _title = "//span[@class='title']"
    _inventory_items = "//div[contains(@class,'inventory_item')]"
    _first_add_to_cart = "(//button[starts-with(@id,'add-to-cart')])[1]"
    _first_remove = "(//button[starts-with(@id,'remove')])[1]"
    _cart_link = "//a[contains(@class,'shopping_cart_link')]"
    _cart_badge = "//span[contains(@class,'shopping_cart_badge')]"
    _sort_select = "//select[@data-test='product_sort_container']"

    def __init__(self, page: Page, timeout_ms: int = 10000):
        super().__init__(page, timeout_ms=timeout_ms)

    def on_products_page(self) -> bool:
        return self.is_visible(self._title) and self.text(self._title).strip().lower() == "products"

    def inventory_count(self) -> int:
        return self.page.locator(f"xpath={self._inventory_items}").count()

    def add_first_product_to_cart(self) -> None:
        self.click(self._first_add_to_cart)

    def remove_first_product(self) -> None:
        self.click(self._first_remove)

    def open_cart(self) -> None:
        self.click(self._cart_link)

    def cart_badge_count(self) -> int:
        loc = self.page.locator(f"xpath={self._cart_badge}")
        if not loc.is_visible():
            return 0
        return int(loc.inner_text().strip())

    def sort_by_value(self, value: str) -> None:
        # Playwright select_option on a select element
        self.page.locator(f"xpath={self._sort_select}").select_option(value=value)

    def first_item_name(self) -> str:
        return self.page.locator("xpath=(//div[@class='inventory_item_name'])[1]").inner_text().strip()

    def first_item_price(self) -> float:
        price = self.page.locator("xpath=(//div[@class='inventory_item_price'])[1]").inner_text().strip()
        return float(price.replace("$",""))
