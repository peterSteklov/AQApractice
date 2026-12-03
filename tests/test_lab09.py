import pytest
from selene import be, have

from pages.selene_pages import (
    SeleneElements,
    SeleneLogin,
    expect_dynamic_greeting,
)


@pytest.mark.parametrize(("user", "password", "message"), [
    ("tomsmith", "SuperSecretPassword!", "You logged into a secure area!"),
    ("tomsmith", "bad", "Your password is invalid!"),
    ("", "", "Your username is invalid!"),
], ids=["valid", "bad-password", "empty"])
def test_login_messages(selene_browser, user, password, message):
    login = SeleneLogin(selene_browser).submit(user, password)
    login.flash.should(be.visible).should(have.text(message))


def test_added_elements(selene_browser):
    SeleneElements(selene_browser).add(3).items.should(have.size(3))


def test_remove_last(selene_browser):
    page = SeleneElements(selene_browser).add(3).delete_last()
    page.items.should(have.size(2))


@pytest.mark.parametrize("example", [1, 2])
def test_dynamic_greeting(selene_browser, example):
    expect_dynamic_greeting(selene_browser, example)


def test_variant_large_heading(selene_browser):
    selene_browser.open("/large")
    selene_browser.element(".example h3").should(be.visible).should(
        have.text("Large & Deep DOM")
    )
