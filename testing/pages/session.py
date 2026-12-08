"""Reads and writes the session cookie through the browser context."""

from playwright.sync_api import BrowserContext

from pages.constants import HOME_URL, SESSION_COOKIE_NAME


class SessionCookie:
    def __init__(self, context: BrowserContext) -> None:
        self.context = context

    def value(self) -> str | None:
        for cookie in self.context.cookies(HOME_URL):
            if cookie["name"] == SESSION_COOKIE_NAME:
                return cookie["value"]
        return None

    def set(self, value: str) -> None:
        self.context.add_cookies([{"name": SESSION_COOKIE_NAME, "value": value, "url": HOME_URL}])

    def clear_all(self) -> None:
        self.context.clear_cookies()
