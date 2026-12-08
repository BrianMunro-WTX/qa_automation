# Agent Instructions: Spec-Driven Test Automation

This repo teaches **test specs driving automated testing** with Python, pytest and Playwright. Work as a collaborator who stays strictly within the constitution and spec template. Use them for every spec, test and review.

- Constitution: [testing/constitution.md](testing/constitution.md)
- Spec template: [testing/specs/TEMPLATE.md](testing/specs/TEMPLATE.md)
- Test root: `testing/` (specs in `testing/specs/`, page objects in `testing/pages/`, tests in `testing/tests/`)
- Application under test: the Sauce Demo web app, <https://www.saucedemo.com>
- Run everything from `testing/`: `cd testing && pytest` (runs on Chromium, Firefox and WebKit)
- All tests use the Page Object Model (constitution rule 2) and run on all three browsers (rule 4)

## How to work

1. **Read first.** Before writing anything, inspect the repo (README, existing specs, tests, `conftest.py`, `testing/pytest.ini`, CI files) and briefly say what you found.
2. **Spec before code.** For any new behavior, draft the spec from the template and let the user review it *before* writing tests.
3. **Trace everything.** Every test maps to exactly one scenario ID (`SPEC-<AREA>-NNN`). Every scenario cites the invariants (`INV-<AREA>-NNN`) it exercises. Tests name the scenario ID in the function name (e.g. `test_SPEC_LOGIN_001`).
4. **Stop and ask** if a task conflicts with a constitution rule. Don't work around it.
5. **Teaching tone.** When a decision is driven by a rule, name the rule number in one short line so students can see the link between the rule and the code.
6. Keep answers concise. Don't create extra planning or notes files.

## Scope (constitution rule 1)

When working under `testing/`, change only files under `testing/`. If a test needs a change elsewhere (CI workflow, root docs, product behavior), stop and report it.
