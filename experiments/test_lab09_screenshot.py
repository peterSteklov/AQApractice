"""Run separately to demonstrate screenshots on a failing Selene assertion."""

from selene import have


def test_intentionally_wrong_heading(selene_browser):
    selene_browser.open("/login")
    selene_browser.element(".example h2").should(
        have.exact_text("Intentionally incorrect heading")
    )
