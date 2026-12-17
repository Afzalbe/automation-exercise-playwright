from playwright.sync_api import Page
from pages.base_page import BasePage
from components.header import Header

class HomePage(BasePage):
    URL_PATH = "/"
    def __init__(self, page:Page):
        super().__init__(page)
        self.header= Header(page)
        self.slider = page.locator("#slider")