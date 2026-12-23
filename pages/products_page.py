from playwright.sync_api import Page 
from pages.base_page import BasePage


class ProductsPage(BasePage):
    URL_PATH = "/products"

    def __init__(self, page:Page):
        super().__init__(page)
        self.title = page.get_by_role("heading", name="All Products")
        self.product_cards = page.locator(".features_items .product-image-wrapper")
        self.view_product_link = page.get_by_role("link", name="View Product")


    def open_first_product(self):
        self.view_product_link.first.click()    