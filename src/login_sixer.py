import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from dotenv import load_dotenv
import time

# Load credentials from .env file
load_dotenv()
USERNAME = os.getenv("SIXER_USERNAME")
PASSWORD = os.getenv("SIXER_PASSWORD")

# Initialize the Chrome WebDriver
driver = webdriver.Chrome()

try:
    # Open the login page
    driver.get("https://sixer.bizom.in/users/login")
    time.sleep(2)  # Wait for the page to load

    # Find username and password fields and enter credentials
    username_field = driver.find_element(By.NAME, "data[User][username]")
    password_field = driver.find_element(By.NAME, "data[User][password]")

    username_field.send_keys(USERNAME)
    password_field.send_keys(PASSWORD)
    password_field.send_keys(Keys.RETURN)

    # Click on the main menu to navigate to Custom Reports sub menu
    main_menu = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//*[text()=' Main Menu']"))
    )
    main_menu.click()

    # Click on the Custom Reports submenu
    custom_reports = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//*[text()='Custom Reports']"))
    )
    custom_reports.click()

    # Click on the "5844. DATE WISE COLLECTION REPORT" link
    custom_reports = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//*[text()='5844. DATE WISE COLLECTION REPORT ']"))
    )
    custom_reports.click()
    
    # Click on the zone selection dropdown
    custom_reports = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//*[text()='5 selected ']"))
    )
    custom_reports.click()
    
    # Click to uncheck all zones
    custom_reports = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//*[text()='  Select all']"))
    )
    custom_reports.click()
    
    # Click to check only Colours zones
    custom_reports = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//*[text()=' Colours']"))
    )
    custom_reports.click()

    time.sleep(2)  # Wait to observe the result

    # Click on the Update button
    custom_reports = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="reportsUpdateButton"]'))
    )
    custom_reports.click()
    
    # Click on the options button
    custom_reports = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="option-dropdown"]'))
    )
    custom_reports.click()

    # Click on the Download button
    custom_reports = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//*[text()=' Download']"))
    )
    custom_reports.click()

    time.sleep(15)  # Wait to observe the result
finally:
    driver.quit()