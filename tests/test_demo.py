import pytest
from pages.base_page import BasePage
from utils.logger import logger
from utils.data_reader import DataReader

def test_example(page):
    base_page = BasePage(page)
    test_data = DataReader.get_test_data('test_data.json')

    logger.info("Navigating to example.com")
    base_page.navigate_to(test_data['urls']['base_url'])
    base_page.wait_for_load()

    title = base_page.get_title()
    logger.info(f"Page title: {title}")
    assert "Example Domain" in title

def test_login_simulation(page):
    base_page = BasePage(page)
    test_data = DataReader.get_test_data('test_data.json')

    logger.info("Simulating login test")
    base_page.navigate_to(test_data['urls']['login_url'])
    # Assuming a login form exists, but since it's example.com, just check title
    title = base_page.get_title()
    assert "Example Domain" in title