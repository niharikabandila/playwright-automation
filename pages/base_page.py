from playwright.sync_api import Page

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate_to(self, url: str):
        self.page.goto(url)

    def get_title(self):
        return self.page.title()

    def wait_for_load(self):
        self.page.wait_for_load_state('networkidle')

    def click_element(self, selector: str):
        self.page.click(selector)

    def fill_input(self, selector: str, text: str):
        self.page.fill(selector, text)

    def get_text(self, selector: str):
        return self.page.inner_text(selector)