import time
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class GmailLoginTest(unittest.TestCase):

    def setUp(self):
        # Initialize the Chrome driver
        self.driver = webdriver.Chrome()
        self.driver.implicitly_wait(10)  # Implicit wait for elements to load
        self.test_id = "TC-3"
        self.screenshot_path = f"reports/screenshots/test_{self.test_id}.png"

    def test_gmail_login(self):
        try:
            # 1. Open the browser and navigate to Gmail
            self.driver.get("https://mail.google.com/mail/u/0/")

            # 2. Enter the email address
            email_field = self.driver.find_element(By.NAME, "identifier")
            email_field.send_keys("igseth.red123@gmail.com")

            next_button = self.driver.find_element(By.ID, "identifierNext")
            next_button.click()

            # Wait for the password field to appear
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.NAME, "Passwd"))
            )

            # 3. Enter the password
            password_field = self.driver.find_element(By.NAME, "Passwd")
            password_field.send_keys("Bishal3970")

            # Click the next button to login
            password_next_button = self.driver.find_element(By.ID, "passwordNext")
            password_next_button.click()

            # Wait for the inbox to load (example: check for a compose button)
            WebDriverWait(self.driver, 20).until(
                EC.presence_of_element_located((By.XPATH, "//div[contains(@class, 'T-I') and contains(@class, 'T-I-KE') and contains(@class, 'L3')]"))
            )

            # Assertion: Check if login was successful by verifying the presence of the compose button
            compose_button = self.driver.find_element(By.XPATH, "//div[contains(@class, 'T-I') and contains(@class, 'T-I-KE') and contains(@class, 'L3')]")
            self.assertTrue(compose_button.is_displayed(), "Login failed: Compose button not found.")

            print("Test Passed")

        except (AssertionError, TimeoutException) as e:
            print(f"Test Failed: {e}")
            self.driver.save_screenshot(self.screenshot_path)
            print(f"Screenshot saved to: {self.screenshot_path}")
            raise

        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            self.driver.save_screenshot(self.screenshot_path)
            print(f"Screenshot saved to: {self.screenshot_path}")
            print("Test Failed")
            raise

    def tearDown(self):
        # Close the browser
        self.driver.quit()

if __name__ == "__main__":
    import unittest
    import os

    # Create the reports/screenshots directory if it doesn't exist
    if not os.path.exists("reports/screenshots"):
        os.makedirs("reports/screenshots")

    unittest.main()