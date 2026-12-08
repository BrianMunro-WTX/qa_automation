# QA Automation with Python, pytest & Playwright

A teaching repository for **spec-driven test automation with AI**. Tests are driven by written specs, governed by a constitution, and built with **Python**, **pytest**, and **Playwright** using the **Page Object Model (POM)** pattern.

## What you will learn

- How to write a test spec (invariants and scenarios) before writing any test code.
- How to trace every test back to a spec scenario and invariant.
- How to work with an AI agent that follows a constitution and spec template.
- How to turn written rules into automated checks (`conftest.py` hooks, pytest options, CI).
- How to write pytest tests with Playwright and keep them maintainable with the Page Object Model.

## Tech stack

- Python 3.12+
- pytest
- pytest-playwright
- Playwright

## Project structure

All test code, specs and rules live under `testing/`.

```
qa_automation/
├── .github/
│   └── workflows/
│       └── ci.yml                # GitHub Actions CI workflow
├── docs/
│   ├── basic_test_examples.md    # Simple pytest-playwright examples
│   ├── class_exercises.md        # "Break a rule" exercises and capstone
│   ├── playwright_cheatsheet.md  # Playwright quick reference
│   └── structure.md              # Project structure explained
├── testing/
│   ├── constitution.md           # Rules for humans and AI agents
│   ├── pytest.ini                # pytest configuration
│   ├── pages/                    # Page Objects (POM)
│   │   └── __init__.py
│   ├── specs/
│   │   └── TEMPLATE.md           # Spec template
│   └── tests/                    # pytest test cases
│       ├── __init__.py
│       └── requirements.txt      # Python dependencies
├── .gitignore
├── AGENTS.md                     # Instructions for AI coding agents
└── README.md
```

## The spec-driven workflow

1. Read the [constitution](testing/constitution.md).
2. Copy [the spec template](testing/specs/TEMPLATE.md) to `testing/specs/<component>-test-spec.md` and fill it in. Review it before any code is written.
3. Implement one pytest function per scenario, named after its ID (e.g. `test_SPEC_LOGIN_001`).
4. Add checks that enforce the constitution rules (rule 10).

AI agents follow [AGENTS.md](AGENTS.md). Practice exercises are in [docs/class_exercises.md](docs/class_exercises.md).

## Getting started

### 1. Clone the repository

```bash
git clone <repo-url>
cd qa_automation
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r testing/tests/requirements.txt
playwright install chromium firefox webkit
```

### 4. Run the tests

All tests are run from the `testing/` folder:

```bash
cd testing
pytest
```

Every test runs on Chromium, Firefox and WebKit (constitution rule 4). Run with a visible browser (headed mode):

```bash
pytest --headed --slowmo 500
```

Run a specific test file:

```bash
pytest tests/test_<component>.py
```

Run with the HTML report:

```bash
pytest --html=report.html --self-contained-html
```

> Note: until the first test is added, pytest reports "no tests collected" (exit code 5).

> Note: `pytest-html` is optional. Install it with `pip install pytest-html` if you want HTML reports.

## Configuration

Default settings (browser, base URL, tracing, screenshots, markers) live in `testing/pytest.ini`. You can override them on the command line:

```bash
pytest --base-url https://www.saucedemo.com
```

## Page Object Model (POM)

All tests use the POM pattern (constitution rule 2), which separates page-specific selectors and actions from test logic.

- `testing/pages/` — one Page Object per page of the application under test.
- `testing/tests/` — test cases (and fixtures in `conftest.py`) that use those page objects.
- `testing/specs/` — specs describing what the tests must verify. Specs never contain selectors (constitution rule 3).

This makes tests easier to read, maintain, and update when the UI changes. See [docs/structure.md](docs/structure.md) for more detail.

## Demo site

Tests use the public demo site [https://www.saucedemo.com](https://www.saucedemo.com).

## Useful links

- [pytest documentation](https://docs.pytest.org/)
- [Playwright for Python](https://playwright.dev/python/)
- [pytest-playwright](https://github.com/microsoft/playwright-pytest)
