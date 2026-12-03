from selene import be, have


class SeleneLogin:
    def __init__(self, browser):
        self.browser = browser

    def submit(self, user, password):
        self.browser.open("/login")
        if user:
            self.browser.element("#username").type(user)
        if password:
            self.browser.element("#password").type(password)
        self.browser.element("#login button").click()
        return self

    @property
    def flash(self):
        return self.browser.element("#flash")


class SeleneElements:
    def __init__(self, browser):
        self.browser = browser

    def add(self, count):
        self.browser.open("/add_remove_elements/")
        for _ in range(count):
            self.browser.element("button[onclick='addElement()']").click()
        return self

    @property
    def items(self):
        return self.browser.all(".added-manually")

    def delete_last(self):
        self.items[-1].click()
        return self


def expect_dynamic_greeting(browser, example):
    browser.open(f"/dynamic_loading/{example}")
    browser.element("#start button").click()
    return browser.element("#finish h4").should(
        be.visible
    ).should(have.exact_text("Hello World!"))
