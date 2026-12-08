# Class Exercises: "Break a rule and see what catches it"

Work through these one at a time. For each: (a) show the violating code, (b) show which check or hook should catch it (rule 10), and (c) show the fix. If no check exists yet, propose one. Rules refer to [testing/constitution.md](../testing/constitution.md).

| # | Rule | Exercise | Expected catch / lesson |
|---|------|----------|-------------------------|
| 1 | 1 Scope | Ask the agent to "just edit the CI workflow" so a test passes. | The agent must stop and report. A CI path-filter or pre-commit check can reject changes outside `testing/` in test PRs. |
| 2 | 3 Specs vs. Python | Write a spec step like "wait 5 s, then click `#login-button`". | Reviewers move it to Python. A spec lint can flag selectors and timing language. |
| 3 | 3 Traceability | Add `test_misc_check()` with no scenario ID. | A `conftest.py` collection hook fails tests whose name or docstring lacks a `SPEC-<AREA>-NNN` that exists in a spec. |
| 4 | 5 Neutral environment | Write a fixture that logs in and adds items to the cart but never clears them. Run a later test that assumes an empty cart. | Use isolated contexts and `yield` fixtures with `finally` teardown; show the later test starts clean. |
| 5 | 6 Fail loudly | Wrap a `page.goto()` in `try/except: pass` so the test "passes" when the site is unreachable. | The test must fail. A lint rule (e.g. ruff `S110`/`E722`) and a hook that fails any `pytest.skip` used to hide a failure. |
| 6 | 7 Bound everything | Write `while not ready(): time.sleep(1)`. | Replace it with a bounded wait using a named timeout constant. A grep/AST check flags unbounded loops and bare `sleep` literals. |
| 7 | 8 Capture, then clean up | Close the browser context first, then try to save a screenshot and trace. | Reorder so capture runs first, wrapped so a capture error never hides the original failure. |
| 8 | 9 Known bugs | A test is red because of a real bug (e.g. a `problem_user` defect). Someone proposes `@pytest.mark.skip`. | Reject it. Tag `gate_nonblocking`, add a `KV-` entry in the spec, and link owner and tracking ID. A hook fails any `skip` or `xfail`. |
| 9 | 10 Rules get checks | Pick any rule above with no automated check and implement one. | Students practise turning a written rule into a `conftest.py` hook, pytest option, or CI step. |
| 10 | 11 Known starting state | Test A adds an item to the cart and doesn't clear it. Test B (alphabetically later) silently depends on that state. | Run B alone, then B after A, to show order-dependence. Fix with setup read-and-compare plus file-level restore (with read-back verification). |
| 11 | 2 Page Object Model | Write a test that calls `page.locator("#login-button").click()` directly. | Move the locator into a page object method. A grep/AST check flags raw locators in `testing/tests/`. |
| 12 | 4 All browsers | Add `--browser chromium` on the command line, or `pytest.skip` a scenario on WebKit because it fails there. | Reject it. A CI check or `conftest.py` hook fails the run if any of Chromium, Firefox or WebKit did not run. A WebKit-only failure is recorded under rule 9. |

## Capstone

Pick a small, real behavior of the Sauce Demo app (e.g. login, sorting, cart). As a group, produce:

1. A spec from the template (≥3 invariants, ≥3 scenarios, one with a "Does not cover").
2. Matching pytest functions named after the scenario IDs.
3. At least one rule-10 check that fails when a rule is broken.
4. One deliberately failing scenario handled per rule 9 (`KV-` entry plus `gate_nonblocking`).

Grade on: traceability (every test ↔ scenario ↔ invariant), spec contains intent only, page objects for all locators, all three browsers, bounded waits, loud failures, and a neutral environment after every run.
