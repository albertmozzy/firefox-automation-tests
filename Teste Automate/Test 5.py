import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverUtils
import time


def test_refresh_clears_fields():
    # Initialize Firefox Browser
    service = Service(GeckoDriverUtils().install())
    driver = webdriver.Firefox(service=service)
    driver.maximize_window()
    driver.get("https://form.taxi/en/formtemplates/contact-form-html-template")

    # Locate fields
    name_input = driver.find_element(By.NAME, "Name")
    email_input = driver.find_element(By.NAME, "Email address")
    checkbox = driver.find_element(By.CSS_SELECTOR, "input[type='checkbox']")

    # Populating fields
    name_input.send_keys("Albert")
    email_input.send_keys("test@example.com")
    if not checkbox.is_selected():
        checkbox.click()

    # Refresh the page
    driver.refresh()
    time.sleep(1.5)  # Safe buffer for form reload

    # Re-locate elements to prevent StaleElementReferenceException
    name_input = driver.find_element(By.NAME, "Name")
    email_input = driver.find_element(By.NAME, "Email address")
    checkbox = driver.find_element(By.CSS_SELECTOR, "input[type='checkbox']")

    # Assert all elements cleared successfully
    assert name_input.get_attribute("value") == ""
    assert email_input.get_attribute("value") == ""
    assert checkbox.is_selected() is False

    driver.quit()