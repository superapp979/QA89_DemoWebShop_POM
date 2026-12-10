import pytest
from selenium import webdriver

from models.user import User
from pages.registration_page import RegistrationPage


@pytest.fixture
def driver():
    with webdriver.Chrome() as browser:
        browser.implicitly_wait(10)
        yield browser


@pytest.fixture
def registered_user(driver):
    user = User()
    page = RegistrationPage(driver)
    page.register(user)
    page.logout()
    return user
