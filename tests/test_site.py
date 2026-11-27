import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

BASE_URL = os.environ.get("BASE_URL", "http://localhost")
ROLL = "129"
NAME = "SAIRA AHMED"

@pytest.fixture(scope="module")
def driver():
    opts = Options()
    opts.binary_location = "/usr/bin/chromium"
    for a in ["--headless=new", "--no-sandbox", "--disable-dev-shm-usage", "--window-size=1280,800"]:
        opts.add_argument(a)
    d = webdriver.Chrome(service=Service("/usr/bin/chromedriver"), options=opts)
    d.get(BASE_URL)
    yield d
    d.quit()

def test_title(driver):
    assert ROLL in driver.title

def test_heading(driver):
    heading = driver.find_element(By.ID, "heading").text
    assert NAME in heading and ROLL in heading

def test_button_click(driver):
    driver.find_element(By.ID, "btn").click()
    assert driver.find_element(By.ID, "msg").text == "Button clicked"

def test_text_input(driver):
    driver.find_element(By.ID, "textbox").send_keys("Hello CI")
    driver.find_element(By.ID, "submit-btn").click()
    assert driver.find_element(By.ID, "output").text == "You entered: Hello CI"
    driver.save_screenshot("screenshot.png")
