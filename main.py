from selenium.webdriver import Chrome
from time import sleep
from selenium.webdriver.common.by import By

class Gender:
    MALE= 0
    FEMALE =1

DATA_EMAIL = "jakismail@spam.it"
DATA_GENDER = Gender.MALE
driver = Chrome()
driver.get("https://automationpractice.techwithjatin.com/")
# sleep()
driver.maximize_window()
sign_in_a = driver.find_element(By.PARTIAL_LINK_TEXT, "Sign in")
print(type(sign_in_a))

sign_in_a.click()

driver.find_element(By.ID, "email_create").send_keys(DATA_EMAIL )
driver.find_element(By.ID, "SubmitCreate").click()

driver.implicitly_wait(5)
if DATA_GENDER == Gender.FEMALE:
    driver.find_element(By.XPATH, "//label[@for='id_gender2']").click()
else:
    driver.find_element(By.XPATH, "//label[@for='id_gender1']").click()

sleep(5)
driver.quit()