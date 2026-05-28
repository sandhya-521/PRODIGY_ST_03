from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

def test_valid_login():
    print("\n--- TC-001: Valid Login ---")
    driver.get("https://www.saucedemo.com")
    time.sleep(2)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)
    if "inventory" in driver.current_url:
        print("✅ TC-001 PASSED: Valid login successful")
    else:
        print("❌ TC-001 FAILED")

def test_invalid_login():
    print("\n--- TC-002: Invalid Login ---")
    driver.get("https://www.saucedemo.com")
    time.sleep(2)
    driver.find_element(By.ID, "user-name").send_keys("wrong_user")
    driver.find_element(By.ID, "password").send_keys("wrong_pass")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)
    error = driver.find_element(By.CLASS_NAME, "error-message-container")
    if error.is_displayed():
        print("✅ TC-002 PASSED: Error shown for invalid login")
    else:
        print("❌ TC-002 FAILED")

def test_empty_fields():
    print("\n--- TC-003: Empty Fields ---")
    driver.get("https://www.saucedemo.com")
    time.sleep(2)
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)
    error = driver.find_element(By.CLASS_NAME, "error-message-container")
    if error.is_displayed():
        print("✅ TC-003 PASSED: Error shown for empty fields")
    else:
        print("❌ TC-003 FAILED")

def test_empty_password():
    print("\n--- TC-004: Empty Password ---")
    driver.get("https://www.saucedemo.com")
    time.sleep(2)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)
    error = driver.find_element(By.CLASS_NAME, "error-message-container")
    if error.is_displayed():
        print("✅ TC-004 PASSED: Error shown for empty password")
    else:
        print("❌ TC-004 FAILED")

test_valid_login()
test_invalid_login()
test_empty_fields()
test_empty_password()

time.sleep(2)
driver.quit()
print("\n✅ All Tests Completed!")from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

def test_valid_login():
    print("\n--- TC-001: Valid Login ---")
    driver.get("https://www.saucedemo.com")
    time.sleep(2)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)
    if "inventory" in driver.current_url:
        print("✅ TC-001 PASSED: Valid login successful")
    else:
        print("❌ TC-001 FAILED")

def test_invalid_login():
    print("\n--- TC-002: Invalid Login ---")
    driver.get("https://www.saucedemo.com")
    time.sleep(2)
    driver.find_element(By.ID, "user-name").send_keys("wrong_user")
    driver.find_element(By.ID, "password").send_keys("wrong_pass")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)
    error = driver.find_element(By.CLASS_NAME, "error-message-container")
    if error.is_displayed():
        print("✅ TC-002 PASSED: Error shown for invalid login")
    else:
        print("❌ TC-002 FAILED")

def test_empty_fields():
    print("\n--- TC-003: Empty Fields ---")
    driver.get("https://www.saucedemo.com")
    time.sleep(2)
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)
    error = driver.find_element(By.CLASS_NAME, "error-message-container")
    if error.is_displayed():
        print("✅ TC-003 PASSED: Error shown for empty fields")
    else:
        print("❌ TC-003 FAILED")

def test_empty_password():
    print("\n--- TC-004: Empty Password ---")
    driver.get("https://www.saucedemo.com")
    time.sleep(2)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)
    error = driver.find_element(By.CLASS_NAME, "error-message-container")
    if error.is_displayed():
        print("✅ TC-004 PASSED: Error shown for empty password")
    else:
        print("❌ TC-004 FAILED")

test_valid_login()
test_invalid_login()
test_empty_fields()
test_empty_password()

time.sleep(2)
driver.quit()
print("\n✅ All Tests Completed!")