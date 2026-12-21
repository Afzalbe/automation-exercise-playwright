
from playwright.sync_api import Page 
from pages.base_page import BasePage

class LoginPage(BasePage):
    URL_PATH = "/login"
    def __init__(self, page:Page):
       self.page = page 
       self.enter_email =    page.get_by_test_id("login-email")
       self.enter_password = page.get_by_placeholder("Password")
       self.login_button =   page.get_by_role("button", name="Login")
       self.error_message  = page.get_by_text("Your email or password is incorrect!")

   

    def login(self, email, password):
        self.enter_email.fill(email)
        self.enter_password.fill(password)
        self.login_button.click()
