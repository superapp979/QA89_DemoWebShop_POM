from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    EMAIL = (By.ID, "Email")
    PASSWORD = (By.ID, "Password")
    SUBMIT = (By.CSS_SELECTOR, "input.login-button")

    def login(self, user):
        self.driver.get(f"{self.BASE_URL}/login")
        self.fill(self.EMAIL, user.email)
        self.fill(self.PASSWORD, user.password)
        self.click(self.SUBMIT)
