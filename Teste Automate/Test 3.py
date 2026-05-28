import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverUtils


def test_agree_checkbox():
    # Initialize Firefox Browser
    service = Service(GeckoDriverUtils().install())
    driver = webdriver.Firefox(service=service)
    driver.maximize_window()
    driver.get("https://form.taxi/en/formtemplates/contact-form-html-template")

    # 1. Find the checkbox element
    checkbox = driver.find_element(By.CSS_SELECTOR, "input[type='checkbox']")

    # 2. Check the box if it is not already checked
    if not checkbox.is_selected():
        checkbox.click()

    # 3. Assert that the checkbox state is true (checked)
    assert checkbox.is_selected() is True

    # Close the browser
    driver.quit()