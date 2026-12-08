# Test Specification: Home Page Login (Successful)

- **Specification ID**: `SPEC-LOGIN`
- **Target Component**: Login form on the Sauce Demo home page (<https://www.saucedemo.com/>)
- **Domain**: UI Testing (`testing/tests/test_login.py`)
- **Status**: Draft. No known violations at drafting time. Related specs: `SPEC-HOME`, `SPEC-LOGERR`, `SPEC-ACCESS`.

---

## 1. System Overview & Architecture

Users log in from the home page with a username and the shared demo password. Six demo usernames exist. Five of them are accepted: `standard_user` (the baseline), `problem_user`, `performance_glitch_user`, `error_user` and `visual_user`. The sixth, `locked_out_user`, is always rejected (see `SPEC-LOGERR`). The "special" users exist to demonstrate problems that appear *after* login (broken images, slow responses, errors, layout glitches). This spec only covers whether they get in, not how the inventory page behaves for them.

A successful login takes the user to the product listing page and records a session in a browser cookie that holds the username. Two URLs matter throughout this spec:

- **Home page URL**: `https://www.saucedemo.com/`
- **Product listing URL**: `https://www.saucedemo.com/inventory.html`

"Reaches the product listing page" always means the browser's URL equals the product listing URL exactly. It is asserted in every scenario that logs in.

---

## 2. Invariants

- **`INV-LOGIN-001` (Accepted users get in)**: Submitting each accepted username with the shared password shall take the browser to the product listing URL and shall not show an error message.
- **`INV-LOGIN-002` (Submit methods equivalent)**: Clicking Login, pressing Enter while focus is in either text field, and pressing Enter or Space while the Login button has focus shall each submit the form and produce the same outcome.
- **`INV-LOGIN-003` (Session established)**: After a successful login, a session shall exist that identifies the entered username, and reloading the page shall keep the browser on the product listing URL.
- **`INV-LOGIN-004` (Bounded latency)**: A successful login shall reach the product listing URL within 10 s for every accepted user, including `performance_glitch_user`.
- **`INV-LOGIN-005` (No credential leakage)**: The password shall never appear in the page URL, cookies, or browser local or session storage, either before or after a login attempt.
- **`INV-LOGIN-006` (Double submit is safe)**: Activating Login twice in quick succession shall produce one successful login at the product listing URL, with no error message and no broken state.

### 2a. Known Violations

None identified at drafting time.

---

## 3. Test Scenarios

### `SPEC-LOGIN-001`: Accepted users can log in

- **Objective**: Confirm every accepted demo user gets in. Exercises `INV-LOGIN-001`.
- **Preconditions**: Fresh browser context on the home page, logged out (constitution rule 11).
- **What is verified**: After submitting the username and shared password: the browser URL equals the product listing URL, the login form is gone, and no error message was shown.
- **Expected result**: All conditions hold for every variant.
- **Variants**: `1A` `standard_user`. `1B` `problem_user`. `1C` `performance_glitch_user`. `1D` `error_user`. `1E` `visual_user`.
- **Does not cover**: Behavior of the product listing page for each user. `locked_out_user` (`SPEC-LOGERR-007`).

---

### `SPEC-LOGIN-002`: Every submit method works

- **Objective**: Confirm all ways of submitting the form work. Exercises `INV-LOGIN-002`.
- **Preconditions**: Home page, both fields filled with `standard_user` credentials.
- **What is verified**: The browser URL and the presence of an error message after submitting by each method.
- **Expected result**: Each method lands on the product listing URL with no error.
- **Variants**: `2A` click the Login button. `2B` press Enter with focus in the password field. `2C` press Enter with focus in the username field. `2D` press Enter with focus on the Login button. `2E` press Space with focus on the Login button.
- **Does not cover**: Submitting an empty or invalid form (`SPEC-LOGERR`).

---

### `SPEC-LOGIN-003`: Session persists across reload

- **Objective**: Confirm a successful login creates a session for the entered user. Exercises `INV-LOGIN-003`.
- **Preconditions**: Home page, logged out.
- **What is verified**: After login, a session cookie exists whose value is the entered username. After reloading the page, the browser URL still equals the product listing URL and no login form is shown.
- **Expected result**: Both hold.
- **Does not cover**: Session expiry or timeout. Session behavior across browser contexts or tabs (`SPEC-ACCESS-006`, `SPEC-ACCESS-013`).

---

### `SPEC-LOGIN-004`: Login completes within the latency bound

- **Objective**: Confirm no accepted user is left waiting indefinitely, including the user designed to be slow. Exercises `INV-LOGIN-004`.
- **Preconditions**: Home page, logged out.
- **What is verified**: Time from submitting the form until the browser URL equals the product listing URL.
- **Expected result**: Within 10 s for every variant on every browser. The budget is deliberately generous because `performance_glitch_user` is designed to be slow and its delay differs by browser. The exact value lives in a named constant in the test code.
- **Variants**: `4A` `standard_user`. `4B` `performance_glitch_user`.
- **Does not cover**: Performance of the product listing page itself, or load testing.

---

### `SPEC-LOGIN-005`: Password is never leaked

- **Objective**: Confirm credentials are not exposed client-side. Exercises `INV-LOGIN-005`.
- **Preconditions**: Home page, logged out.
- **What is verified**: After typing the password, and again after submitting, the page URL, all cookies, and all local and session storage contain no occurrence of the password.
- **Expected result**: No occurrence found at any checkpoint.
- **Variants**: `5A` successful login (also asserting the product listing URL). `5B` rejected login with a wrong password.
- **Does not cover**: Network-level or server-side handling of the password.

---

### `SPEC-LOGIN-006`: Double-clicking Login is safe

- **Objective**: Confirm an impatient double click does not break the login. Exercises `INV-LOGIN-006`.
- **Preconditions**: Home page, both fields filled with `standard_user` credentials.
- **What is verified**: After double-clicking the Login button: the browser URL, the presence of an error message, and that the product listing page is usable (it can be reloaded and the user stays logged in).
- **Expected result**: The browser URL equals the product listing URL, no error message appears, and the session survives a reload.
- **Does not cover**: Double submission of an invalid form (`SPEC-LOGERR-013`).

---

## 4. Test Environment & Constraints

- The application under test is a public third-party demo site with one shared password. There are no per-test accounts, so tests must never rely on another test's session (constitution rules 5 and 11).
- Every scenario runs on Chromium, Firefox and WebKit (constitution rule 4). The `performance_glitch_user` delay has been observed to differ between browsers, which is why `INV-LOGIN-004` uses a single generous budget.
- Login only reads and sets a session cookie. No server-side data is changed, so scenarios have no ordering constraints.

---

## 5. Implementation Mapping

Each scenario is implemented by the pytest function of the same name in
`testing/tests/test_login.py`
(e.g. `test_SPEC_LOGIN_001`). Variants are parametrized cases of that function. Markers, execution budgets, and gate status are
documented in that file's header, not here.
