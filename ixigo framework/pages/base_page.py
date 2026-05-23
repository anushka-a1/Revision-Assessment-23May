from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:

    # initializing constructor
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # click on element
    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    # enter text
    def enter_text(self, locator, text):
        self.wait.until(EC.visibility_of_element_located(locator))
        self.wait.until(EC.visibility_of_element_located(locator)).clear()
        self.wait.until(EC.visibility_of_element_located(locator)).send_keys(text)

    # get text
    def get_text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    # switch to iframe
    def switch_to_iframe(self, locator=None, index=None):
        if locator:
            iframe = self.wait.until(EC.presence_of_element_located(locator))
            self.driver.switch_to.frame(iframe)
        elif index is not None:
            self.driver.switch_to.frame(index)
        else:
            raise ValueError("Either locator or index must be provided")

    # switch to window
    def switch_to_window(self, window_handle=None):
        if window_handle:
            self.driver.switch_to.window(window_handle)
        else:
            # switch to the last window (assuming it's the newly opened one)
            handles = self.driver.window_handles
            if len(handles) > 1:
                self.driver.switch_to.window(handles[-1])
            else:
                raise Exception("No additional windows to switch to")