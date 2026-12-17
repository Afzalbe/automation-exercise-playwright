from playwright.sync_api import Page 


class Header:
    def __init__(self, page:Page):
        self.page = page 
        self.home_link = page.get_by_role("link", name="Home")
        self.products_link = page.get_by_role("link", name="Products")
        self.cart_link = page.get_by_role("link", name="Cart", exact=True)
        self.signup_login_link = page.get_by_role("link", name="Signup / Login")
        self.logout_link = page.get_by_role("link", name="Logout")
        self.delete_account_link = page.get_by_role("link", name="Delete Account")
        self.logged_in_as = page.get_by_text("Logged in as")
