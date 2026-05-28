import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverUtils


def test_submit_without_data():
    # Initialize Firefox Browser
    service = Service(GeckoDriverUtils().install())
    driver = webdriver.Firefox(service=service)
    driver.maximize_window()
    driver.get("https://form.taxi/en/formtemplates/contact-form-html-template")

    # 1. Click on the Submit button without filling in any data
    submit_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    submit_btn.click()

    # 2. Locate the Name field where the browser validation error appears
    name_input = driver.find_element(By.NAME, "Name")
    validation_message = name_input.get_attribute("validationMessage")

    # 3. Match assertion based on the error message
    expected_message = "Please fill out this field."
    assert validation_message == expected_message, f"Expected '{expected_message}', but got '{validation_message}'"

    print(f"Success! Firefox blocked submission with the exact message: {validation_message}")

    # Close the browser
    driver.quit()