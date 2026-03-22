
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_add_product_to_cart(driver):

    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_first_product()

    assert inventory.cart_count() == "1"
