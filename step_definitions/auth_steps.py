from __future__ import annotations

from pytest_bdd import when, then
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from utils.config import get_settings


@when("user logs in with valid credentials")
def when_login_valid(page, settings):
    LoginPage(page, timeout_ms=settings.timeout_ms).login(settings.username, settings.password)


@when("user logs in with invalid credentials")
def when_login_invalid(page, settings):
    # Invalid username, valid password from env
    LoginPage(page, timeout_ms=settings.timeout_ms).login("invalid_user", settings.password)


@when("user logs in with empty username")
def when_login_empty_username(page, settings):
    LoginPage(page, timeout_ms=settings.timeout_ms).login("", settings.password)


@when("user logs in with empty password")
def when_login_empty_password(page, settings):
    LoginPage(page, timeout_ms=settings.timeout_ms).login(settings.username, "")


@when("user logs in with locked out user")
def when_login_locked_out(page, settings):
    # SauceDemo built-in locked user (kept in code as a known system account)
    LoginPage(page, timeout_ms=settings.timeout_ms).login("locked_out_user", settings.password)


@then("user should be redirected to products page")
def then_redirected_to_products(page, settings):
    products = ProductsPage(page, timeout_ms=settings.timeout_ms)
    assert products.on_products_page(), "Expected Products page after successful login"


@then("login button should still be displayed")
def then_login_button_still_displayed(page, settings):
    assert LoginPage(page, timeout_ms=settings.timeout_ms).login_button_visible(), "Login button not visible"


@then("error message should be displayed")
def then_error_message_displayed(page, settings):
    assert LoginPage(page, timeout_ms=settings.timeout_ms).error_visible(), "Error message not visible"
