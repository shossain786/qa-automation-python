from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(2)
driver.get("https://www.selenium.dev/selenium/web/web-form.html")
print(driver.title)

text_box = driver.find_element(By.ID, "my-text-id")
text_box.send_keys("Selenium")
driver.find_element(By.CSS_SELECTOR, "button").click()

message = driver.find_element(By.ID, "message")
print(message.text)

driver.quit()
