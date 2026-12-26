import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/dynamic.html")

start = time.perf_counter()
driver.find_element(By.ID, "adder").click()
time.sleep(5)                                   # always waits the full 5 s
driver.find_element(By.ID, "box0")
print(f"time.sleep:   {time.perf_counter() - start:.1f} s")

start = time.perf_counter()
driver.find_element(By.ID, "adder").click()
WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.ID, "box1")))
print(f"WebDriverWait: {time.perf_counter() - start:.1f} s")   # stops as soon as it's there

driver.quit()
