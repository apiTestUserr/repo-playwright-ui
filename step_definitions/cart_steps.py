from __future__ import annotations

from pytest_bdd import when, then
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


@when("user adds a product to cart")
def when_add_product(page, settings):
    ProductsPage(page, timeout_ms=settings.timeout_ms).add_first_product_to_cart()


@when("user opens the cart")
def when_open_cart(page, settings):
    ProductsPage(page, timeout_ms=settings.timeout_ms).open_cart()
    assert CartPage(page, timeout_ms=settings.timeout_ms).on_cart_page(), "Not on cart page"


@when("user removes the product from cart")
def when_remove_from_cart(page, settings):
    CartPage(page, timeout_ms=settings.timeout_ms).remove_first_item()


@when("user clicks continue shopping")
def when_continue_shopping(page, settings):
    CartPage(page, timeout_ms=settings.timeout_ms).continue_shopping()


@then("cart should contain at least 1 item")
def then_cart_has_item(page, settings):
    assert CartPage(page, timeout_ms=settings.timeout_ms).items_count() >= 1, "Cart is empty"


@then("cart should be empty")
def then_cart_empty(page, settings):
    assert CartPage(page, timeout_ms=settings.timeout_ms).items_count() == 0, "Cart is not empty"
