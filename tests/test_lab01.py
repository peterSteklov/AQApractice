import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture(autouse=True)
def implicit_wait(driver):
    driver.implicitly_wait(5)


@pytest.fixture
def login(driver, visit, wait):
    visit("/login")

    def submit(username, password):
        driver.find_element(By.ID, "username").send_keys(username)
        driver.find_element(By.NAME, "password").send_keys(password)
        # The submit button belongs to the login form.
        driver.find_element(By.CSS_SELECTOR, "#login button").click()
        wait.until(EC.visibility_of_element_located((By.ID, "flash")))

    return submit


def test_valid_login(driver, login):
    login("tomsmith", "SuperSecretPassword!")
    assert driver.current_url.endswith("/secure")


def test_wrong_password(driver, login):
    login("tomsmith", "bad-password")
    assert "Your password is invalid!" in driver.find_element(
        By.CLASS_NAME, "flash"
    ).text


def test_empty_login(driver, login):
    login("", "")
    assert "Your username is invalid!" in driver.find_element(
        By.ID, "flash"
    ).text


def test_logout(driver, login, wait):
    login("tomsmith", "SuperSecretPassword!")
    driver.find_element(By.PARTIAL_LINK_TEXT, "Logout").click()
    assert wait.until(EC.url_matches(r"/login$"))


@pytest.mark.parametrize("index", [0, 1], ids=["first", "second"])
def test_checkbox_can_be_selected_and_cleared(driver, visit, index):
    visit("/checkboxes")
    checkbox = driver.find_elements(By.TAG_NAME, "input")[index]
    if checkbox.is_selected():
        checkbox.click()
    checkbox.click()
    assert checkbox.is_selected()
    checkbox.click()
    assert not checkbox.is_selected()


def test_add_element(driver, visit):
    visit("/add_remove_elements/")
    driver.find_element(By.XPATH, "//button[normalize-space()='Add Element']"
                        ).click()
    assert driver.find_element(By.CLASS_NAME, "added-manually").is_displayed()


def test_delete_element(driver, visit):
    visit("/add_remove_elements/")
    # Initially the page has only the Add Element button.
    driver.find_element(By.TAG_NAME, "button").click()
    driver.find_element(By.CLASS_NAME, "added-manually").click()
    assert driver.find_element(By.ID, "elements").text == ""


def test_added_element_count(driver, visit):
    visit("/add_remove_elements/")
    add = driver.find_element(
        By.CSS_SELECTOR, "button[onclick='addElement()']"
    )
    for _ in range(3):
        add.click()
    assert len(driver.find_elements(By.CLASS_NAME, "added-manually")) == 3
