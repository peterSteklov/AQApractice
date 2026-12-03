def test_training_stand_is_available(driver, visit):
    visit("/")
    assert "The Internet" in driver.title
