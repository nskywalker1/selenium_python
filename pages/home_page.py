from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    FEATURED_TITLE = (By.XPATH, '//h2[contains(text(), "Features Items")]')
    SIGNUP_LOGIN_BUTTON = (By.XPATH, "//a[contains(text(),'Signup / Login')]")

    def open_page(self):
        self.open("http://automationexercise.com")

    def is_open(self):
        return self.wait_visible(self.FEATURED_TITLE).is_displayed()

    def go_to_signup(self):
        self.click(self.SIGNUP_LOGIN_BUTTON)
