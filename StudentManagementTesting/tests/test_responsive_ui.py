
from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest


@pytest.mark.parametrize(
    "width,height",
    [
        (1920, 1080),
        (1366, 768),
        (768, 1024),
        (375, 812)
    ]
)
def test_responsive_login_ui(width, height):
    driver = webdriver.Chrome()

    try:
        driver.set_window_size(width, height)
        driver.get("http://127.0.0.1:5000/login")

        username = driver.find_element(By.NAME, "username")
        password = driver.find_element(By.NAME, "password")
        button = driver.find_element(By.TAG_NAME, "button")

        assert username.is_displayed()
        assert password.is_displayed()
        assert button.is_displayed()

    finally:
        driver.quit()
