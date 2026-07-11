from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class AdminPage(BasePage):
    BODY = (By.TAG_NAME, "body")

    def open_admin(self):
        self.open_url("/ghost/")

    def admin_loaded(self):
        body = self.wait_until_visible(self.BODY)
        return body.is_displayed()

    def get_admin_text(self):
        body = self.wait_until_visible(self.BODY)
        return body.text