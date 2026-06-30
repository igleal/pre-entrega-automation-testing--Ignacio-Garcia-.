from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class LoginPage:

    URL = "https://www.saucedemo.com/"

    _USERNAME = (By.ID, "user-name")
    _PASSWORD = (By.ID, "password")
    _LOGIN_BUTTON = (By.ID, "login-button")
    _ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def openWeb(self):
        self.driver.get(self.URL)

    def login(self, username, password):
        username_element = self.wait.until(
        EC.visibility_of_element_located(self._USERNAME))
    
        username_element.send_keys(username)

        password_element = self.wait.until(
        EC.visibility_of_element_located(self._PASSWORD))

        password_element.send_keys(password)

        button_element = self.wait.until(
        EC.element_to_be_clickable(self._LOGIN_BUTTON))

        button_element.click()

    def error_visible(self) -> bool:
        try:
            self.wait.until(
                EC.visibility_of_element_located(self._ERROR_MESSAGE)
            )
            return True
        except:
            return False

