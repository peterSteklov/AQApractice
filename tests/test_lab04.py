import pytest
from selenium.webdriver.common.by import By

from pages.login import LoginPage


@pytest.mark.parametrize(("user", "password", "expected"), [
    ("tomsmith", "SuperSecretPassword!", "You logged into a secure area!"),
    ("tomsmith", "wrong", "Your password is invalid!"),
    ("unknown", "SuperSecretPassword!", "Your username is invalid!"),
    ("", "SuperSecretPassword!", "Your username is invalid!"),
    ("tomsmith", "", "Your password is invalid!"),
], ids=["valid", "wrong-password", "unknown-user", "empty-user", "empty-pass"])
def test_login_data(driver, visit, user, password, expected):
    page = LoginPage(driver, visit).open().fill(user, password).submit()
    actual = page.message()
    print(actual)
    assert expected in actual


@pytest.mark.parametrize(("expected", "label"), [
    (True, "checkbox 1"),
    (False, "checkbox 1"),
], ids=["checked", "unchecked"])
def test_checkbox_data(driver, visit, expected, label):
    visit("/checkboxes")
    form = driver.find_element(By.ID, "checkboxes")
    checkbox = form.find_elements(By.TAG_NAME, "input")[0]
    if checkbox.is_selected() != expected:
        checkbox.click()
    print(label, checkbox.is_selected())
    assert form.text.splitlines()[0].strip() == label
    assert checkbox.is_selected() is expected


@pytest.mark.parametrize(("code", "expected"), [
    ("200", "This page returned a 200 status code."),
    ("404", "This page returned a 404 status code."),
    ("500", "This page returned a 500 status code."),
], ids=["status-200", "status-404", "status-500"])
def test_status_code(visit, driver, code, expected):
    visit(f"/status_codes/{code}")
    actual = driver.find_element(By.CSS_SELECTOR, ".example p").text
    print(actual)
    assert expected in actual
