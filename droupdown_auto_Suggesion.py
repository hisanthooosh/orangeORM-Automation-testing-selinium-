from selenium import webdriver
from selenium.webdriver.common.by import By
import time 

options = webdriver.ChromeOptions()
options.add_experimental_option("detach",True)

driver = webdriver.Chrome(options=options)
driver.implicitly_wait(20)
driver.get("https://google.com")
driver.find_element(By.XPATH,'//textarea[@id="ti6dpd"]').send_keys("selenium")
li=driver.find_elements(By.XPATH,'//ul[@role="listbox"]')
for lis in li :
    if lis == "selenium rich foods":
        lis.click()
time.sleep(5)