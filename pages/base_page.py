from playwright.sync_api import Page 
import config
class BasePage:
    URL_PATH = "https://automationexercise.com/"

    def __init__(self, page: Page):
        self.page = page


    def open(self):
        self.page.goto(config.BASE_URL + self.URL_PATH)    
        return self


    
    def wait_until_opened(self):
        self.page.wait_for_url(re.compile(rf"{re.escape(self.URL_PATH)}(\?|#|$)"))
        return self      