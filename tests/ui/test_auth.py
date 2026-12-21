import pytest
from playwright.sync_api import expect
import config
from pages.home_page import HomePage
from components.header import Header

from data.users import new_user
from pages.signup_page import SignupPage
from pages.account_page import AccountPage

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
    
@pytest.mark.smoke

def test_ae_1_register(login_page, page ):
    user = new_user()
    login_page.signup(user.name, user.email)

    signup_page = SignupPage(page)
    signup_page.fill_account_info(user)


    account_page = AccountPage(page)
    expect(account_page.account_created).to_be_visible()
    account_page.continue_button.click()


    home_page = HomePage(page)
    expect(home_page.header.logged_in_as).to_contain_text(user.name)


    home_page.header.delete_account_link.click()
    expect(account_page.account_delete).to_be_visible()

@pytest.mark.smoke
def test_ae_5_register_with_existing_email(login_page):
    login_page.signup(config.TEST_USER_NAME, config.TEST_USER_EMAIL)    


    expect(login_page.email_exist_error).to_be_visible()