from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def open(self, url):
        self.driver.get(url)

    def find(self, locator):
        return self.driver.find_element(*locator)

    def finds(self, locators):
        return self.driver.find_elements(*locators)

    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def click(self, locator):
        self.wait_clickable(locator).click()

    def type(self, locator, text):
        el = self.wait_visible(locator)
        el.clear()
        el.send_keys(text)

    def select_by_text(self, locator, text):
        element = self.wait_visible(locator)
        Select(element).select_by_visible_text(text)

    def check_url_contains(self, text):
        return text in self.driver.current_url

    def toggle(self, locator, expected_state=True):
        el = self.wait_visible(locator)

        current_state = el.is_selected()
        if current_state != expected_state:
            el.click()
