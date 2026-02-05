from __future__ import annotations

from pytest_bdd import when, then
from pages.products_page import ProductsPage


@then("inventory should show products")
def then_inventory_has_products(page, settings):
    products = ProductsPage(page, timeout_ms=settings.timeout_ms)
    assert products.inventory_count() > 0, "No products are displayed"


@then("cart badge should be 1")
def then_cart_badge_one(page, settings):
    products = ProductsPage(page, timeout_ms=settings.timeout_ms)
    assert products.cart_badge_count() == 1, "Expected cart badge to be 1"


@when("user sorts products by name A to Z")
def when_sort_name_az(page, settings):
    ProductsPage(page, timeout_ms=settings.timeout_ms).sort_by_value("az")


@when("user sorts products by price low to high")
def when_sort_price_low_high(page, settings):
    ProductsPage(page, timeout_ms=settings.timeout_ms).sort_by_value("lohi")
