import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

START = (By.CSS_SELECTOR, "#start button")
FINISH = (By.CSS_SELECTOR, "#finish h4")
TOGGLE_CHECK = (By.CSS_SELECTOR, "#checkbox-example button")
CHECKBOX = (By.CSS_SELECTOR, "#checkbox-example input[type=checkbox]")
TOGGLE_INPUT = (By.CSS_SELECTOR, "#input-example button")
FIELD = (By.CSS_SELECTOR, "#input-example input")
MESSAGE = (By.ID, "message")


@pytest.mark.parametrize("example", [1, 2])
def test_hello_world(visit, driver, wait, example):
    visit(f"/dynamic_loading/{example}")
    driver.find_element(*START).click()
    # Wait for the greeting to become visible after loading.
    assert wait.until(EC.visibility_of_element_located(FINISH)).text == (
        "Hello World!"
    )


@pytest.mark.parametrize("example", [1, 2])
def test_greeting_hidden_during_loading(visit, driver, wait, example):
    visit(f"/dynamic_loading/{example}")
    driver.find_element(*START).click()
    # Observe the loader before checking that the greeting is hidden.
    wait.until(EC.visibility_of_element_located((By.ID, "loading")))
    assert wait.until(EC.invisibility_of_element_located(FINISH))


def test_remove_restore_and_select_checkbox(visit, driver, wait):
    visit("/dynamic_controls")
    driver.find_element(*TOGGLE_CHECK).click()
    # Remove disposes of the checkbox, then Add restores it.
    wait.until(EC.invisibility_of_element_located(CHECKBOX))
    wait.until(EC.element_to_be_clickable(TOGGLE_CHECK)).click()
    # The restored checkbox must be visible and enabled before selection.
    wait.until(EC.element_to_be_clickable(CHECKBOX)).click()
    # Confirm that the browser registered the check.
    assert wait.until(EC.element_located_to_be_selected(CHECKBOX))


def test_enable_and_type(visit, driver, wait):
    visit("/dynamic_controls")
    assert not driver.find_element(*FIELD).is_enabled()
    driver.find_element(*TOGGLE_INPUT).click()
    # The field is already in the DOM but typing requires it to be enabled.
    field = wait.until(EC.element_to_be_clickable(FIELD))
    field.send_keys("explicit wait")
    assert field.get_property("value") == "explicit wait"


def test_disable_input(visit, driver, wait):
    visit("/dynamic_controls")
    driver.find_element(*TOGGLE_INPUT).click()
    # The message confirms completion of the enable operation.
    wait.until(EC.text_to_be_present_in_element(MESSAGE, "It's enabled!"))
    driver.find_element(*TOGGLE_INPUT).click()
    # Wait for confirmation that the input has been disabled again.
    wait.until(EC.text_to_be_present_in_element(MESSAGE, "It's disabled!"))
    assert not driver.find_element(*FIELD).is_enabled()
