from selenium import webdriver
import time
from selenium.webdriver.common.by import By


options = webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
driver = webdriver.Chrome(options=options)
driver.implicitly_wait(10)
driver.get("https://demo.automationtesting.in/Frames.html")
driver.maximize_window()

driver.switch_to.frame("singleframe")
driver.find_element(By.XPATH,'/html/body/section/div/div/div/input').send_keys("hi bro")
time.sleep(5)
