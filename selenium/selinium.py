from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.window import WindowTypes
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time
from datetime import datetime, timedelta   
from selenium.webdriver.common.keys import Keys 

# Initialize Edge browser (Selenium Manager will handle the WebDriver)
driver = webdriver.Edge()

# Open your web app
driver.get("https://vodafonevcoe.cloud.witbe.net/smartgate/d/QacOvereSVz/service-overview-table?orgId=1")

wait = WebDriverWait(driver, 300)
print("Edge browser opened successfully.")
login_button = driver.find_element(By.XPATH, "/html/body/grafana-app/div/div/react-container/div/div[2]/div[1]/a")  # Example XPath
login_button.click()


def settime_date():
    day = int(2)#(input("enter the number of days:  ")
    current_date = datetime.now().strftime('%y-%m-%d')
    set_req_date = (datetime.now() - timedelta(days=day)).strftime('%y-%m-%d')
    time.sleep(10)
    set_date = driver.find_element(By.XPATH,
                                   "/html/body/grafana-app/div/div/react-container/div/div[2]/div/div[1]/div[5]/div/div[1]/button[2]/div/span/span[1]")
    set_date.click()
    enter_date = driver.find_element(By.XPATH,
                                     "/html/body/grafana-app/div/div/react-container/div/div[2]/div/div[1]/div[5]/div/div[1]/div/div/div[1]/div[1]/div[1]/div[2]/div[2]")
    enter_date.click()
    ActionChains(driver).key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
    ActionChains(driver).send_keys(set_req_date, "12:00:00").perform()
    enter_date1 = driver.find_element(By.XPATH,
                                      "/html/body/grafana-app/div/div/react-container/div/div[2]/div/div[1]/div[5]/div/div[1]/div/div/div[1]/div[1]/div[1]/div[3]/div[2]")
    enter_date1.click()
    ActionChains(driver).key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
    ActionChains(driver).send_keys(current_date, "12:00:00").perform()
    apply_date1 = driver.find_element(By.XPATH,
                                      "/html/body/grafana-app/div/div/react-container/div/div[2]/div/div[1]/div[5]/div/div[1]/div/div/div[1]/div[1]/div[1]/button")
    apply_date1.click()


def category():
    clk_category = driver.find_element(By.XPATH,"/html/body/grafana-app/div/div/react-container/div/div[2]/div/div[2]/div[5]/div[1]/div/div/a/span")
    clk_category.click()
    select_category = driver.find_element(By.XPATH,"/html/body/grafana-app/div/div/react-container/div/div[2]/div/div[2]/div[4]/div[1]/div/div/div/div/div/div/a[4]")
    select_category.click()
    print("category selected")


def platform():
    clk_platform = driver.find_element(By.XPATH,"/html/body/grafana-app/div/div/react-container/div/div[2]/div/div[2]/div[4]/div[2]/div/div/a/span")
    clk_platform.click()
    select_platform = driver.find_element(By.XPATH,"/html/body/grafana-app/div/div/react-container/div/div[2]/div/div[2]/div[4]/div[2]/div/div/div/div/div/div/a[7]")
    select_platform.click()
    print("platform selected")

def release():
    clk_release = driver.find_element(By.XPATH,
                                       "/html/body/grafana-app/div/div/react-container/div/div[2]/div/div[2]/div[4]/div[4]/div/div/a/span")
    clk_release.click()
    select_release = driver.find_element(By.XPATH,
                                          "/html/body/grafana-app/div/div/react-container/div/div[2]/div/div[2]/div[4]/div[4]/div/div/div/div/div/div/a[9]")
    select_release.click()
    print("release selected")

def env_ver():
    clk_env_ver = driver.find_element(By.XPATH,
                                       "/html/body/grafana-app/div/div/react-container/div/div[2]/div/div[2]/div[4]/div[6]/div/div/a/span")
    clk_env_ver.click()
    select_env_ver = driver.find_element(By.XPATH,
                                          "/html/body/grafana-app/div/div/react-container/div/div[2]/div/div[2]/div[4]/div[6]/div/div/div/div/div/div/a[6]")
    select_env_ver.click()
    ActionChains(driver).key_down(Keys.ENTER).key_up(Keys.ENTER).perform()
    print("environment selected")

def reorder_service():
    service_list = driver.find_elements(By.XPATH,
                                        "/html/body/grafana-app/div/div/react-container/div/div[3]/div/div[1]/div[9]/div/div[1]/div/div[2]/div[2]/div/div[1]/div/div[1]/div/div[6]/div[1]/div[2]")
    service_list.click()

def select_log():
    full_availability = driver.find_element(By.XPATH,"/html/body/grafana-app/div/div/react-container/div/div[3]/div/div[1]/div[9]/div/div[1]/div/div[2]/div[2]/div/div[1]/div/div[2]/div/div[18]/div[2]/div/div/div[1]/div/span[1]")
    print(full_availability)


def login():
    print("pausing for 2 mins for login")
    ActionChains(driver).send_keys("dinu.d@vodafone.com").perform()
    login_button_gmail = driver.find_element(By.XPATH, "/html/body/div/div[2]/div[2]/div/div[1]/div[1]/form/div[4]/input[2]")
    login_button_gmail.click()
    time.sleep(30)
    ActionChains(driver).send_keys("Panackal@34071234567").perform()
    vodafone_login = driver.find_element(By.XPATH, "/html/body/div/form[1]/div/div/div[2]/div[1]/div/div/div/div/div/div[3]/div/div[2]/div/div[5]/div/div/div/div/input")
    vodafone_login.click()
    time.sleep(20)
    vodafone_login_yes = driver.find_element(By.XPATH, "/html/body/div/form/div/div/div[2]/div[1]/div/div/div/div/div/div[3]/div/div[2]/div/div[3]/div[2]/div/div/div[2]/input")
    vodafone_login_yes.click()
    print("continuing the script")
    # navigation till dashboard
    # Example: wait for a KPI element
    #ActionChains(driver).key_down(Keys.CONTROL).qa_button.click().key_up(Keys.CONTROL).Perform()

def scroll_down_to_service():
    iframe = driver.find_element(By.XPATH, "/html/body/grafana-app/div/div/react-container/div/div[3]/div/div[1]/div[9]/div/div[1]/div/div[2]/div[2]/div/div[1]/div/div[1]")
    ActionChains(driver).scroll_to_element(iframe).perform()

login()
time.sleep(20)
category()
time.sleep(20)
platform()
time.sleep(20)
release()
time.sleep(20)
env_ver()
time.sleep(20)
settime_date()
time.sleep(20)
scroll_down_to_service()
time.sleep(20)
reorder_service()
time.sleep(20)
select_log()
time.sleep(20)
print("done")



# You can continue with your navigation, date/time setting, etc.
# driver.quit()  # Close browser when done
