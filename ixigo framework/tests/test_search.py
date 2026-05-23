from config.env import ConfigReader
from pages.search_page import SearchPage
from utils.loggers import get_logger
from time import sleep

def test_search_flights(setup_and_teardown):
    sp = SearchPage(setup_and_teardown)
    
    config = ConfigReader.read_config()
    env = config['qa']

    LOCATION1 = env['location1']

    get_logger().info("Performing flight search")
    # Perform flight search
    sleep(5)
    sp.close_popup()
    sleep(2)
    sp.enter_from_location(LOCATION1)
    sp.choose_from_dropdown()
    sleep(2)
    sp.choose_to_dropdown()
    sleep(4)
    sp.choose_departure_date()
    sleep(2)
    sp.click_search()
    sleep(2)