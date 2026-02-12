import time

from selenium import webdriver

#Chrome driver service Selenium 160->160 chrome driver
#service_obj = Service('chromedriver.exe')
#driver = webdriver.Chrome(service_obj)

driver = webdriver.Chrome()
driver.get('https://www.rahulshettyacademy.com')
driver.maximize_window()
print(driver.title)
print(driver.current_url)


