import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.get('https://www.rahulshettyacademy.com/angularpractice')
driver.maximize_window()

#ID, Xpath, CSSSelector, Classname, name, LinkText
driver.find_element(By.NAME, 'email').send_keys('hello@hotmail.com')
driver.find_element(By.ID, 'exampleInputPassword1').send_keys('123456')
driver.find_element(By.ID, 'exampleCheck1').click()

#Xpath - //tagname[@attribute= 'value'] -> //input[@type='submit'] (boton submit)
#CSS - tagname[attribute='value' -> input[name='name'] (campo Name). ID, .classname

driver.find_element(By.CSS_SELECTOR, "input[name='name']").send_keys("Rahul")
driver.find_element(By.CSS_SELECTOR, "#inlineRadio1").click()


#StaticDropdown
dropdown = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))
dropdown.select_by_visible_text("Female")
#dropdown.select_by_index(1)



driver.find_element(By.XPATH, "(//input[@type='text'])[3]").send_keys("Hello Again")
driver.find_element(By.XPATH, "(//input[@type='text'])[3]").clear()

driver.find_element(By.XPATH, "//input[@type='submit']").click()

#Se toma el valor de la alerta "Success! The Form has been submitted successfully!."
message = driver.find_element(By.CLASS_NAME, "alert-success").text
#se imprime el mensaje
print(message)
#Se compara que el mensaje contenga el valor "Success"
assert "Success" in message


time.sleep(10)