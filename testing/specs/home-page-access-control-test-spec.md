# Test Specification: Home Page Access Control, Sessions & Navigation

- **Specification ID**: `SPEC-ACCESS`
- **Target Component**: Session handling and routing around the Sauce Demo home page (<https://www.saucedemo.com/>)
- **Domain**: UI Testing (`testing/tests/test_access_control.py`)
- **Status**: Draft. Known issues: `INV-ACCESS-008` and `INV-ACCESS-010` are currently violated, tracked by ADO [Bug 10001](https://dev.azure.com/your-org/your-project/_workitems/edit/10001) and ADO [Bug 10002](https://dev.azure.com/your-org/your-project/_workitems/edit/10002), owned by the Security team. Related specs: `SPEC-HOME`, `SPEC-LOGIN`, `SPEC-LOGERR`.

---

## 1. System Overview & Architecture

The home page is the gate to the rest of the application. Pages other than the home page (product listing, cart, checkout, product detail) require a session. A visitor without one who requests a protected page directly is shown the login form with an error message that names the page they tried to reach, for example "Epic sadface: You can only access '/inventory.html' when you are logged in." A session is a browser cookie holding the username. Logging out is done from the menu on the product listing page and returns the user to the home page. Requesting a path that does not exist returns an HTTP 404.

Two URLs matter throughout this spec:

- **Home page URL**: `https://www.saucedemo.com/`
- **Product listing URL**: `https://www.saucedemo.com/inventory.html`

"Reaches the product listing page" always means the browser's URL equals the product listing URL exactly.

This spec covers the home page as a boundary: who gets past it, how users return to it, and how the root URL behaves. Form content is in `SPEC-HOME`, successful logins in `SPEC-LOGIN` and rejected logins in `SPEC-LOGERR`.

---

## 2. Invariants

- **`INV-ACCESS-001` (Protected pages are gated)**: A visitor with no session who requests a protected page directly shall not be shown that page's content. The login form shall be shown instead, together with the error "Epic sadface: You can only access '<page path>' when you are logged in." naming the requested page.
- **`INV-ACCESS-002` (Login after a blocked request)**: After being blocked on a protected page, logging in with valid credentials shall succeed and reach the product listing URL.
- **`INV-ACCESS-003` (Logout returns home)**: Logging out shall return the browser to the home page URL with empty login fields, and shall end the session.
- **`INV-ACCESS-004` (No access after logout)**: After logout, navigating Back in browser history shall not display protected content. The login form with the `INV-ACCESS-001` message shall be shown instead.
- **`INV-ACCESS-005` (Repeatable login)**: A user shall be able to log out and log in again, as the same user or a different accepted user, and reach the product listing URL each time.
- **`INV-ACCESS-006` (Sessions are isolated)**: A session in one browser context shall not grant access in another, separate browser context.
- **`INV-ACCESS-007` (Root URL tolerant)**: Requesting the home page URL with a query string or a fragment shall still display the home page login form.
- **`INV-ACCESS-008` (Logged-in users skip the login page)**: Requesting the home page URL while a session exists shall take the user to the product listing URL and shall not show the login form. *Known violation: `KV-ACCESS-001`.*
- **`INV-ACCESS-009` (Home visit keeps the session)**: Requesting the home page URL while a session exists shall not end that session.
- **`INV-ACCESS-010` (Session cannot be forged)**: Setting the session cookie by hand to an accepted username, without authenticating, shall not grant access to protected pages. *Known violation: `KV-ACCESS-002`.*
- **`INV-ACCESS-011` (Forged invalid sessions rejected)**: Setting the session cookie by hand to the locked-out username or to an unknown value shall not grant access to protected pages.
- **`INV-ACCESS-012` (Session loss is honored)**: If the session cookie is removed while the user is on a protected page, the next request for a protected page shall be blocked as in `INV-ACCESS-001`.
- **`INV-ACCESS-013` (Session is shared across tabs, and so is logout)**: Two tabs in the same browser context share one session. Logging out in one tab shall block protected pages in the other tab on its next request.
- **`INV-ACCESS-014` (Unknown paths)**: Requesting a path that does not exist shall return HTTP 404 and shall not display any protected content.

### 2a. Known Violations

- **`KV-ACCESS-001` (`INV-ACCESS-008`)**: When a session exists, requesting the home page URL shows the login form instead of taking the user to the product listing page. The user appears logged out while the session is still active. Observed on Chromium, Firefox and WebKit.
  - Owner: Security team. Tracking: ADO [Bug 10001](https://dev.azure.com/your-org/your-project/_workitems/edit/10001), in the backlog. Affects `SPEC-ACCESS-008`, which is tagged `gate_nonblocking`.
- **`KV-ACCESS-002` (`INV-ACCESS-010`)**: The session is a plain cookie holding the username, so anyone who sets `session-username` to an accepted username by hand gets full access without a password. Observed on Chromium, Firefox and WebKit. Forged locked-out and unknown values are correctly rejected (`INV-ACCESS-011`).
  - Owner: Security team. Tracking: ADO [Bug 10002](https://dev.azure.com/your-org/your-project/_workitems/edit/10002), in the backlog. Affects `SPEC-ACCESS-010`, which is tagged `gate_nonblocking`.

---

## 3. Test Scenarios

### `SPEC-ACCESS-001`: Protected pages are blocked when logged out

- **Objective**: Confirm the gate holds for every protected page. Exercises `INV-ACCESS-001`.
- **Preconditions**: Fresh browser context, no session (constitution rule 11).
- **What is verified**: After requesting the page directly: the login form is displayed, protected content (for example the product list or cart contents) is absent, and the error message names the requested page path.
- **Expected result**: All three hold for every variant.
- **Variants**: `1A` the product listing page. `1B` the cart page. `1C` checkout step one. `1D` a product detail page.
- **Does not cover**: Checkout steps beyond step one. Paths that do not exist (`SPEC-ACCESS-014`).

---

### `SPEC-ACCESS-002`: Login after a blocked deep link

- **Objective**: Confirm a blocked user can still sign in and continue. Exercises `INV-ACCESS-002`.
- **Preconditions**: Browser blocked on the product listing page request (`SPEC-ACCESS-001` state), no session.
- **What is verified**: Logging in as `standard_user` from that state.
- **Expected result**: The browser URL equals the product listing URL and no error is shown.
- **Does not cover**: Returning the user to a deep link other than the product listing page.

---

### `SPEC-ACCESS-003`: Logout returns to a clean home page

- **Objective**: Confirm logout ends the session and returns home. Exercises `INV-ACCESS-003`.
- **Preconditions**: Logged in as `standard_user` on the product listing page.
- **What is verified**: After choosing Logout from the menu: the browser URL equals the home page URL, both login fields are empty, and no session cookie remains.
- **Expected result**: All three hold.
- **Does not cover**: Menu contents other than the logout action.

---

### `SPEC-ACCESS-004`: Back button after logout does not expose protected pages

- **Objective**: Confirm history navigation cannot bypass logout. Exercises `INV-ACCESS-004`.
- **Preconditions**: Logged in, then logged out (`SPEC-ACCESS-003` state).
- **What is verified**: After navigating Back, protected content is not displayed, the login form is shown, and the error names the product listing page.
- **Expected result**: All three hold.
- **Does not cover**: Forward navigation, or caching headers.

---

### `SPEC-ACCESS-005`: Log in again after logout

- **Objective**: Confirm the login cycle is repeatable. Exercises `INV-ACCESS-005`.
- **Preconditions**: Fresh home page.
- **What is verified**: Log in, log out, log in again. After each login the browser URL equals the product listing URL. No stale error message or stale field values from earlier steps.
- **Expected result**: Every login reaches the product listing URL.
- **Variants**: `5A` same user twice (`standard_user`). `5B` `standard_user` then `problem_user`.
- **Does not cover**: Concurrent sessions.

---

### `SPEC-ACCESS-006`: Sessions do not cross browser contexts

- **Objective**: Confirm one browser context's login does not leak into another. Exercises `INV-ACCESS-006`.
- **Preconditions**: Two separate browser contexts in the same browser. Context A is logged in. Context B is fresh.
- **What is verified**: In context B, directly requesting the product listing page.
- **Expected result**: Context B is blocked as in `SPEC-ACCESS-001`. Context A is unaffected.
- **Does not cover**: Cross-browser behavior (every scenario already runs on all three browsers).

---

### `SPEC-ACCESS-007`: Root URL variants

- **Objective**: Confirm the home page tolerates common URL forms. Exercises `INV-ACCESS-007`.
- **Preconditions**: Fresh browser context.
- **What is verified**: The login form is displayed and usable after each request.
- **Expected result**: The login form is visible in every variant and a valid login from it reaches the product listing URL.
- **Variants**: `7A` root with a query string. `7B` root with a fragment. `7C` root with a trailing slash and a query string.
- **Does not cover**: Other paths such as the application's `index.html`.

---

### `SPEC-ACCESS-008`: Home page URL while logged in

- **Objective**: Confirm a logged-in user is not shown the login page again. Exercises `INV-ACCESS-008`.
- **Preconditions**: Logged in as `standard_user` on the product listing page.
- **What is verified**: After requesting the home page URL: the browser URL and whether the login form is displayed.
- **Expected result**: The browser URL equals the product listing URL and no login form is displayed.
- **Known failure**: The login form is displayed and the URL stays at the home page URL. `INV-ACCESS-008` is violated (`KV-ACCESS-001`). Test is tagged `gate_nonblocking`.
- **Does not cover**: Whether the session survives the visit (`SPEC-ACCESS-009`). Back-button navigation to the home page after login.

---

### `SPEC-ACCESS-009`: Home page visit keeps the session

- **Objective**: Confirm visiting the home page does not end an existing session. Exercises `INV-ACCESS-009`.
- **Preconditions**: Logged in as `standard_user` on the product listing page.
- **What is verified**: After requesting the home page URL and then requesting the product listing page directly: the session cookie is still present, and the product listing page is displayed without a login prompt.
- **Expected result**: Both hold. This scenario is deliberately independent of `SPEC-ACCESS-008` so it still passes while that scenario is a known failure.
- **Does not cover**: What the home page displays during the visit (`SPEC-ACCESS-008`).

---

### `SPEC-ACCESS-010`: Hand-made session cookie is not accepted

- **Objective**: Confirm a user cannot skip authentication by creating the session cookie themselves. Exercises `INV-ACCESS-010`.
- **Preconditions**: Fresh browser context, no session.
- **What is verified**: After setting the session cookie to `standard_user` by hand and requesting the product listing page directly: the login form is displayed with the `INV-ACCESS-001` message, and protected content is absent.
- **Expected result**: Access is denied.
- **Known failure**: The product listing page is displayed with full access. `INV-ACCESS-010` is violated (`KV-ACCESS-002`). Test is tagged `gate_nonblocking`.
- **Does not cover**: Cookie attributes (HttpOnly, Secure, SameSite), session expiry, or other cookie tampering.

---

### `SPEC-ACCESS-011`: Forged invalid session values are rejected

- **Objective**: Confirm the app at least rejects session values that cannot belong to a logged-in user. Exercises `INV-ACCESS-011`.
- **Preconditions**: Fresh browser context, no session.
- **What is verified**: After setting the session cookie by hand and requesting the product listing page directly: the login form is displayed with the `INV-ACCESS-001` message, and protected content is absent.
- **Expected result**: Access is denied in every variant.
- **Variants**: `11A` cookie set to `locked_out_user`. `11B` cookie set to an unknown value.
- **Does not cover**: Cookie set to an accepted username (`SPEC-ACCESS-010`).

---

### `SPEC-ACCESS-012`: Removing the session cookie ends access

- **Objective**: Confirm access depends on the session being present. Exercises `INV-ACCESS-012`.
- **Preconditions**: Logged in as `standard_user` on the product listing page.
- **What is verified**: After removing all cookies from the browser context and reloading the page: protected content is absent, the login form is displayed with the `INV-ACCESS-001` message.
- **Expected result**: All hold.
- **Does not cover**: Cookie expiry by time.

---

### `SPEC-ACCESS-013`: Logout in one tab ends the session in another tab

- **Objective**: Confirm one session is shared by tabs and that logout applies to both. Exercises `INV-ACCESS-013`.
- **Preconditions**: Logged in as `standard_user` in tab 1. A second tab in the same context.
- **What is verified**: Tab 2 can display the product listing page without logging in. After logging out in tab 1, reloading tab 2 shows the login form with the `INV-ACCESS-001` message and no protected content.
- **Expected result**: Both hold. Both tabs are closed on every outcome.
- **Does not cover**: Tabs in different browser contexts (`SPEC-ACCESS-006`). Live push of logout to an already-open tab without a reload.

---

### `SPEC-ACCESS-014`: Unknown path returns 404

- **Objective**: Confirm nonexistent paths are handled cleanly and expose nothing. Exercises `INV-ACCESS-014`.
- **Preconditions**: Fresh browser context, no session.
- **What is verified**: The HTTP status and displayed content when requesting a path that does not exist.
- **Expected result**: Status is 404 and no protected content is displayed.
- **Does not cover**: The look and wording of the 404 page. The site currently serves a blank page and the spec does not require anything more.

---

## 4. Test Environment & Constraints

- The application under test is a public third-party demo site. It cannot be changed, so any real defect found is recorded under constitution rule 9, not fixed.
- Every scenario runs on Chromium, Firefox and WebKit (constitution rule 4).
- Scenarios that need a session create it themselves in an isolated context and discard the context afterwards (constitution rules 5 and 11). No scenario relies on another having run.
- Logout is reached through the menu on the product listing page. That interaction is performed by an inventory page object, which is outside this spec's scope.
- `SPEC-ACCESS-006` needs two contexts in a single test, and `SPEC-ACCESS-013` needs two tabs. All must be closed on every outcome.
- Scenarios that set cookies by hand do so through the browser context, never by editing page code.

---

## 5. Implementation Mapping

Each scenario is implemented by the pytest function of the same name in
`testing/tests/test_access_control.py`
(e.g. `test_SPEC_ACCESS_001`). Variants are parametrized cases of that function. Markers, execution budgets, and gate status are
documented in that file's header, not here.
