from selenium import webdriver
from selenium.webdriver.common.by import By 
from config import base_link2 as base 
import time

options = webdriver.ChromeOptions()
options.add_experimental_option("detach",True)

driver = webdriver.Chrome(options=options)
driver.implicitly_wait(10)

driver.get(base)
driver.maximize_window()

check_box = driver.find_elements(By.XPATH,'//input[contains(@id,"day")]')

for ele in check_box:
    id  = ele.get_attribute("id")
    if id == "Sanday":
        ele.click()

time.sleep(5)
driver.close()


