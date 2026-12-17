from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    PRODUCT_NAMES = (By.CSS_SELECTOR, ".cart-item-row a.product-name")
    REMOVE_FICTION = (
        By.XPATH,
        "//tr[.//a[@href='/fiction']]//input[@name='removefromcart']",
    )
    UPDATE_CART = (By.NAME, "updatecart")
    SUMMARY = (By.CLASS_NAME, "order-summary-content")

    def product_names(self):
        self.find(self.SUMMARY)
        return [item.text for item in self.driver.find_elements(*self.PRODUCT_NAMES)]

    def remove_fiction(self):
        checkbox = self.find(self.REMOVE_FICTION)
        checkbox.click()
        self.click(self.UPDATE_CART)
        self.wait.until(EC.staleness_of(checkbox))

    def is_empty(self):
        return self.find(self.SUMMARY).text.strip() == "Your Shopping Cart is empty!"
