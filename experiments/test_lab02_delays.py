"""Intentionally brittle versions, excluded from the normal test suite."""

import time

import pytest
from selenium.webdriver.common.by import By


@pytest.mark.parametrize("delay", [0, 3], ids=["no-wait", "sleep-3"])
def test_read_dynamic_message(visit, driver, delay):
    visit("/dynamic_loading/2")
    driver.find_element(By.CSS_SELECTOR, "#start button").click()
    if delay:
        time.sleep(delay)
    assert driver.find_element(By.CSS_SELECTOR, "#finish h4").text == (
        "Hello World!"
    )
