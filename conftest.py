import pytest
from playwright.sync_api import Page
from config.playwright_config import configure_playwright

@pytest.fixture(scope="session")
def browser_context(playwright):
    browser, context, page = configure_playwright(playwright)
    yield context
    context.close()
    browser.close()

@pytest.fixture
def page(browser_context):
    page = browser_context.new_page()
    yield page
    page.close()