import time
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class GmailLoginTest(unittest.TestCase):

    TEST_ID = "TC-2"

    def setUp(self):
        # Set up Chrome options for headless mode (optional)
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # Run in headless mode (no GUI)
        chrome_options.add_argument("--no-sandbox")  # Bypass OS security model
        chrome_options.add_argument("--disable-dev-shm-usage")  # Overcome limited resource problems

        # Set up Chrome driver service
        s = Service('./chromedriver')  # Path to your chromedriver executable
        self.driver = webdriver.Chrome(service=s, options=chrome_options)
        self.driver.implicitly_wait(10)  # Implicit wait for elements to load
        self.driver.maximize_window()

    def test_login_with_wrong_email(self):
        """TC-2: Login with wrong email and verify error message."""
        input_data = "owifjiofuweifuwefei"
        screenshot_path = f"reports/screenshots/test_{self.TEST_ID}.png"

        try:
            # 1. Open the browser and navigate to Gmail
            self.driver.get("https://mail.google.com/mail/u/0/")

            # 2. Enter the wrong email address
            email_field = self.driver.find_element(By.NAME, "identifier")
            email_field.send_keys(input_data)

            next_button = self.driver.find_element(By.ID, "identifierNext")
            next_button.click()

            # 3. Verify the error message
            error_message_locator = (By.XPATH, "//div[contains(text(), 'Couldn’t find your Google Account')]")
            WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(error_message_locator))

            error_message_element = self.driver.find_element(*error_message_locator)
            actual_error_message = error_message_element.text
            expected_error_message = "Couldn’t find your Google Account"

            self.assertEqual(actual_error_message, expected_error_message, "Error message mismatch!")

            print("Test Passed")

        except Exception as e:
            print(f"Test Failed: {e}")
            self.driver.save_screenshot(screenshot_path)
            print(f"Screenshot saved to: {screenshot_path}")
            raise  # Re-raise the exception to mark the test as failed

        finally:
            # Close the browser
            self.driver.quit()

if __name__ == "__main__":
    unittest.main()