from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SearchPage(BasePage):

    # locators
    fro = (By.XPATH, "//span[text()='From']")
    enter_fro = (By.XPATH, "//label[text()='From']/following-sibling::input")
    enter_to = (By.XPATH, "//label[text()='To']/following-sibling::input")
    departure_date = (By.XPATH,"//p[text()='Departure']")
    search = (By.XPATH,"//button[text()='Search']")

    # initialize constructor
    def __init__(self, driver):
        super().__init__(driver) # call parent class constructor

    # close popup
    def close_popup(self):
        try:
            from selenium.webdriver.common.action_chains import ActionChains
            ActionChains(self.driver).move_by_offset(0, 0).click().perform()
        except:
            pass
    
    # enter from location
    def enter_from_location(self, location1):
        self.click(self.fro)
        self.enter_text(self.enter_fro, location1) 

    # enter to location
    def enter_to_location(self, location2):
        self.click(self.enter_to)
        self.enter_text(self.enter_to, location2) 

    # choosing from dropdown
    def choose_from_dropdown(self):
        dropdown_option = (By.XPATH,"(//p[text()='Delhi Indira Gandhi International Airport'])[1]")
        self.click(dropdown_option)

    # choosing to dropdown
    def choose_to_dropdown(self):
        dropdown_option = (By.XPATH,"(//p[text()='Mumbai Chhatrapati Shivaji International Airport'])[1]")
        self.click(dropdown_option)

    # clicking departure date
    def click_departure_date(self):
        self.click(self.departure_date)

    # choosing departure date
    def choose_departure_date(self):
        date_option = (By.XPATH,"(//button[@class='react-calendar__tile react-calendar__month-view__days__day'])[18]")
        self.click(date_option)

    # clicking search button
    def click_search(self):
        self.click(self.search)