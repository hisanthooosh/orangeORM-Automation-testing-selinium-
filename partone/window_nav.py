from selenium import webdriver
from config import testing 
import time 

options = webdriver.ChromeOptions()
options.add_experimental_option("detach",True)

driver = webdriver.Chrome(options=options)
driver.get(testing)
driver.maximize_window()
time.sleep(3)
driver.minimize_window()
time.sleep(3)