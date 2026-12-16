import pytest
from playwright.sync_api import expect


@pytest.mark.smoke
def test_home_page_opens(home_page):
    expect(home_page.page).to_have_title("Automation Exercise")
    expect(home_page.slider).to_be_visible()
    expect(home_page.header.signup_login_link).to_be_visible()