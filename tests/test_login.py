import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage


class TestLogin:
    def test_valid_login(self, login, page: Page):
        login_page = LoginPage(page)
        login_page.login("standard_user", "secret_sauce")
        assert page.url.endswith("/inventory.html")

    def test_invalid_login(self, login, page: Page):
        login_page = LoginPage(page)
        login_page.login("invalid_user", "wrong_password")
        assert login_page.error_message.is_visible()

    def test_locked_out_user(self, login, page: Page):
        login_page = LoginPage(page)
        login_page.login("locked_out_user", "secret_sauce")
        assert "Epic sadface" in login_page.error_message.inner_text()
