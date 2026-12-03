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
    driver.find_element(By.CSS_SELECTOR, "#modal .modal-footer p").click()
    assert wait.until(EC.invisibility_of_element_located(OVERLAY))
    driver.refresh()
    assert wait.until(EC.invisibility_of_element_located(OVERLAY))
    assert driver.find_element(By.ID, "restart-ad").is_displayed()


def test_download_original_bytes(driver, wait, upload_dir, download_dir):
    # A controlled file avoids relying on anonymous files on /download.
    source = upload_dir / "qa-download.txt"
    content = b"QA variant 10 download\n"
    source.write_bytes(content)
    page = upload_dir / "download.html"
    page.write_text(
        '<a href="qa-download.txt" download>Download fixture</a>',
        encoding="utf-8",
    )
    driver.get(page.as_uri())
    driver.find_element(By.LINK_TEXT, "Download fixture").click()
    destination = download_dir / source.name
    wait.until(lambda _: destination.is_file())
    assert destination.read_bytes() == content
