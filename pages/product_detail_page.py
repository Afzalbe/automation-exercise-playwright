from playwright.sync_api import Page 
from pages.base_page import BasePage


class ProductDetailPage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self.info =             page.locator(".product-information")
        self.name =             self.info.locator("h2")
        self.category =         self.info.get_by_text("Category:")
        self.price =             self.info.get_by_text("Rs.")
        self.availability = self.info.get_by_text("Availability:")
        self.condition =  self.info.get_by_text("Condition:")
        self.brand =            self.info.get_by_text("Brand:")
