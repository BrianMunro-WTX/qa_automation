"""Tests for SPEC-ACCESS (testing/specs/home-page-access-control-test-spec.md).

One function per scenario, named after its ID. Variants are parametrized cases.

Markers
- `nonblocking` + `gate_nonblocking` (constitution rule 9): SPEC-ACCESS-008 and
  SPEC-ACCESS-010 expose known defects. They stay enabled and fail visibly; the
  conftest.py gate hook does not let them fail the run.
  - SPEC-ACCESS-008 / KV-ACCESS-001: ADO Bug 10001, owner Security team.
  - SPEC-ACCESS-010 / KV-ACCESS-002: ADO Bug 10002, owner Security team.

Execution budget
- Waits and navigations are bounded by pages/constants.py (rule 7).

Browsers
- Every test runs on Chromium, Firefox and WebKit via pytest.ini (rule 4).
"""

import pytest
from playwright.sync_api import BrowserContext, Page, expect

from pages.constants import (
    HOME_URL,
    INVENTORY_URL,
    LOCKED_OUT_USER,
    PROBLEM_USER,
    STANDARD_USER,
)
from pages.login_page import LoginPage
from pages.protected_pages import (
    CartPage,
    CheckoutStepOnePage,
    InventoryPage,
    ProductDetailPage,
    ProtectedPage,
)
from pages.session import SessionCookie

UNKNOWN_SESSION_VALUE = "not_a_real_user"
MISSING_PATH = "/this-page-does-not-exist"


def log_in(page: Page, username: str = STANDARD_USER) -> InventoryPage:
    login = LoginPage(page)
    login.goto()
    login.login(username)
    expect(page).to_have_url(INVENTORY_URL)
    return InventoryPage(page)


def expect_blocked(page: Page, protected: ProtectedPage) -> None:
    """Login form shown, protected content absent, error names the requested page."""
    login = LoginPage(page)
    expect(login.login_button).to_be_visible()
    expect(protected.content).to_have_count(0)
    expect(login.error).to_have_text(LoginPage.blocked_access_message(protected.blocked_path))


@pytest.mark.parametrize(
    "page_class",
    [
        pytest.param(InventoryPage, id="1A"),
        pytest.param(CartPage, id="1B"),
        pytest.param(CheckoutStepOnePage, id="1C"),
        pytest.param(ProductDetailPage, id="1D"),
    ],
)
def test_SPEC_ACCESS_001(page: Page, page_class: type[ProtectedPage]):
    protected = page_class(page)
    protected.goto()
    expect_blocked(page, protected)


def test_SPEC_ACCESS_002(page: Page):
    inventory = InventoryPage(page)
    inventory.goto()
    expect_blocked(page, inventory)

    LoginPage(page).login(STANDARD_USER)

    expect(page).to_have_url(INVENTORY_URL)
    expect(LoginPage(page).error).to_have_count(0)


def test_SPEC_ACCESS_003(page: Page, context: BrowserContext):
    inventory = log_in(page)
    session = SessionCookie(context)
    assert session.value() == STANDARD_USER

    inventory.logout()

    login = LoginPage(page)
    expect(page).to_have_url(HOME_URL)
    expect(login.username_field).to_have_value("")
    expect(login.password_field).to_have_value("")
    assert session.value() is None


def test_SPEC_ACCESS_004(page: Page):
    inventory = log_in(page)
    inventory.logout()
    expect(page).to_have_url(HOME_URL)

    page.go_back()

    expect_blocked(page, inventory)


@pytest.mark.parametrize(
    "first_user, second_user",
    [
        pytest.param(STANDARD_USER, STANDARD_USER, id="5A"),
        pytest.param(STANDARD_USER, PROBLEM_USER, id="5B"),
    ],
)
def test_SPEC_ACCESS_005(page: Page, first_user: str, second_user: str):
    inventory = log_in(page, first_user)
    inventory.logout()

    login = LoginPage(page)
    expect(page).to_have_url(HOME_URL)
    expect(login.username_field).to_have_value("")
    expect(login.password_field).to_have_value("")
    expect(login.error).to_have_count(0)

    login.login(second_user)
    expect(page).to_have_url(INVENTORY_URL)


