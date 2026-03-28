import pytest
from playwright.sync_api import Page

BASE_URL = "https://www.saucedemo.com"


@pytest.fixture
def login(page: Page):
    page.goto(BASE_URL)
