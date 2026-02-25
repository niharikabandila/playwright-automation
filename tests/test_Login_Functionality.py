import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage
from utils.data_reader import DataReader
from utils.logger import logger

# Load test data
test_data = DataReader.get_test_data('test_data.json')

@pytest.mark.parametrize("credentials", test_data['growstack_credentials'])
def test_growstack_login(page: Page, credentials):
    # Close any extra tabs/pages
    for p in page.context.pages:
        if p != page:
            p.close()

    login_page = LoginPage(page)
    username = credentials['username']
    password = credentials['password']

    logger.info(f"Starting login test for user: {username}")

    # Step 1: Open Growstack URL
    login_page.navigate_to(test_data['urls']['growstack_url'])
    page.screenshot(path='screenshots/before_login.png')

    # Step 2: Click on login button to navigate to login page
    login_page.click_login_button()
    logger.info("Clicked login button to navigate to login page")

    # Step 3: Give credentials
    login_page.fill_credentials(username, password)

    # Screenshot before submit
    page.screenshot(path='screenshots/before_submit.png')

    # Step 4: Click on login (submit) - dialog handling is in login_page
    login_page.submit_login()
    page.screenshot(path='screenshots/after_login.png')

    # Verify login success
    assert login_page.is_login_successful(), f"Login failed for user: {username}"
    logger.info(f"Login successful for user: {username}")