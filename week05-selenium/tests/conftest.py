"""The driver fixture opens Chrome before each test and closes it after."""
import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="run Chrome without a window")


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")
    d = webdriver.Chrome(options=options)
    d.implicitly_wait(2)  # wait up to 2 s for an element to appear
    yield d          # the test runs here
    d.quit()         # teardown: closes the browser, even if the test fails
