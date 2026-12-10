from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class RegistrationPage(BasePage):
    FIRST_NAME = (By.ID, "FirstName")
    LAST_NAME = (By.ID, "LastName")
    EMAIL = (By.ID, "Email")
    PASSWORD = (By.ID, "Password")
    CONFIRM_PASSWORD = (By.ID, "ConfirmPassword")
    SUBMIT = (By.ID, "register-button")
    RESULT = (By.CSS_SELECTOR, ".registration-result-page .result")

    def register(self, user):
        self.driver.get(f"{self.BASE_URL}/register")
        self.fill(self.FIRST_NAME, user.first_name)
        self.fill(self.LAST_NAME, user.last_name)
        self.fill(self.EMAIL, user.email)
        self.fill(self.PASSWORD, user.password)
        self.fill(self.CONFIRM_PASSWORD, user.password)
        self.click(self.SUBMIT)

    def result_message(self):
        return self.find(self.RESULT).text.strip()
