from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    BASE_URL = "https://demowebshop.tricentis.com"
    LOGOUT = (By.LINK_TEXT, "Log out")
    LOGIN_LINK = (By.CSS_SELECTOR, "a.ico-login")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def fill(self, locator, value):
        field = self.find(locator)
        field.clear()
        field.send_keys(value)

    def click(self, locator):
        self.find(locator).click()

    def logout(self):
        self.click(self.LOGOUT)
        self.find(self.LOGIN_LINK)

    def logout_is_displayed(self):
        return self.find(self.LOGOUT).is_displayed()
