import time
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class GoogleSearchTest(unittest.TestCase):

    TEST_ID = "TC-1"
    SCREENSHOT_PATH = f"reports/screenshots/test_{TEST_ID}.png"

    def setUp(self):
        # 1. Open the browser
        self.driver = webdriver.Chrome()  # Or any other browser driver
        self.driver.maximize_window()

    def test_google_search(self):
        try:
            # 2. Navigate to Google
            self.driver.get("https://www.google.com/")

            # 3. Find the search bar and enter "School Photos"
            search_bar = self.driver.find_element(By.NAME, "q")
            search_bar.send_keys("School Photos")
            search_bar.send_keys(Keys.RETURN)

            # Wait for the search results to load
            time.sleep(2)

            # Assert that the search results page contains "School Photos"
            self.assertIn("School Photos", self.driver.title)

            print("Test Passed")

        except Exception as e:
            print(f"Test Failed: {e}")
            self.driver.save_screenshot(self.SCREENSHOT_PATH)
            print(f"Screenshot saved to: {self.SCREENSHOT_PATH}")
            raise  # Re-raise the exception to mark the test as failed

    def tearDown(self):
        # Close the browser
        self.driver.quit()

if __name__ == "__main__":
    # Create the 'reports/screenshots' directory if it doesn't exist
    import os
    if not os.path.exists("reports/screenshots"):
        os.makedirs("reports/screenshots")
    unittest.main()