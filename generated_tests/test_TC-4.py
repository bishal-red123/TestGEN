import time
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class GmailLoginTest(unittest.TestCase):

    TEST_ID = "TC-4"
    SCREENSHOT_PATH = f"reports/screenshots/test_{TEST_ID}.png"

    def setUp(self):
        # Set up Chrome options
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # Run in headless mode
        chrome_options.add_argument("--no-sandbox")  # Bypass OS security model
        chrome_options.add_argument("--disable-dev-shm-usage")  # Overcome limited resource problems

        # Set up Chrome driver service
        s = Service('./chromedriver')  # Replace with the actual path to your chromedriver
        self.driver = webdriver.Chrome(service=s, options=chrome_options)
        self.driver.implicitly_wait(10)  # Implicit wait for 10 seconds

    def test_login_wrong_password(self):
        """
        Test ID: TC-4
        Module: gmail login
        Description: login with right email but wrong password
        Steps: 1. open the browser 2. https://mail.google.com/mail/u/0/    3. fo to the email and phone no bar and enter "igseth.red123@gmail.com" 4. then enter the password to login
        Input Data: igseth.red123@gmail.com    pass: cencieciecn
        Expected Result: Please check your password , not able to login
        """
        email = "igseth.red123@gmail.com"
        password = "cencieciecn"

        try:
            # 1. Open the browser and navigate to Gmail
            self.driver.get("https://mail.google.com/mail/u/0/")

            # 2. Enter the email address
            email_field = self.driver.find_element(By.NAME, "identifier")
            email_field.send_keys(email)

            next_button = self.driver.find_element(By.ID, "identifierNext")
            next_button.click()

            # Wait for the password field to appear
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.NAME, "Passwd"))
            )

            # 3. Enter the password
            password_field = self.driver.find_element(By.NAME, "Passwd")
            password_field.send_keys(password)

            # Click the next button to login
            signin_button = self.driver.find_element(By.ID, "passwordNext")
            signin_button.click()

            # Wait for the error message to appear
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//div[contains(text(), 'Wrong password')]"))
            )

            # 4. Verify the error message
            error_message = self.driver.find_element(By.XPATH, "//div[contains(text(), 'Wrong password')]").text
            self.assertIn("Wrong password", error_message)

            print("Test Passed")

        except Exception as e:
            print(f"Test Failed: {e}")
            self.driver.save_screenshot(self.SCREENSHOT_PATH)
            print(f"Screenshot saved to: {self.SCREENSHOT_PATH}")
            self.fail(f"Test Failed: {e}")

        finally:
            self.driver.quit()

if __name__ == "__main__":
    unittest.main()