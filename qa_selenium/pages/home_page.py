from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    SITE_BODY = (By.TAG_NAME, "body")

    def open_home(self):
        self.open_url("/")

    def get_body_text(self):
        body = self.wait_until_visible(self.SITE_BODY)
        return body.text

    def page_loaded(self):
        body = self.wait_until_visible(self.SITE_BODY)
        return body.is_displayed()