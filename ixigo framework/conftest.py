import pytest
from selenium import webdriver
from config.env import ConfigReader
import undetected_chromedriver as uc
from time import sleep
@pytest.fixture(scope="session")
def setup_and_teardown():
    #  Read config
    config = ConfigReader.read_config()
    env = config["qa"]   # since your YAML has only qa
    base_url = env["base_url"]
    #  Setup (Before test)
    driver = uc.Chrome(version_main=147)
    driver.maximize_window()
    driver.get(base_url)
    yield driver   #  test runs here
    #  Teardown (After test)
    sleep(5)
    try:
        driver.quit()
    except OSError:
        pass