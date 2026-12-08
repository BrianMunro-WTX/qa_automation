"""Shared fixtures and hooks.

- Rule 5: pytest-playwright gives every test its own context and closes it afterwards.
- Rule 7: default timeouts come from named constants.
- Rule 8: console and network logs are printed on failure, before the context closes.
  Traces and screenshots come from the options in pytest.ini.
- Rule 11: every test starts from a verified default state, and every file ends by
  verifying a fresh context is still in that state.
- Rule 9: a failing test tagged `nonblocking` is reported but does not fail the run.
"""

import logging

import pytest
from playwright.sync_api import Browser, BrowserContext, expect

from pages.constants import DEFAULT_TIMEOUT_MS, HOME_URL, NAVIGATION_TIMEOUT_MS

log = logging.getLogger(__name__)

expect.set_options(timeout=DEFAULT_TIMEOUT_MS)

IGNORED_STORAGE_PREFIX = "backtrace-"

_blocking_failures: list[str] = []
_nonblocking_failures: list[str] = []


def _app_keys(keys: list[str]) -> list[str]:
    """Ignore the site's own error-reporting keys; they are not user or session state."""
    return sorted(k for k in keys if not k.startswith(IGNORED_STORAGE_PREFIX))


def read_state(context: BrowserContext) -> dict:
    """Read cookies, local storage (holds the cart) and session storage for the site."""
    page = context.new_page()
    try:
        page.set_default_navigation_timeout(NAVIGATION_TIMEOUT_MS)
        page.goto(HOME_URL)
        return {
            "cookies": sorted(c["name"] for c in context.cookies(HOME_URL)),
            "local_storage": _app_keys(page.evaluate("Object.keys(window.localStorage)")),
            "session_storage": _app_keys(page.evaluate("Object.keys(window.sessionStorage)")),
        }
    finally:
        page.close()


def reset_state(context: BrowserContext) -> None:
    context.clear_cookies()
    page = context.new_page()
    try:
        page.set_default_navigation_timeout(NAVIGATION_TIMEOUT_MS)
        page.goto(HOME_URL)
        page.evaluate("window.localStorage.clear(); window.sessionStorage.clear()")
    finally:
        page.close()


def ensure_default_state(context: BrowserContext) -> None:
    """Compare with the defaults, log differences, restore, then verify by read-back."""
    default = {"cookies": [], "local_storage": [], "session_storage": []}
    found = read_state(context)
    if found == default:
        return
    log.warning("State differs from defaults: %s", found)
    reset_state(context)
    after = read_state(context)
    assert after == default, f"Could not restore default state: {after}"


@pytest.fixture(autouse=True)
def known_starting_state(context: BrowserContext) -> None:
    ensure_default_state(context)


@pytest.fixture(scope="module", autouse=True)
def file_ends_neutral(browser: Browser):
    yield
    context = browser.new_context()
    try:
        ensure_default_state(context)
    finally:
        context.close()


@pytest.fixture(autouse=True)
def capture_diagnostics(request: pytest.FixtureRequest, context: BrowserContext):
    console: list[str] = []
    network: list[str] = []
    context.on("console", lambda m: console.append(f"[{m.type}] {m.text}"))
    context.on("requestfailed", lambda r: network.append(f"FAILED {r.method} {r.url}: {r.failure}"))
    context.on(
        "response",
        lambda r: network.append(f"{r.status} {r.request.method} {r.url}") if r.status >= 400 else None,
    )
    yield
    report = getattr(request.node, "rep_call", None)
    if report is not None and report.failed:
        print("\n--- console log ---\n" + "\n".join(console))
        print("--- failed network requests ---\n" + "\n".join(network))


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)
    if report.when == "call" and report.failed:
        if item.get_closest_marker("nonblocking"):
            _nonblocking_failures.append(item.nodeid)
        else:
            _blocking_failures.append(item.nodeid)


def pytest_sessionfinish(session, exitstatus):
    only_known_failures = (
        exitstatus == pytest.ExitCode.TESTS_FAILED
        and _nonblocking_failures
        and not _blocking_failures
        and session.testsfailed == len(_nonblocking_failures)
    )
    if only_known_failures:
        session.exitstatus = pytest.ExitCode.OK


def pytest_terminal_summary(terminalreporter):
    if _nonblocking_failures:
        terminalreporter.section("known defects (nonblocking)")
        for nodeid in _nonblocking_failures:
            terminalreporter.line(nodeid)
