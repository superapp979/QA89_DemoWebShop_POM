from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class BooksPage(BasePage):
    ADD_FICTION = (By.CSS_SELECTOR, "[data-productid='45'] .product-box-add-to-cart-button")
    CART_COUNT = (By.CSS_SELECTOR, ".header-links .cart-qty")
    CART_LINK = (By.CSS_SELECTOR, ".header-links a.ico-cart")

    def add_fiction_to_cart(self):
        self.driver.get(f"{self.BASE_URL}/books")
        self.click(self.ADD_FICTION)
        self.wait.until(EC.text_to_be_present_in_element(self.CART_COUNT, "(1)"))

    def open_cart(self):
        self.click(self.CART_LINK)
