from __future__ import annotations

from playwright.sync_api import Page
from .base_page import BasePage


class LoginPage(BasePage):
    # XPath selectors
    _username = "//input[@id='user-name']"
    _password = "//input[@id='password']"
    _login_btn = "//input[@id='login-button']"
    _error = "//h3[@data-test='error']"

    def __init__(self, page: Page, timeout_ms: int = 10000):
        super().__init__(page, timeout_ms=timeout_ms)

    def login(self, username: str, password: str) -> None:
        self.fill(self._username, username)
        self.fill(self._password, password)
        self.click(self._login_btn)

    def login_button_visible(self) -> bool:
        return self.is_visible(self._login_btn)

    def error_visible(self) -> bool:
        return self.is_visible(self._error)
