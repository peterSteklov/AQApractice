from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from settings import TIMEOUT


class LoginPage:
    USER = (By.ID, "username")
    PASSWORD = (By.NAME, "password")
    SUBMIT = (By.CSS_SELECTOR, "#login button")
    FLASH = (By.ID, "flash")

    def __init__(self, driver, visit):
        self.driver = driver
        self.visit = visit

    def open(self):
        self.visit("/login")
        return self

    def fill(self, user, password):
        self.driver.find_element(*self.USER).send_keys(user)
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        return self

    def submit(self):
        self.driver.find_element(*self.SUBMIT).click()
        WebDriverWait(self.driver, TIMEOUT).until(
            EC.visibility_of_element_located(self.FLASH)
        )
        if self.driver.current_url.endswith("/secure"):
            return SecurePage(self.driver, self.visit)
        return self

    def message(self):
        return self.driver.find_element(*self.FLASH).text


class SecurePage:
    LOGOUT = (By.CSS_SELECTOR, "a[href='/logout']")
    FLASH = (By.ID, "flash")

    def __init__(self, driver, visit):
        self.driver = driver
        self.visit = visit

    def message(self):
        return self.driver.find_element(*self.FLASH).text

    def logout(self):
        self.driver.find_element(*self.LOGOUT).click()
        return LoginPage(self.driver, self.visit)
