import re

import pytest

from pages.home_page import HomePage
from pages.login_page import LoginPage

ADS = re.compile(r"googlesyndication|doubleclick|googleadservices|adservice")


@pytest.fixture(scope="session", autouse=True)
def test_id_attribute(playwright):
    playwright.selectors.set_test_id_attribute("data-qa")


@pytest.fixture(autouse=True)
def block_ads(page):
    page.route(ADS, lambda route: route.abort())


@pytest.fixture
def home_page(page):
    return HomePage(page).open()

@pytest.fixture
def login_page(page):
    return LoginPage(page).open()