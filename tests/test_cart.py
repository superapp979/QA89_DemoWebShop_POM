import pytest

from pages.books_page import BooksPage
from pages.cart_page import CartPage


def test_add_to_cart(driver):
    books = BooksPage(driver)
    books.add_fiction_to_cart()
    books.open_cart()

    cart = CartPage(driver)
    assert "Fiction" in cart.product_names()


@pytest.fixture
def cart_with_book(driver):
    books = BooksPage(driver)
    books.add_fiction_to_cart()
    books.open_cart()
    cart = CartPage(driver)
    assert "Fiction" in cart.product_names()
    return cart


def test_remove_from_cart(cart_with_book):
    cart_with_book.remove_fiction()

    assert "Fiction" not in cart_with_book.product_names()
    assert cart_with_book.is_empty()
