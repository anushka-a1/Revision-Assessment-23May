from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage(BasePage):

    # locators
    login_link = (By.XPATH, "(//button[text()='Log in/Sign up'])[1]")
    google = (By.XPATH, "//div[.//span[text()='Sign in with Google']]")

    email = (By.ID, "identifierId")
    next_button = (By.ID, "identifierNext")

    password = (By.XPATH, "//input[@type='password']")
    password_next = (By.ID, "passwordNext")

    login_button = (By.XPATH, "//button[text()='Continue']")

    # constructor
    def __init__(self, driver):
        super().__init__(driver)

    # click login button
    def click_login(self):
        self.click(self.login_link)

    # switch to google iframe
    def switch_to_login_iframe(self):
        iframe_locator = (By.XPATH, "//iframe[contains(@src,'accounts.google.com/gsi/button')]")
        self.wait.until(EC.frame_to_be_available_and_switch_to_it(iframe_locator))

    # click google login
    def click_google(self):
        self.switch_to_login_iframe()

        element = self.wait.until(
            EC.element_to_be_clickable(self.google)
        )

        self.driver.execute_script(
            "arguments[0].click();",
            element
        )
        self.driver.switch_to.default_content()

    # switch to google window
    def switch_to_google_window(self):

        self.parent_window = self.driver.current_window_handle

        WebDriverWait(self.driver, 15).until(
            lambda d: len(d.window_handles) > 1
        )

        for window in self.driver.window_handles:

            if window != self.parent_window:

                self.driver.switch_to.window(window)
                break

    # enter email
    def enter_email(self, email):

        element = self.wait.until(
            EC.visibility_of_element_located(self.email)
        )

        element.send_keys(email)

    # click email next
    def click_next_button(self):

        element = self.wait.until(
            EC.element_to_be_clickable(self.next_button)
        )

        self.driver.execute_script(
            "arguments[0].click();",
            element
        )

    # enter password
    def enter_password(self, password):

        element = self.wait.until(
            EC.visibility_of_element_located(self.password)
        )

        element.send_keys(password)

    # click password next
    def click_password_next(self):

        element = self.wait.until(
            EC.element_to_be_clickable(self.password_next)
        )

        self.driver.execute_script(
            "arguments[0].click();",
            element
        )

    # switch back to main window
    def switch_to_main_window(self):
        self.driver.switch_to.window(self.parent_window)