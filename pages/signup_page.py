from pages.base_page import BasePage
from playwright.sync_api import Page


class SignupPage(BasePage):
    URL_PATH = "/signup"
    def __init__(self, page):
        super().__init__(page)


        self.gender = page.get_by_label("Mr.", exact=True)
        self.password = page.get_by_test_id("password")
        self.days   = page.get_by_test_id("days")
        self.months = page.get_by_test_id("months")
        self.years  = page.get_by_test_id("years")
        self.first_name = page.get_by_test_id("first_name")
        self.last_name = page.get_by_test_id("last_name")
        self.company = page.get_by_test_id("company")
        self.address = page.get_by_test_id("address")
        self.country = page.get_by_test_id("country")
        self.state  =  page.get_by_test_id("state")
        self.zipcode = page.get_by_test_id("zipcode")
        self.city =  page.get_by_test_id("city")
        self.numer = page.get_by_test_id("mobile_number")
        self.creat_account = page.get_by_role("button", name="Create Account")



    def fill_account_info(self, user ):
        self.gender.check() 
        self.password.fill(user.password)  
        self.days.select_option("22")
        self.months.select_option("2")
        self.years.select_option("2002")
        self.first_name.fill(user.first_name)
        self.last_name.fill(user.last_name)
        self.company.fill(user.company)
        self.address.fill(user.address)
        self.country.select_option("Canada")
        self.state.fill(user.state)
        self.city.fill(user.city)
        self.zipcode.fill(user.zipcode)
        self.numer.fill(user.numer)
        self.creat_account.click()
