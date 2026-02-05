from __future__ import annotations

from pytest_bdd import given, then
from utils.config import get_settings
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


@given("user is on the login page")
def user_on_login_page(page, settings):
    login = LoginPage(page, timeout_ms=settings.timeout_ms)
    login.goto(settings.base_url)


@given("user is logged in")
def user_is_logged_in(page, settings):
    login = LoginPage(page, timeout_ms=settings.timeout_ms)
    login.goto(settings.base_url)
    login.login(settings.username, settings.password)

    products = ProductsPage(page, timeout_ms=settings.timeout_ms)
    assert products.on_products_page(), "Expected to land on Products page after login"


@then("user should be on products page")
def then_on_products_page(page, settings):
    products = ProductsPage(page, timeout_ms=settings.timeout_ms)
    assert products.on_products_page(), "User is not on Products page"
