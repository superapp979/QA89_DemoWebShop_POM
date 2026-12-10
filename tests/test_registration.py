from models.user import User
from pages.registration_page import RegistrationPage


def test_registration_success(driver):
    page = RegistrationPage(driver)
    page.register(User())
    assert page.result_message() == "Your registration completed"
