from selenium import webdriver
from config import base_link2 as base 
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.select import Select
import time 

options = webdriver.ChromeOptions()
options.add_experimental_option("detach",True)

driver = webdriver.Chrome(options=options)
driver.implicitly_wait(20)
driver.get(base)
driver.maximize_window()
drop_down = driver.find_element(By.ID,"country")
li = Select (drop_down)

#bty visable text

li.select_by_visible_text("United States")


time.sleep(3)


colour = driver.find_element(By.ID,value="colors")
s1 = Select(colour)

s1.select_by_visible_text("Red")

s1.deselect_all()
