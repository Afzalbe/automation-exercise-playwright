import pytest
from playwright.sync_api import expect
import config
from pages.home_page import HomePage


@pytest.mark.smoke
def test_ae_2_login_with_correct_credentials(login_page):
    login_page.login(config.TEST_USER_EMAIL, config.TEST_USER_PASSWORD)
    home_page = HomePage(login_page.page)

    #expect(home_page.header.logged_in_as).to_contain_text(config.TEST_USER_NAME)