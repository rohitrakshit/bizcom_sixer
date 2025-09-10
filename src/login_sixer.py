import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from dotenv import load_dotenv
import time
import json
import glob
import pandas as pd
import uuid

# Load credentials from .env file
load_dotenv()
WEBPROTOCOL = os.getenv("WEB_PROTOCOL")
HOSTNAME = os.getenv("HOST_NAME")
USERNAME = os.getenv("SIXER_USERNAME")
PASSWORD = os.getenv("SIXER_PASSWORD")
DOWNLOAD_DIR = os.getenv("DOWNLOAD_DIR", os.path.expanduser("~/Downloads"))

# Initialize the Chrome WebDriver
driver = webdriver.Chrome()
execution_id = str(uuid.uuid4())[:32]

def login_to_sixer():
    # Open the login page
    driver.get(f"{WEBPROTOCOL}://sixer.{HOSTNAME}/users/login")
    time.sleep(2)  # Wait for the page to load

    # Find username and password fields and enter credentials
    username_field = driver.find_element(By.NAME, "data[User][username]")
    password_field = driver.find_element(By.NAME, "data[User][password]")

    username_field.send_keys(USERNAME)
    password_field.send_keys(PASSWORD)
    password_field.send_keys(Keys.RETURN)
    time.sleep(2)  # Wait for login to complete

def open_reports_page():
    # Directly open the reports page
    driver.get(f"{WEBPROTOCOL}://reports.{HOSTNAME}/reports/index")
    time.sleep(2)

def select_zone():
    # Click on the zone selection dropdown
    zone_dropdown = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="zonesdiv"]/div/button'))
    )
    zone_dropdown.click()
    
    # Click to uncheck all zones
    select_all = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//*[text()='  Select all']"))
    )
    select_all.click()
    
    # Click to check only Colours zones
    colours_zone = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//*[text()=' Colours']"))
    )
    colours_zone.click()

    time.sleep(2)  # Wait to observe the result

def download_report():
    # Click on the Update button
    update_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="reportsUpdateButton"]'))
    )
    update_button.click()
    
    # Click on the options button
    options_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="option-dropdown"]'))
    )
    options_button.click()

    # Click on the Download button
    download_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//*[text()=' Download']"))
    )
    download_button.click()
    before = set(glob.glob(os.path.join(DOWNLOAD_DIR, "*.csv")))
    time.sleep(15)  # Wait for file to appear
    after = set(glob.glob(os.path.join(DOWNLOAD_DIR, "*.csv")))
    new_files = list(after - before)
    if new_files:
        downloaded_file = new_files[0]
        new_name = os.path.join(DOWNLOAD_DIR, f"{execution_id}_{os.path.basename(downloaded_file)}")
        os.rename(downloaded_file, new_name)

    time.sleep(5)  # Wait to observe the result

try:
    login_to_sixer()

    open_reports_page()
    report_link = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, f"//*[text()='3332. Non Productive Outlets report (last 90 days) ']"))
    )
    report_link.click()
    download_report()

    open_reports_page()
    report_link = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, f"//*[text()='5844. DATE WISE COLLECTION REPORT ']"))
    )
    report_link.click()
    download_report()

    open_reports_page()
    report_link = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, f"//*[text()='1611. Outletwise Fulfillments vs Collections vs Salesreturns  ']"))
    )
    report_link.click()
    download_report()

    # Downlod report 6344. Order vs Fulfilment report
    open_reports_page()
    report_link = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, f"//*[text()='6344. Order vs Fulfilment report ']"))
    )
    report_link.click()
    # Click on the zone selection dropdown
    zone_dropdown = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="zonesdiv"]/div/button'))
    )
    zone_dropdown.click()

    # Click to uncheck Bangalore zones
    colours_zone = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//*[text()=' BANGALORE']"))
    )
    colours_zone.click()
    
    # Click to check only Colours zones
    colours_zone = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//*[text()=' Colours']"))
    )
    colours_zone.click()

    time.sleep(2)  # Wait to observe the result
    download_report()
        
    # Path where downloads are saved (update as needed)
    download_path = os.path.expanduser("~/Downloads")
    csv_files = glob.glob(os.path.join(download_path, f"{execution_id}_*.csv"))

    combined_df = pd.concat([pd.read_csv(f) for f in csv_files], ignore_index=True)
    combined_csv_path = os.path.join(download_path, f"{execution_id}_combined_report.csv")
    combined_df.to_csv(combined_csv_path, index=False)
    print(f"Combined CSV saved to {combined_csv_path}")

finally:
    driver.quit()

