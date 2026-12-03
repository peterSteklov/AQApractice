"""Optional probe for editing on the public TinyMCE page."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_type_inside_editor_frame(driver, visit, wait):
    visit("/iframe")
    wait.until(EC.frame_to_be_available_and_switch_to_it(
        (By.CSS_SELECTOR, ".tox-edit-area iframe")
    ))
    try:
        editor = wait.until(EC.element_to_be_clickable((By.ID, "tinymce")))
        assert editor.get_property("isContentEditable")
        editor.send_keys("Variant 10 editor input")
        assert "Variant 10 editor input" in editor.text
    finally:
        driver.switch_to.default_content()
    heading = driver.find_element(By.CSS_SELECTOR, ".example h3")
    assert "TinyMCE" in heading.text
