from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(2)    # every find_element waits up to 2 s
driver.get("https://www.selenium.dev/selenium/web/dynamic.html")

driver.find_element(By.ID, "adder").click()
box = driver.find_element(By.ID, "box0")
print("Found the box!")

driver.find_element(By.ID, "reveal").click()   # the input becomes visible 1 second later
field = driver.find_element(By.ID, "revealed")  # found instantly: it's in the page, just hidden
assert field.is_displayed(), "The new input is not visible!"
print("The field is visible!")

driver.quit()
