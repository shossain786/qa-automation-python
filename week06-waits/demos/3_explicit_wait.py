from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/dynamic.html")
wait = WebDriverWait(driver, 5)    # wait up to 5 s, checking every 0.5 s

driver.find_element(By.ID, "adder").click()
box = wait.until(EC.presence_of_element_located((By.ID, "box0")))
print("Found the box!")

driver.find_element(By.ID, "reveal").click()
field = wait.until(EC.visibility_of_element_located((By.ID, "revealed")))
assert field.is_displayed(), "The new input is not visible!"
print("The field is visible!")

driver.quit()
