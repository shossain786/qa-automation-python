from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/dynamic.html")

driver.find_element(By.ID, "adder").click()    # the box appears 1 second later
box = driver.find_element(By.ID, "box0")       # ...but we look right away
print("Found the box!")

driver.quit()
