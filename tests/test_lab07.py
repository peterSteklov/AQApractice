from time import monotonic
from uuid import uuid4

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

OVERLAY = (By.CSS_SELECTOR, "#modal .modal")
ALLOWED = {
    "Action successful",
    "Action unsuccessful, please try again",
    "Action unsuccesful, please try again",
    "Action unsuccessful",
}


@pytest.mark.parametrize("suffix", [".txt", ".csv"])
def test_upload_generated_file(driver, visit, wait, upload_dir, suffix):
    path = upload_dir / f"qa-variant10-{uuid4().hex}{suffix}"
    path.write_text("variant,10\n", encoding="utf-8")
    visit("/upload")
    driver.find_element(By.ID, "file-upload").send_keys(str(path))
    driver.find_element(By.ID, "file-submit").click()
    heading = (By.CSS_SELECTOR, ".example h3")
    assert wait.until(EC.text_to_be_present_in_element(
        heading, "File Uploaded!"
    ))
    assert driver.find_element(By.ID, "uploaded-files").text == path.name


def test_notification_outcomes(driver, visit, wait):
    visit("/notification_message")
    seen = set()
    for _ in range(16):
        driver.find_element(By.LINK_TEXT, "Click here").click()
        flash = wait.until(EC.visibility_of_element_located((By.ID, "flash")))
        message = flash.text.splitlines()[0].strip()
        print(message)
        assert message in ALLOWED
        seen.add("success" if message == "Action successful" else "retry")
        if len(seen) == 2:
            break
    print("Distinct outcomes:", sorted(seen))
    # Randomness is bounded for observation, not used as a flaky pass gate.
    assert seen


def test_close_overlay_and_refresh(driver, visit, wait):
    visit("/entry_ad")
    wait.until(EC.visibility_of_element_located(OVERLAY))
    close = (By.CSS_SELECTOR, "#modal .modal-footer p")
    wait.until(EC.element_to_be_clickable(close)).click()
    assert wait.until(EC.invisibility_of_element_located(OVERLAY))
    # The site persists the dismissal through a jQuery POST.
    wait.until(lambda d: d.execute_script("return jQuery.active === 0"))
    driver.refresh()
    wait.until(lambda d: d.execute_script(
        "return document.readyState === 'complete'"
    ))
    started = monotonic()

    def remains_hidden(browser):
        assert EC.invisibility_of_element_located(OVERLAY)(browser)
        return monotonic() - started >= 1

    assert wait.until(remains_hidden)
    assert driver.find_element(By.ID, "restart-ad").is_displayed()


def test_download_original_bytes(driver, visit, wait, upload_dir,
                                 download_dir):
    source = upload_dir / f"qa-download-{uuid4().hex}.txt"
    content = b"QA variant 10 download\n"
    source.write_bytes(content)
    # Download only the demo file uploaded by this test.
    visit("/upload")
    driver.find_element(By.ID, "file-upload").send_keys(str(source))
    driver.find_element(By.ID, "file-submit").click()
    assert wait.until(EC.text_to_be_present_in_element(
        (By.ID, "uploaded-files"), source.name
    ))
    visit("/download")
    wait.until(EC.element_to_be_clickable(
        (By.LINK_TEXT, source.name)
    )).click()
    destination = download_dir / source.name
    wait.until(lambda _: destination.is_file())
    assert destination.read_bytes() == content
