"""Show the effect of the same fixed delay on fast and slow DOM updates."""

from time import sleep

import pytest
from selenium.webdriver.common.by import By


@pytest.mark.parametrize("milliseconds", [300, 5500], ids=["fast", "slow"])
def test_fixed_sleep_depends_on_response_time(driver, tmp_path, milliseconds):
    page = tmp_path / "delay.html"
    page.write_text(
        '<button id="start">Start</button><script>'
        'document.querySelector("#start").onclick = () => setTimeout(() => {'
        'document.body.insertAdjacentHTML("beforeend", '
        "'<h4 id=finish>Hello World!</h4>');"
        f'}}, {milliseconds});</script>',
        encoding="utf-8",
    )
    driver.get(page.as_uri())
    driver.find_element(By.ID, "start").click()
    sleep(3)
    assert driver.find_element(By.ID, "finish").text == "Hello World!"
