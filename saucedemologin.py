import time
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://sauce-demo.myshopify.com/account/login")

wait = WebDriverWait(driver, 10)
Login =wait.until(EC.visibility_of_element_located((By.XPATH, "//div[@class='seven columns offset-by-one desktop']//a[@id='customer_login_link']"))).click()


wait = WebDriverWait(driver, 10)
Email=wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@id='customer_email']")))
Email.send_keys("parasgiri660@gmail.com")

wait= WebDriverWait(driver,10)
Password=wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@id='customer_password']")))
Password.send_keys("Giribhai@123")

wait = WebDriverWait(driver, 10)
Signin= wait.until(EC.element_to_be_clickable((By.XPATH,"//input[@value='Sign In']")))
Signin.click()
time.sleep(10)


# wait=WebDriverWait(driver,10)
# Error=wait.until( EC.visibility_of_element_located((By.XPATH, "//li[normalize-space()='Incorrect email or password.']"))
# )

driver.quit()
