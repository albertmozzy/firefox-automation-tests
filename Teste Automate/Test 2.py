import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverUtils


def test_populate_name_field():
    # Initialize Firefox Browser
    service = Service(GeckoDriverUtils().install())
    driver = webdriver.Firefox(service=service)
    driver.maximize_window()
    driver.get("https://form.taxi/en/formtemplates/contact-form-html-template")

    # 1. Focus the Name field
    name_input = driver.find_element(By.NAME, "Name")

    # 2. Write "Albert" in the field
    name_input.send_keys("Albert")

    # 3. Assert that the field value matches the entered text
    assert name_input.get_attribute("value") == "Albert"

    # Close the browser
    driver.quit()