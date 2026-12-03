from decimal import Decimal

import pytest
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select


@pytest.mark.parametrize("target", ["0", "2.5", "5"])
def test_slider(driver, visit, target):
    visit("/horizontal_slider")
    slider = driver.find_element(By.CSS_SELECTOR, "input[type=range]")
    slider.send_keys(Keys.HOME, *([Keys.RIGHT] * int(Decimal(target) * 2)))
    assert Decimal(driver.find_element(By.ID, "range").text) == Decimal(target)


def test_slider_stays_at_upper_boundary(driver, visit):
    visit("/horizontal_slider")
    slider = driver.find_element(By.CSS_SELECTOR, "input[type=range]")
    slider.send_keys(Keys.END, Keys.RIGHT)
    assert driver.find_element(By.ID, "range").text == "5"


@pytest.mark.parametrize(
    ("value", "text"), [("1", "Option 1"), ("2", "Option 2")]
)
def test_select_each_option(driver, visit, value, text):
    visit("/dropdown")
    menu = Select(driver.find_element(By.ID, "dropdown"))
    menu.select_by_value(value)
    assert menu.first_selected_option.text == text


@pytest.mark.parametrize("index", [1, 2, 3])
def test_hover_reveals_caption(driver, visit, wait, index):
    visit("/hovers")
    figures = driver.find_elements(By.CLASS_NAME, "figure")
    caption = figures[index - 1].find_element(By.TAG_NAME, "h5")
    assert not caption.is_displayed()
    ActionChains(driver).move_to_element(figures[index - 1]).perform()
    assert wait.until(EC.visibility_of(caption)).text == f"name: user{index}"


@pytest.mark.parametrize(("key", "name"), [
    (Keys.ESCAPE, "ESCAPE"), (Keys.TAB, "TAB"), (Keys.ARROW_UP, "UP"),
    (Keys.ARROW_LEFT, "LEFT"), (Keys.ARROW_RIGHT, "RIGHT"), ("a", "A"),
], ids=["escape", "tab", "up", "left", "right", "letter-a"])
def test_keys(driver, visit, wait, key, name):
    visit("/key_presses")
    driver.find_element(By.ID, "target").send_keys(key)
    assert wait.until(EC.text_to_be_present_in_element(
        (By.ID, "result"), f"You entered: {name}"
    ))


@pytest.mark.parametrize(("text", "expected"), [("25", "25"), ("abc", "")])
def test_number_input(driver, visit, text, expected):
    visit("/inputs")
    field = driver.find_element(By.CSS_SELECTOR, "input[type=number]")
    field.send_keys(text)
    assert field.get_property("value") == expected


def test_drag_and_drop(driver, visit, wait):
    visit("/drag_and_drop")
    source = driver.find_element(By.ID, "column-a")
    target = driver.find_element(By.ID, "column-b")
    # HTML5 dragover needs pointer movement while the button is held.
    (ActionChains(driver).move_to_element(source).click_and_hold()
     .move_by_offset(8, 0).move_to_element(target)
     .move_by_offset(8, 0).release().perform())
    assert wait.until(EC.text_to_be_present_in_element(
        (By.CSS_SELECTOR, "#column-a header"), "B"
    ))
    assert driver.find_element(By.CSS_SELECTOR, "#column-b header").text == "A"
