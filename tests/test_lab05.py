from contextlib import contextmanager

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


@contextmanager
def child_window(driver, wait):
    origin = driver.current_window_handle
    before = set(driver.window_handles)
    driver.find_element(By.LINK_TEXT, "Click Here").click()
    wait.until(EC.new_window_is_opened(list(before)))
    child, = set(driver.window_handles) - before
    try:
        driver.switch_to.window(child)
        yield child
    finally:
        if child in driver.window_handles:
            driver.switch_to.window(child)
            driver.close()
        driver.switch_to.window(origin)


def test_opens_distinct_window(driver, visit, wait):
    visit("/windows")
    origin = driver.current_window_handle
    with child_window(driver, wait) as child:
        assert child != origin
        assert len(driver.window_handles) == 2


def test_child_title_and_heading(driver, visit, wait):
    visit("/windows")
    with child_window(driver, wait):
        assert driver.title == "New Window"
        assert driver.find_element(By.TAG_NAME, "h3").text == "New Window"


def test_child_closes_and_origin_is_restored(driver, visit, wait):
    visit("/windows")
    origin = driver.current_window_handle
    title = driver.title
    with child_window(driver, wait):
        assert driver.current_url.endswith("/windows/new")
    assert driver.window_handles == [origin]
    assert driver.current_window_handle == origin
    assert driver.title == title
    assert driver.find_element(By.LINK_TEXT, "Click Here").is_displayed()


@pytest.mark.parametrize(("label", "prompt", "action", "result"), [
    ("JS Alert", "I am a JS Alert", "accept",
     "You successfully clicked an alert"),
    ("JS Confirm", "I am a JS Confirm", "dismiss", "You clicked: Cancel"),
    ("JS Prompt", "I am a JS prompt", "type", "You entered: variant 10"),
], ids=["accept-alert", "cancel-confirm", "fill-prompt"])
def test_dialog(driver, visit, wait, label, prompt, action, result):
    visit("/javascript_alerts")
    driver.find_element(
        By.XPATH, f"//button[normalize-space()='Click for {label}']"
    ).click()
    alert = wait.until(EC.alert_is_present())
    assert alert.text == prompt
    if action == "type":
        alert.send_keys("variant 10")
    if action == "dismiss":
        alert.dismiss()
    else:
        alert.accept()
    assert driver.find_element(By.ID, "result").text == result


def test_nested_frames(driver, visit, wait):
    visit("/nested_frames")
    try:
        wait.until(EC.frame_to_be_available_and_switch_to_it("frame-top"))
        for name, value in (("frame-left", "LEFT"), ("frame-right", "RIGHT")):
            wait.until(EC.frame_to_be_available_and_switch_to_it(name))
            try:
                assert driver.find_element(By.TAG_NAME, "body").text == value
            finally:
                driver.switch_to.parent_frame()
    finally:
        driver.switch_to.default_content()
    assert driver.find_element(By.NAME, "frame-bottom")
