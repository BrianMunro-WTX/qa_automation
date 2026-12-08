# Test Specification: Home Page Content & Presentation

- **Specification ID**: `SPEC-HOME`
- **Target Component**: Sauce Demo home page (the login page served at the site root, <https://www.saucedemo.com/>)
- **Domain**: UI Testing (`testing/tests/test_home_page_content.py`)
- **Status**: Draft. No known violations at drafting time. Related specs: `SPEC-LOGIN`, `SPEC-LOGERR`, `SPEC-ACCESS`.

---

## 1. System Overview & Architecture

The home page of Sauce Demo is the login page. It is the first thing every user and every test sees, so everything else depends on it being present, readable and usable. It is a single-page web app that shows the "Swag Labs" brand, a login form (username, password, Login button), and a panel that lists the accepted demo usernames and the shared password.

This spec covers what the page *is*: its content, structure, accessibility and layout. Logging in is covered by `SPEC-LOGIN`, rejected logins by `SPEC-LOGERR`, and session and URL behavior by `SPEC-ACCESS`.

---

## 2. Invariants

- **`INV-HOME-001` (Loads securely)**: Requesting the site root shall load the home page over HTTPS, and a plain-HTTP request to the site root shall end up on HTTPS.
- **`INV-HOME-002` (Branding)**: The page title shall be "Swag Labs" and the "Swag Labs" brand name shall be visible on the page.
- **`INV-HOME-003` (Complete login form)**: The page shall present exactly one login form containing a username field, a password field and a submit button labelled "Login". The fields shall show the placeholders "Username" and "Password".
- **`INV-HOME-004` (Clean first view)**: On first load, both fields shall be empty and no error message shall be shown.
- **`INV-HOME-005` (Password masked)**: Characters typed into the password field shall not be displayed as readable text.
- **`INV-HOME-006` (Credentials hint panel)**: The page shall list exactly these accepted usernames, in this order: `standard_user`, `locked_out_user`, `problem_user`, `performance_glitch_user`, `error_user`, `visual_user`. It shall also show the shared password for all users.
- **`INV-HOME-007` (Keyboard order)**: Pressing Tab from the top of a freshly loaded page shall move focus through the username field, the password field and the Login button, in that order. Pressing Shift+Tab from the Login button shall move focus back through the same controls in reverse.
- **`INV-HOME-008` (Accessible names)**: The form, the username field, the password field and the Login button shall each expose an accessible name ("Login", "Username", "Password", "Login"). The main content shall be exposed as a main landmark.
- **`INV-HOME-009` (Responsive layout)**: At very small phone, phone (portrait and landscape), tablet and desktop viewport sizes, the form and Login button shall be visible and the page shall not require horizontal scrolling.
- **`INV-HOME-010` (Document metadata)**: The document language shall be English, the viewport meta setting shall make the page scale to device width, and the page shall declare a favicon.
- **`INV-HOME-011` (Clean, fast load)**: Loading the home page shall produce no browser console errors or warnings and no failed requests (HTTP 4xx/5xx or aborted), and the page shall finish loading within 10 s.
- **`INV-HOME-012` (No-JavaScript fallback)**: With JavaScript disabled, the page shall tell the user "You need to enable JavaScript to run this app." instead of showing a blank page.

### 2a. Known Violations

None identified at drafting time.

---

## 3. Test Scenarios

### `SPEC-HOME-001`: Home page loads securely

- **Objective**: Establish that the home page is reachable and served over HTTPS. Exercises `INV-HOME-001`.
- **Preconditions**: Fresh browser context, no session (constitution rule 11).
- **What is verified**: The final URL after requesting the root, and the response status.
- **Expected result**: The page loads successfully on an HTTPS URL for the site root.
- **Variants**: `1A` request the HTTPS root directly. `1B` request the plain-HTTP root and expect the final URL to be HTTPS.
- **Does not cover**: Certificate details or other security headers. Behavior of paths other than the root (see `SPEC-ACCESS`).

---

### `SPEC-HOME-002`: Branding and title

- **Objective**: Confirm the page identifies itself correctly. Exercises `INV-HOME-002`.
- **Preconditions**: Home page freshly loaded.
- **What is verified**: The document title, and the visibility and text of the brand name.
- **Expected result**: Title is "Swag Labs" and the brand name "Swag Labs" is visible.
- **Does not cover**: Logo styling, colors and fonts (visual regression is out of scope for this suite).

---

### `SPEC-HOME-003`: Login form is complete and initially clean

- **Objective**: Confirm the form has everything a user needs and starts empty. Exercises `INV-HOME-003` and `INV-HOME-004`.
- **Preconditions**: Home page freshly loaded.
- **What is verified**: One login form is present. The username field, password field and submit button are visible and enabled. Placeholders read "Username" and "Password". The button reads "Login". Both fields are empty. No error message is present.
- **Expected result**: All conditions hold.
- **Does not cover**: What happens when the form is submitted (`SPEC-LOGIN`, `SPEC-LOGERR`).

---

### `SPEC-HOME-004`: Password field masks input

- **Objective**: Confirm typed passwords are not displayed. Exercises `INV-HOME-005`.
- **Preconditions**: Home page freshly loaded.
- **What is verified**: After typing into the password field, the field masks its content. The username field, by contrast, shows plain text.
- **Expected result**: Password content is masked; username content is readable.
- **Does not cover**: Whether the password is stored or transmitted securely (`SPEC-LOGIN`, `INV-LOGIN-005`).

---

### `SPEC-HOME-005`: Credentials hint panel content

- **Objective**: Confirm the demo credentials panel tells users what they can log in with. Exercises `INV-HOME-006`.
- **Preconditions**: Home page freshly loaded.
- **What is verified**: The panel heading for usernames, the six usernames in order, the password heading and the password value shown.
- **Expected result**: The list equals the six usernames in `INV-HOME-006`, in order, with no extras. The shared password shown is the one that the valid-login scenarios use.
- **Does not cover**: Whether each listed credential actually works (`SPEC-LOGIN-001`, `SPEC-LOGERR-007`).

---

### `SPEC-HOME-006`: Keyboard focus order

- **Objective**: Confirm the page can be operated without a mouse. Exercises `INV-HOME-007`.
- **Preconditions**: Home page freshly loaded, no element focused.
- **What is verified**: The element focused after each of three key presses.
- **Expected result**: Focus lands on the username field, then the password field, then the Login button (forward), and on the password field, then the username field (reverse from the Login button).
- **Variants**: `6A` Tab forward from the top of the page. `6B` Shift+Tab backward starting on the Login button.
- **Does not cover**: Submitting with the keyboard (`SPEC-LOGIN-002`). Focus order after an error appears (`SPEC-LOGERR-009`).

---

### `SPEC-HOME-007`: Accessible names and landmarks

- **Objective**: Confirm assistive technology can identify the form and its controls. Exercises `INV-HOME-008`.
- **Preconditions**: Home page freshly loaded.
- **What is verified**: The form, both fields and the button are findable by their accessible names. A main landmark exists.
- **Expected result**: Each control is exposed with the names in `INV-HOME-008`, and one main landmark is present.
- **Does not cover**: A full WCAG audit (contrast, zoom, screen-reader reading order).

---

### `SPEC-HOME-008`: Responsive layout

- **Objective**: Confirm the page is usable at common viewport sizes. Exercises `INV-HOME-009`.
- **Preconditions**: Home page freshly loaded at the stated viewport.
- **What is verified**: The form fields and Login button are visible without scrolling horizontally, and the page content width does not exceed the viewport width.
- **Expected result**: Both conditions hold at every variant size.
- **Variants**: `8A` phone 375x667. `8B` tablet 768x1024. `8C` desktop 1920x1080. `8D` very small phone 320x568. `8E` phone in landscape 667x375.
- **Does not cover**: Pixel-perfect rendering, live orientation changes, or touch gestures.

---

### `SPEC-HOME-009`: Document metadata

- **Objective**: Confirm basic page metadata is correct. Exercises `INV-HOME-010`.
- **Preconditions**: Home page freshly loaded.
- **What is verified**: The document language, the viewport meta setting, and the favicon declaration (and that the favicon resource loads).
- **Expected result**: Language is English, viewport scales to device width, and the favicon is declared and loads.
- **Does not cover**: SEO metadata, social-sharing tags.

---

### `SPEC-HOME-010`: Clean and fast page load

- **Objective**: Confirm the page loads without hidden errors. Exercises `INV-HOME-011`.
- **Preconditions**: Fresh browser context, with console messages and network responses observed from before the page is requested.
- **What is verified**: Console messages of level error or warning, every response with status 400 or above, every failed or aborted request, and the time until the page has loaded.
- **Expected result**: No console errors or warnings, no failed requests, and loading completes within 10 s (the exact value lives in a named constant in the test code).
- **Does not cover**: Detailed performance metrics, or behavior on slow networks.

---

### `SPEC-HOME-011`: No-JavaScript fallback message

- **Objective**: Confirm users without JavaScript are told why the page is empty. Exercises `INV-HOME-012`.
- **Preconditions**: Fresh browser context created with JavaScript disabled.
- **What is verified**: The visible text of the page.
- **Expected result**: The page shows "You need to enable JavaScript to run this app." and no login form.
- **Does not cover**: Behavior of the app with JavaScript enabled (all other scenarios).

---

## 4. Test Environment & Constraints

- The application under test is a public third-party demo site. It cannot be changed, so any real defect found is recorded under constitution rule 9, not fixed.
- Every scenario runs on Chromium, Firefox and WebKit (constitution rule 4). Differences between browsers are defects to record, not reasons to exclude a browser.
- These scenarios are read-only (they never submit the form), so they have no ordering constraints and may run in any order.
- Viewport sizes in `SPEC-HOME-008` and the JavaScript setting in `SPEC-HOME-011` are set per browser context and do not leak into other tests (constitution rule 5).

---

## 5. Implementation Mapping

Each scenario is implemented by the pytest function of the same name in
`testing/tests/test_home_page_content.py`
(e.g. `test_SPEC_HOME_001`). Variants are parametrized cases of that function. Markers, execution budgets, and gate status are
documented in that file's header, not here.
