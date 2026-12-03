import pytest

from pages.add_remove import AddRemovePage
from pages.login import LoginPage


@pytest.fixture
def sign_in(driver, visit):
    page = LoginPage(driver, visit).open()
    return lambda user, password: page.fill(user, password).submit()


def test_successful_login(sign_in):
    assert "You logged into a secure area!" in sign_in(
        "tomsmith", "SuperSecretPassword!"
    ).message()


def test_wrong_password(sign_in):
    assert "Your password is invalid!" in sign_in("tomsmith", "bad").message()


def test_empty_fields(sign_in):
    assert "Your username is invalid!" in sign_in("", "").message()


def test_logout(sign_in):
    login = sign_in("tomsmith", "SuperSecretPassword!").logout()
    assert "You logged out of the secure area!" in login.message()


def test_add_three(driver, visit):
    assert AddRemovePage(driver, visit).open().add(3).count() == 3


def test_remove_last(driver, visit):
    page = AddRemovePage(driver, visit).open().add(3)
    assert page.delete_last().count() == 2
