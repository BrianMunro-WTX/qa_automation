# Project Structure Explained

This document explains how the repository is organized and why.

## Folder layout

```
qa_automation/
├── .github/workflows/     # Continuous integration configuration
├── docs/                  # Documentation for learners
├── testing/               # Test root: everything the test author owns
│   ├── constitution.md    # Rules for humans and AI agents working here
│   ├── pytest.ini         # pytest settings
│   ├── pages/             # Page Object Models (POM)
│   ├── specs/             # Test specifications (TEMPLATE.md + one spec per component)
│   └── tests/             # pytest test cases, fixtures and requirements.txt
├── .gitignore             # Files and folders ignored by git
├── AGENTS.md              # Working agreement for AI agents
└── README.md              # Project overview
```

All tests are run from inside `testing/`.

## `testing/constitution.md`

The eleven rules every contributor follows, including AI agents. Rule 1 limits changes to files under `testing/`, rule 2 requires the Page Object Model for all tests, rule 3 keeps intent in specs and plumbing in Python, rule 4 requires every scenario to run on Chromium, Firefox and WebKit, and rule 10 says rules should be enforced by checks rather than review alone.

## `testing/specs/` — Test specifications

- `TEMPLATE.md` is the structure every spec follows.
- Each spec (`<component>-test-spec.md`) defines invariants (`INV-<AREA>-NNN`) and test scenarios (`SPEC-<AREA>-NNN`).
- Specs state intent and pass/fail criteria only. They contain no selectors, retries or timeouts.

## `testing/tests/` — Test cases

- Each scenario is implemented by one pytest function named after its ID, e.g. `test_SPEC_LOGIN_001`.
- `conftest.py` (when added) defines fixtures and hooks that enforce the constitution.
- `requirements.txt` lists the Python dependencies.

## `testing/pages/` — Page Object Models

Each file represents one page of the application under test and keeps its locators and actions in one place, so UI changes only require updates there.

## `testing/pytest.ini`

Centralizes pytest options so every run uses the same defaults:

- Verbose output (`-v`) and strict markers (`--strict-markers`)
- All three browsers (`chromium`, `firefox`, `webkit`)
- Base URL for the demo site
- Tracing and screenshots on failure
- The `gate_nonblocking` marker for known defects (constitution rule 9)

## Why Page Object Model?

Without POM, tests mix selectors with assertions:

```python
def test_login(page):
    page.goto("https://www.saucedemo.com")
    page.locator("[data-test='username']").fill("standard_user")
    page.locator("[data-test='password']").fill("secret_sauce")
    page.locator("[data-test='login-button']").click()
    assert page.locator("[data-test='title']").text_content() == "Products"
```

With POM, the test reads like a user story:

```python
def test_successful_login(login_page, inventory_page):
    login_page.open().login("standard_user", "secret_sauce")
    inventory_page.expect_on_page()
```

Selectors and low-level interactions live in the page objects, making tests easier to maintain.
