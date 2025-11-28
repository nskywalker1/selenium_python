from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class SignupPage(BasePage):

    # ---------- Locators ----------
    NEW_USER_TITLE = (By.XPATH, "//h2[contains(text(),'New User Signup')]")
    NAME_INPUT = (By.NAME, "name")
    EMAIL_INPUT = (By.XPATH, "//input[@data-qa='signup-email']")
    SIGNUP_BUTTON = (By.XPATH, "//button[@data-qa='signup-button']")
    ACCOUNT_INFORMATION_TITLE = (By.XPATH, "//b[text()='Enter Account Information']")
    GENDER_MR = (By.ID, "id_gender1")
    PASSWORD_INPUT = (By.ID, "password")

    DAY_SELECT = (By.ID, "days")
    MONTH_SELECT = (By.ID, "months")
    YEAR_SELECT = (By.ID, "years")

    NEWSLETTER_CHECKBOX = (By.ID, "newsletter")
    SPECIAL_OFFERS_CHECKBOX = (By.ID, "optin")

    FIRST_NAME_INPUT = (By.ID, "first_name")
    LAST_NAME_INPUT = (By.ID, "last_name")
    ADDRESS1_INPUT = (By.ID, "address1")
    ADDRESS2_INPUT = (By.ID, "address2")
    COUNTRY_SELECT = (By.ID, "country")
    STATE_INPUT = (By.ID, "state")
    CITY_INPUT = (By.ID, "city")
    ZIPCODE_INPUT = (By.ID, "zipcode")
    MOBILE_INPUT = (By.ID, "mobile_number")

    CREATE_ACCOUNT_BUTTON = (By.XPATH, '//*[@data-qa="create-account"]')
    ACCOUNT_CREATED_TITLE = (By.XPATH, '//*[@data-qa="account-created"]')
    ACCOUNT_DELETED_TITLE = (By.XPATH, '//*[@data-qa="account-deleted"]')
    CONTINUE_BUTTON = (By.XPATH, '//*[@data-qa="continue-button"]')
    LOGGED_IN_TEXT = (By.XPATH, '//a[contains(text(), "Logged in as")]')
    DELETE_BTN = (By.XPATH, '//a[@href="/delete_account"]')

    # ---------- Assertions ----------
    def is_signup_page(self):
        return self.wait_visible(self.NEW_USER_TITLE).is_displayed()

    def is_account_information_page(self):
        return self.wait_visible(self.ACCOUNT_INFORMATION_TITLE).is_displayed()

    def is_account_created(self):
        return self.wait_visible(self.ACCOUNT_CREATED_TITLE).is_displayed()

    def is_account_deleted(self):
        return self.wait_visible(self.ACCOUNT_DELETED_TITLE).is_displayed()

    # ---------- Interaction ----------
    def enter_credentials(self, name, email):
        self.type(self.NAME_INPUT, name)
        self.type(self.EMAIL_INPUT, email)

    def click_signup(self):
        self.click(self.SIGNUP_BUTTON)

    def click_create_account(self):
        self.click(self.CREATE_ACCOUNT_BUTTON)

    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)

    def delete_account(self):
        self.click(self.DELETE_BTN)

    # ---------- Dropdown getters ----------
    def get_selected(self, locator):
        select = Select(self.find(locator))
        return select.first_selected_option.text

    def get_logged_in_username(self):
        text = self.wait_visible(self.LOGGED_IN_TEXT).text
        return text.split("Logged in as ")[1].strip()

    def fill_account_info(self, user):
        mapping = {
            "password": (self.PASSWORD_INPUT, "input"),
            "day": (self.DAY_SELECT, "select"),
            "month": (self.MONTH_SELECT, "select"),
            "year": (self.YEAR_SELECT, "select"),
            "first_name": (self.FIRST_NAME_INPUT, "input"),
            "last_name": (self.LAST_NAME_INPUT, "input"),
            "address1": (self.ADDRESS1_INPUT, "input"),
            "city": (self.CITY_INPUT, "input"),
            "zipcode": (self.ZIPCODE_INPUT, "input"),
            "mobile": (self.MOBILE_INPUT, "input"),
            "state": (self.STATE_INPUT, "input"),
            "country": (self.COUNTRY_SELECT, "select"),
        }

        for field, (locator, field_type) in mapping.items():
            value = getattr(user, field)
            if not value:
                continue

            if field_type == "input":
                self.type(locator, value)
            else:
                self.select_by_text(locator, value)

        self.toggle(self.GENDER_MR, True)
        self.toggle(self.NEWSLETTER_CHECKBOX, True)
        self.toggle(self.SPECIAL_OFFERS_CHECKBOX, True)
