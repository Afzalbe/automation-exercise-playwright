import pytest
from playwright.sync_api import expect
import config
from pages.home_page import HomePage
from components.header import Header

@pytest.mark.smoke
def test_ae_2_login_with_correct_credentials(login_page):
    login_page.login(config.TEST_USER_EMAIL, config.TEST_USER_PASSWORD)


    home_page = HomePage(login_page.page)
    expect(home_page.header.logged_in_as).to_contain_text(config.TEST_USER_NAME)


@pytest.mark.parametrize(
    "email, password",
    [
        ("test_123@gmaple.com", "Test12345"),
        (config.TEST_USER_EMAIL, "bek112211"),
    ],
    ids=["unknown-email", "wrong-password"],
)
def test_ae_3_login_with_incorrect_credentails(login_page, email, password):
    login_page.login(email, password)


    expect(login_page.error_message).to_be_visible()

@pytest.mark.smoke
def test_ae_4_logout(login_page , page ):
    login_page.login(config.TEST_USER_EMAIL, config.TEST_USER_PASSWORD)

    home_page = HomePage(login_page.page)
    home_page.header.logout_link.click()


    expect(home_page.header.signup_login_link).to_be_visible()
    expect(home_page.header.logged_in_as).to_be_hidden()
    
