from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

DYNAMIC = "https://www.selenium.dev/selenium/web/dynamic.html"
WEB_FORM = "https://www.selenium.dev/selenium/web/web-form.html"


def test_box_appears(driver, wait):
    driver.get(DYNAMIC)
    driver.find_element(By.ID, "adder").click()

    box = wait.until(EC.presence_of_element_located((By.ID, "box0")))
    assert box.get_attribute("class") == "redbox"


def test_type_into_revealed_input(driver, wait):
    driver.get(DYNAMIC)
    driver.find_element(By.ID, "reveal").click()

    field = wait.until(EC.visibility_of_element_located((By.ID, "revealed")))
    field.send_keys("Hello")
    assert field.get_attribute("value") == "Hello"


def test_submit_form(driver, wait):
    """Last week's flaky test, fixed with an explicit wait."""
    driver.get(WEB_FORM)
    driver.find_element(By.ID, "my-text-id").send_keys("Selenium")
    driver.find_element(By.CSS_SELECTOR, "button").click()

    message = wait.until(EC.visibility_of_element_located((By.ID, "message")))
    assert message.text == "Received!"
