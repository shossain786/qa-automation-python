from selenium.webdriver.common.by import By

URL = "https://www.selenium.dev/selenium/web/web-form.html"


def test_page_title(driver):
    driver.get(URL)
    assert driver.title == "Web form"


def test_submit_form(driver):
    driver.get(URL)
    driver.find_element(By.ID, "my-text-id").send_keys("Selenium")
    driver.find_element(By.CSS_SELECTOR, "button").click()

    message = driver.find_element(By.ID, "message")
    assert message.text == "Received!"
