from selenium import webdriver
from config import testing 
from selenium.webdriver.common.by import By 
import time

options = webdriver.ChromeOptions()
options.add_experimental_option("detach",True)


driver = webdriver.Chrome(options=options)
driver.implicitly_wait(10)
driver.get(testing)
driver.maximize_window()

driver.find_element(By.XPATH,'//*[@id="PageList2"]/div/ul/li[4]/a').click()
time.sleep(3)
driver.back()
time.sleep(3)
driver.forward()
time.sleep(3)
driver.refresh()
driver.close()