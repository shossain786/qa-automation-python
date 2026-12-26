"""Fixtures: a Chrome driver (no implicit wait) and an explicit wait tied to it."""
import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="run Chrome without a window")


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")
    d = webdriver.Chrome(options=options)
    # No implicitly_wait here: don't mix implicit and explicit waits.
    yield d
    d.quit()


@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, 5)
