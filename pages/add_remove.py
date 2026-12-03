from selenium.webdriver.common.by import By


class AddRemovePage:
    ADD = (By.CSS_SELECTOR, "button[onclick='addElement()']")
    DELETE = (By.CLASS_NAME, "added-manually")

    def __init__(self, driver, visit):
        self.driver = driver
        self.visit = visit

    def open(self):
        self.visit("/add_remove_elements/")
        return self

    def add(self, times=1):
        for _ in range(times):
            self.driver.find_element(*self.ADD).click()
        return self

    def delete_last(self):
        self.driver.find_elements(*self.DELETE)[-1].click()
        return self

    def count(self):
        return len(self.driver.find_elements(*self.DELETE))
