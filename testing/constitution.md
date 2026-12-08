# Testing Constitution

Rules for anyone, human or AI agent, working under `testing/`.

- **Test root**: `testing/`
- **Spec directory**: `testing/specs/`
- **Application under test**: Sauce Demo, <https://www.saucedemo.com>

Rules 1-9 define behavior. Rule 10 says how they are enforced. Rule 11 defines the starting state. If a task conflicts with a rule, stop and ask.

1. **Scope.** When working under `testing/`, change only files under it. If a test needs a change elsewhere (product code, CI pipelines, repo-level config), stop and report it. Do not make the change.
2. **Page Object Model.** All tests use the Page Object Model. Every page or component under test has a page object in `testing/pages/` that owns its locators and actions. Tests call page object methods and make the assertions. Tests never contain raw locators or selectors.
3. **Specs hold intent, Python holds plumbing.** Every test traces to a scenario ID in `testing/specs/`. Specs state invariants and pass/fail criteria. They contain no pipeline markers, no DSLs, no selectors and no step interpreters. Locators, waits and retries live in plain, debuggable Python (page objects in `testing/pages/`, tests in `testing/tests/`).
4. **All browsers.** Every scenario runs on all three Playwright browsers: Chromium, Firefox and WebKit. A scenario passes only if it passes on all three. Never skip, restrict or exclude a browser to get a pass. A browser-specific failure is a defect to record under rule 9.
5. **Environment ends neutral.** Every test gets an isolated browser context, and that context is closed after every run, whether the test passed, failed, skipped or crashed. No test leaves behind state (logged-in session, cart contents, stored data) that another test could see.
6. **Fail loudly.** Never swallow an error to get a pass. Do not skip tests to hide a failure. If the application is unreachable, fail.
7. **Bound everything.** Every wait, navigation and polling loop has a timeout. Take values from named constants, not scattered literals. No bare `time.sleep()`.
8. **Capture, then clean up.** On failure, capture best-effort diagnostics (trace, screenshot, console and network logs) before the browser context is closed. Capture must never mask the original failure.
9. **Known bugs stay visible.** Never delete or disable a test that exposes a real defect. Record the defect and the violated `INV-` in the spec, tag the test `nonblocking`, and link an owner and tracking ID.
10. **Rules get checks.** Where practical, enforce these rules with pytest options, a `conftest.py` hook, or CI, not by review alone.
11. **Known starting state.** Before a test runs, the application must be in the defined default state: logged out, empty cart, no stored session data. Read the state and compare it with the defaults. If it differs, log the differences, restore the defaults and verify by read-back. Fail setup if the defaults cannot be restored and verified. Treat each test file as a batch: a file that changes state restores the defaults when it finishes, whether it passed, failed or crashed, so the next file starts from a known state. Never rely on state left by another test or file. Restoration must not mask the original failure.
