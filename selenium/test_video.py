from selenium.webdriver.common import keys
from selenium.webdriver.support.ui import WebDriverWait
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains

# Initialize Edge browser (Selenium Manager will handle the WebDriver)
driver = webdriver.Edge()

# Open your web app
driver.get("https://vodafonevcoe.cloud.witbe.net/smartgate/d/sceQAg68k/scenario-logs?orgId=1&var-measureRunUuid=dbcd37cf-5fe6-4276-72f7-076b51fa03b1&var-maestroUuid=06af0c4d-eae6-4f49-ab72-8d50b134bd18&var-platform=AVSB&var-releaseVersion=R52.1&var-service=Pause_Resume&var-experience=Player&var-resourceVersionType=production&var-startTs=1758797288000&var-stopTs=1758797288000&dateBeg=1758738600000&dateEnd=1758798158288&from=1758793688622&to=1758800888622&playerTs=1758797288000&from-dash=QacOvereSVz")

wait = WebDriverWait(driver, 300)
print("Edge browser opened successfully.")
login_button = driver.find_element(By.XPATH, "/html/body/grafana-app/div/div/react-container/div/div[2]/div[1]/a")  # Example XPath
login_button.click()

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
def go_to_end():
    ActionChains(driver).key_down(Keys.CONTROL).key_down(Keys.END).key_up(Keys.END).key_up(Keys.CONTROL).perform()

def click_kpi():
    error_kpi = driver.find_element(By.XPATH, "/html/body/grafana-app/div/div/react-container/div/div[3]/div/div[1]/div[4]/div/div[1]/div/div[2]/div/div/div[2]/div/span")
    error_kpi.click()

def seek_video():
    seek_bar = driver.find_element(By.XPATH, "/html/body/grafana-app/div/div/react-container/div/div[3]/div/div[1]/div[5]/div/div[1]/div/div[2]/div/div/div/div/div[2]/input")
    bar_width = seek_bar.size['width']
    # Example: move to 10 seconds (say total video is 100 sec → 10/100 = 0.1)
    percentage = 0.1
    move_x = int(bar_width * percentage)
    ActionChains(driver).click_and_hold(seek_bar).move_by_offset(move_x, 0).release().perform()
    print("✅ Seek bar moved to ~10 seconds")


login()
time.sleep(30)
go_to_end()
time.sleep(10)
seek_video()
time.sleep(30)


print("done")



# You can continue with your navigation, date/time setting, etc.
# driver.quit()  # Close browser when done
