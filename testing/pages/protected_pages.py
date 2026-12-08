"""Page objects for pages that require a session."""

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class ProtectedPage(BasePage):
    """A page that is only shown to a visitor with a session."""

    content: Locator

    @property
    def blocked_path(self) -> str:
        """The path named in the 'logged in' error, without any query string."""
        return self.PATH.split("?")[0]


class InventoryPage(ProtectedPage):
    PATH = "/inventory.html"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.content = page.locator("[data-test='inventory-list']")
        self.menu_button = page.locator("#react-burger-menu-btn")
        self.logout_link = page.locator("[data-test='logout-sidebar-link']")

    def logout(self) -> None:
        self.menu_button.click()
        self.logout_link.click()


class CartPage(ProtectedPage):
    PATH = "/cart.html"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.content = page.locator("[data-test='cart-contents-container']")


class CheckoutStepOnePage(ProtectedPage):
    PATH = "/checkout-step-one.html"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.content = page.locator("[data-test='checkout-info-container']")


class ProductDetailPage(ProtectedPage):
    PATH = "/inventory-item.html?id=4"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.content = page.locator("[data-test='inventory-item']")