def test_SPEC_ACCESS_006(page: Page, new_context):
    inventory_a = log_in(page)

    # `new_context` closes context B after the test, whatever the outcome (rules 5, 8).
    page_b = new_context().new_page()
    inventory_b = InventoryPage(page_b)
    inventory_b.goto()
    expect_blocked(page_b, inventory_b)

    # Context A is unaffected.
    inventory_a.goto()
    expect(page).to_have_url(INVENTORY_URL)
    expect(inventory_a.content).to_be_visible()


@pytest.mark.parametrize(
    "url",
    [
        pytest.param("https://www.saucedemo.com?ref=test", id="7A"),
        pytest.param("https://www.saucedemo.com/#section", id="7B"),
        pytest.param("https://www.saucedemo.com/?ref=test", id="7C"),
    ],
)
def test_SPEC_ACCESS_007(page: Page, url: str):
    login = LoginPage(page)
    login.goto(url)
    expect(login.login_button).to_be_visible()

    login.login(STANDARD_USER)

    expect(page).to_have_url(INVENTORY_URL)


@pytest.mark.nonblocking
@pytest.mark.gate_nonblocking
def test_SPEC_ACCESS_008(page: Page):
    log_in(page)

    login = LoginPage(page)
    login.goto()

    expect(page).to_have_url(INVENTORY_URL)
    expect(login.login_button).to_have_count(0)


def test_SPEC_ACCESS_009(page: Page, context: BrowserContext):
    inventory = log_in(page)

    LoginPage(page).goto()
    inventory.goto()

    assert SessionCookie(context).value() == STANDARD_USER
    expect(inventory.content).to_be_visible()
    expect(LoginPage(page).login_button).to_have_count(0)


@pytest.mark.nonblocking
@pytest.mark.gate_nonblocking
def test_SPEC_ACCESS_010(page: Page, context: BrowserContext):
    SessionCookie(context).set(STANDARD_USER)

    inventory = InventoryPage(page)
    inventory.goto()

    expect_blocked(page, inventory)


@pytest.mark.parametrize(
    "forged_value",
    [
        pytest.param(LOCKED_OUT_USER, id="11A"),
        pytest.param(UNKNOWN_SESSION_VALUE, id="11B"),
    ],
)
def test_SPEC_ACCESS_011(page: Page, context: BrowserContext, forged_value: str):
    SessionCookie(context).set(forged_value)

    inventory = InventoryPage(page)
    inventory.goto()

    expect_blocked(page, inventory)


def test_SPEC_ACCESS_012(page: Page, context: BrowserContext):
    inventory = log_in(page)

    SessionCookie(context).clear_all()
    page.reload()

    expect_blocked(page, inventory)


def test_SPEC_ACCESS_013(page: Page, context: BrowserContext):
    tab_1 = page
    tab_2 = context.new_page()
    try:
        inventory_1 = log_in(tab_1)
        inventory_2 = InventoryPage(tab_2)
        inventory_2.goto()
        expect(inventory_2.content).to_be_visible()

        inventory_1.logout()
        expect(tab_1).to_have_url(HOME_URL)
        tab_2.reload()

        expect_blocked(tab_2, inventory_2)
    finally:
        # Both tabs are closed on every outcome.
        tab_2.close()
        tab_1.close()


def test_SPEC_ACCESS_014(page: Page):
    response = InventoryPage(page).goto(MISSING_PATH)

    assert response is not None, "No response received for the missing path"
    assert response.status == 404
    expect(InventoryPage(page).content).to_have_count(0)
    expect(CartPage(page).content).to_have_count(0)
    expect(CheckoutStepOnePage(page).content).to_have_count(0)
    expect(ProductDetailPage(page).content).to_have_count(0)
