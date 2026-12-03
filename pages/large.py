from selenium.webdriver.common.by import By


class LargePage:
    LABEL = "50.3"
    LOCATORS = {
        "XPath by text": (By.XPATH,
                          "//div[@id='siblings']//div[normalize-space(.)="
                          "'50.3']"),
        "CSS by ID attribute": (By.CSS_SELECTOR, "[id='sibling-50.3']"),
        "ID": (By.ID, "sibling-50.3"),
    }

    def __init__(self, driver, visit):
        self.driver = driver
        self.visit = visit

    def open(self):
        self.visit("/large")
        return self

    def locate(self, strategy):
        return self.driver.find_element(*self.LOCATORS[strategy])
