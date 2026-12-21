from pages.base_page import BasePage
from playwright.sync_api import Page 


class AccountPage(BasePage):

    def __init__(self, page:Page):
        super().__init__(page)
        self.account_created = page.get_by_test_id("account-created")
        self.account_delete = page.get_by_test_id("account-deleted")
        self.continue_button = page.get_by_test_id("continue-button")
        