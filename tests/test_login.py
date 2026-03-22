
from pages.login_page import LoginPage

def test_valid_login(driver):
    page = LoginPage(driver)
    page.open()

    page.login("standard_user", "secret_sauce")

    assert "inventory" in driver.current_url


def test_invalid_login(driver):
    page = LoginPage(driver)
    page.open()

    page.login("standard_user", "wrong_password")

    assert page.error_displayed()
