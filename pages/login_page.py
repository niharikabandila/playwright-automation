from pages.base_page import BasePage

class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.login_button_selector = 'a[href="/auth/login"]'  # Adjust selector for login link/button
        self.username_input = 'input[name="email"]'  # Adjust selector as needed
        self.password_input = 'input[name="password"]'  # Adjust selector as needed
        self.submit_button = 'button[type="submit"]'     # Adjust selector as needed

    def click_login_button(self):
        """Click the login button/link to navigate to login page."""
        self.click_element(self.login_button_selector)
        self.page.wait_for_load_state('networkidle')

    def fill_credentials(self, username, password):
        """Fill username and password."""
        self.fill_input(self.username_input, username)
        self.fill_input(self.password_input, password)

    def submit_login(self):
        """Click the submit button to login."""
        self.click_element(self.submit_button)
        self.page.wait_for_load_state('networkidle')

    def is_login_successful(self):
        # Check for success message in UI by waiting for it to appear
        try:
            self.page.wait_for_selector('div[role="status"]', timeout=5000)
            print("Success message appeared")
            return True
        except:
            print("Success message did not appear")
            return False