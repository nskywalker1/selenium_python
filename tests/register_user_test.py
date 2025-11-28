from pages.home_page import HomePage
from pages.signup_page import SignupPage
from models import UserData


def test_signup_flow(driver):
    home = HomePage(driver)
    signup = SignupPage(driver)

    user = UserData()
    username = user.name

    home.open_page()
    assert home.is_open()

    home.go_to_signup()
    assert signup.is_signup_page()

    signup.enter_credentials(user.name, user.email)
    signup.click_signup()
    assert signup.is_account_information_page()

    signup.fill_account_info(user)

    signup.click_create_account()
    assert signup.is_account_created()

    signup.click_continue()
    assert signup.get_logged_in_username() == username

    signup.delete_account()
    assert signup.is_account_deleted()

    signup.click_continue()
