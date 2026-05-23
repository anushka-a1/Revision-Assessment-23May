from config.env import ConfigReader
from pages.login_page import LoginPage
from utils.loggers import get_logger
from time import sleep

def test_valid_login(setup_and_teardown):

    lp = LoginPage(setup_and_teardown)

    # read config
    config = ConfigReader.read_config()
    env = config['qa']

    EMAIL = env['email']
    PASSWORD = env['password']

    get_logger().info("Performing login")

    # login flow
    lp.click_login()

    lp.click_google()

    lp.switch_to_google_window()

    lp.enter_email(EMAIL)

    lp.click_next_button()

    lp.enter_password(PASSWORD)

    lp.click_password_next()
    sleep(5)

    lp.switch_to_main_window()

    get_logger().info("Login successful")
  