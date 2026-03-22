
from selenium.webdriver.common.by import By

class InventoryPage:

    ADD_TO_CART = (By.CSS_SELECTOR, ".btn_inventory")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def __init__(self, driver):
        self.driver = driver

    def add_first_product(self):
        self.driver.find_elements(*self.ADD_TO_CART)[0].click()

    def cart_count(self):
        return self.driver.find_element(*self.CART_BADGE).text
