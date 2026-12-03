from decimal import Decimal

import pytest
import requests
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

LARGE_ROWS = (By.CSS_SELECTOR, "#large-table tbody tr")
DYNAMIC_ROWS = (
    By.CSS_SELECTOR, ".example #content > .row > .large-10"
)


def test_read_large_table(driver, visit):
    visit("/large")
    rows = driver.find_elements(*LARGE_ROWS)
    assert len(rows) == 50
    assert rows[0].find_elements(By.TAG_NAME, "td")[0].text == "1.1"


def test_calculate_large_table_column(driver, visit):
    visit("/large")
    values = [
        Decimal(cell.text) for cell in driver.find_elements(
            By.CSS_SELECTOR, "#large-table tbody td:first-child"
        )
    ]
    assert len(values) == 50
    assert sum(values) == Decimal("1280")
    assert max(values) == Decimal("50.1")


def test_sort_by_last_name(driver, visit):
    visit("/tables")
    cells = (By.CSS_SELECTOR, "#table1 tbody td:first-child")
    before = [cell.text for cell in driver.find_elements(*cells)]
    driver.find_element(By.CSS_SELECTOR, "#table1 th:first-child").click()
    after = [cell.text for cell in driver.find_elements(*cells)]
    assert after != before
    assert after == sorted(before)


def test_dynamic_content_structure(driver, visit):
    visit("/dynamic_content")
    for refresh in (False, True):
        if refresh:
            driver.refresh()
        rows = driver.find_elements(*DYNAMIC_ROWS)
        pictures = driver.find_elements(
            By.CSS_SELECTOR, ".example #content > .row > .large-2 img"
        )
        assert len(rows) == len(pictures) == 3
        assert all(row.text.strip() for row in rows)


def test_broken_images_in_browser_and_http(driver, visit, wait):
    visit("/broken_images")
    locator = (By.CSS_SELECTOR, ".example img")
    images = driver.find_elements(*locator)
    assert len(images) == 3
    wait.until(lambda _: all(img.get_property("complete") for img in images))
    loaded = [img.get_property("naturalWidth") > 0 for img in images]
    with requests.Session() as session:
        by_http = [
            session.get(img.get_property("src"), timeout=10).ok
            for img in images
        ]
    assert loaded == by_http == [False, False, True]


def test_stale_reference_and_recovery(driver, visit, wait):
    visit("/large")
    locator = (By.CSS_SELECTOR, "#large-table tbody td")
    old = driver.find_element(*locator)
    driver.refresh()
    assert wait.until(EC.staleness_of(old))
    with pytest.raises(StaleElementReferenceException):
        _ = old.text
    assert wait.until(EC.visibility_of_element_located(locator)).text == "1.1"
