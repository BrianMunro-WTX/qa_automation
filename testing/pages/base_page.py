"""Base class for every page object."""

from playwright.sync_api import Page, Response

from pages.constants import DEFAULT_TIMEOUT_MS, NAVIGATION_TIMEOUT_MS


class BasePage:
    PATH = "/"

    def __init__(self, page: Page) -> None:
        self.page = page
        # Bound every wait and navigation (constitution rule 7).
        page.set_default_timeout(DEFAULT_TIMEOUT_MS)
        page.set_default_navigation_timeout(NAVIGATION_TIMEOUT_MS)

    def goto(self, path: str | None = None) -> Response | None:
        """Request a path (default: this page's own path) and return the response."""
        return self.page.goto(self.PATH if path is None else path)

    @property
    def url(self) -> str:
        return self.page.url
