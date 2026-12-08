"""Page object for the home page (the login page)."""

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage
from pages.constants import PASSWORD


class LoginPage(BasePage):
    PATH = "/"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.username_field: Locator = page.locator("[data-test='username']")
        self.password_field: Locator = page.locator("[data-test='password']")
        self.login_button: Locator = page.locator("[data-test='login-button']")
        self.error: Locator = page.locator("[data-test='error']")

    @staticmethod
    def blocked_access_message(path: str) -> str:
        return f"Epic sadface: You can only access '{path}' when you are logged in."

    def login(self, username: str, password: str = PASSWORD) -> None:
        self.username_field.fill(username)
        self.password_field.fill(password)
        self.login_button.click()
