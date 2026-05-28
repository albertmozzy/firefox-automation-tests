import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverUtils


def test_invalid_email_format():
    # Initialize Firefox Browser
    service = Service(GeckoDriverUtils().install())
    driver = webdriver.Firefox(service=service)
    driver.maximize_window()
    driver.get("https://form.taxi/en/formtemplates/contact-form-html-template")

    # 1. Write "Albert" in the Name field
    name_input = driver.find_element(By.NAME, "Name")
    name_input.send_keys("Albert")

    # 2. Write "Test" in the Email Address field
    email_input = driver.find_element(By.NAME, "Email address")
    email_input.send_keys("Test")

    # 3. Press Submit to trigger the browser validation
    submit_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    submit_btn.click()

    # 4. Extract the message from the email field
    validation_message = email_input.get_attribute("validationMessage")

    # Match assertion
    expected_message = "Please include an '@' in the email address. 'Test' is missing an '@'."
    assert validation_message == expected_message, f"Expected '{expected_message}', but got '{validation_message}'"

    driver.quit()