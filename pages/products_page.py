from playwright.sync_api import Page 
from pages.base_page import BasePage


class ProductsPage(BasePage):
    URL_PATH = "/products"

    def __init__(self, page:Page):
        super().__init__(page)
        self.title = page.get_by_role("heading", name="All Products")
        self.product_cards = page.locator(".features_items .product-image-wrapper")
        self.view_product_link = page.get_by_role("link", name="View Product")
        self.search_products_fill = page.get_by_placeholder("Search Product")
        self.search_button = page.locator("#submit_search")   
        self.search_title = page.get_by_role("heading", name="Searched Products")
        self.product_names = page.locator(".productinfo p")
       


    def open_first_product(self):
        self.view_product_link.first.click()    



    def search(self, product_name):
        self.search_products_fill.fill(product_name)
        self.search_button.click()
    
