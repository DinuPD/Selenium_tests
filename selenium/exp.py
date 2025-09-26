from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

# Start browser
driver = webdriver.Chrome()
driver.get("https://YOUR-WEBSITE.com")

time.sleep(5)  # wait for video to load

# Locate seek bar (replace XPath with your actual seek bar path)
seek_bar = driver.find_element(By.XPATH, "/html/body/div[1]/div[2]/div[1]/div[3]")

# Create ActionChains object
actions = ActionChains(driver)

# Get size of seek bar
bar_width = seek_bar.size['width']

# Example: move to 10 seconds (say total video is 100 sec → 10/100 = 0.1)
percentage = 0.1
move_x = int(bar_width * percentage)

# Click and drag
actions.click_and_hold(seek_bar).move_by_offset(move_x, 0).release().perform()

print("✅ Seek bar moved to ~10 seconds")

time.sleep(5)
driver.quit()
