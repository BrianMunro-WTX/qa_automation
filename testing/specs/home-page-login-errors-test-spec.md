# Test Specification: Home Page Login Errors & Input Validation

- **Specification ID**: `SPEC-LOGERR`
- **Target Component**: Login form validation and error messages on the Sauce Demo home page (<https://www.saucedemo.com/>)
- **Domain**: UI Testing (`testing/tests/test_login_errors.py`)
- **Status**: Draft. No known violations at drafting time. Related specs: `SPEC-HOME`, `SPEC-LOGIN`, `SPEC-ACCESS`.

---

## 1. System Overview & Architecture

When a login attempt is rejected, the home page stays in place and shows a dismissible error message above the Login button. Messages begin with "Epic sadface:". The messages in use are:

- `Epic sadface: Username is required`
- `Epic sadface: Password is required`
- `Epic sadface: Username and password do not match any user in this service`
- `Epic sadface: Sorry, this user has been locked out.`

The exact wording is part of the user-facing contract and is asserted verbatim. A rejected attempt must never create a session. Two URLs matter throughout this spec:

- **Home page URL**: `https://www.saucedemo.com/`
- **Product listing URL**: `https://www.saucedemo.com/inventory.html`

"Stays on the home page" means the browser URL still equals the home page URL, and "reaches the product listing page" means it equals the product listing URL exactly. This spec covers every way a login can be refused, plus the behavior of the error message itself and how the form recovers.

---

## 2. Invariants

- **`INV-LOGERR-001` (Required fields)**: Submitting with an empty username shall show "Epic sadface: Username is required" (whether or not a password is entered). Submitting with a username but an empty password shall show "Epic sadface: Password is required".
- **`INV-LOGERR-002` (Invalid credentials rejected)**: Submitting a non-empty username and password that do not match an accepted user shall show "Epic sadface: Username and password do not match any user in this service" and keep the browser on the home page URL.
- **`INV-LOGERR-003` (Strict matching)**: Username and password shall match exactly. Differences in case, leading, trailing or internal whitespace, zero-width characters, missing or extra characters, and look-alike characters (for example Cyrillic or full-width letters) shall each cause the attempt to be rejected as in `INV-LOGERR-002`. Whitespace-only values count as entered values, not as empty ones.
- **`INV-LOGERR-004` (Locked-out user)**: Submitting `locked_out_user` with the correct shared password shall show "Epic sadface: Sorry, this user has been locked out." and keep the browser on the home page URL.
- **`INV-LOGERR-005` (No user enumeration)**: A valid username with a wrong password and an unknown username shall produce the identical error message.
- **`INV-LOGERR-006` (No session on failure)**: A rejected attempt shall not create a session, and protected pages shall remain inaccessible afterwards.
- **`INV-LOGERR-007` (Dismissible error)**: The error message shall have a dismiss control. Activating it shall remove the message and leave the form usable.
- **`INV-LOGERR-008` (Accessible error)**: The error message shall be exposed to assistive technology as an alert, and its dismiss control shall have the accessible name "Dismiss error" and be reachable by keyboard.
- **`INV-LOGERR-009` (Input retained)**: After a rejected attempt, the values the user typed shall remain in the fields so they can be corrected.
- **`INV-LOGERR-010` (Recovery)**: After any rejected attempt, a subsequent valid login shall reach the product listing URL and the product listing page shall not show the earlier error.
- **`INV-LOGERR-011` (Hostile input is ordinary data)**: Input containing SQL-like text, HTML or script markup, very long values or non-ASCII characters shall be treated as an ordinary invalid credential. It shall show the standard `INV-LOGERR-002` message, run no script, render no injected markup, and leave the page usable.
- **`INV-LOGERR-012` (Single message)**: Repeated rejected attempts shall show one error message at a time, never a growing stack of messages.
- **`INV-LOGERR-013` (Lock status not leaked)**: The locked-out message shall be shown only when `locked_out_user` is submitted with the correct password. `locked_out_user` with a wrong password shall show the `INV-LOGERR-002` message, and with an empty password shall show "Epic sadface: Password is required".
- **`INV-LOGERR-014` (Error lifecycle)**: An error message shall remain visible while the user edits the fields. It shall be cleared by dismissing it, by reloading the page, or by a successful login.

### 2a. Known Violations

None identified at drafting time.

---

## 3. Test Scenarios

### `SPEC-LOGERR-001`: Both fields empty

- **Objective**: Confirm an empty form is refused. Exercises `INV-LOGERR-001` and `INV-LOGERR-006`.
- **Preconditions**: Fresh home page, both fields empty.
- **What is verified**: The error message text after clicking Login, the URL, and the absence of a session.
- **Expected result**: "Epic sadface: Username is required"; user remains on the home page; no session.
- **Does not cover**: Partially filled forms (`SPEC-LOGERR-002`).

---

### `SPEC-LOGERR-002`: One required field missing

- **Objective**: Confirm each required field is validated. Exercises `INV-LOGERR-001` and `INV-LOGERR-006`.
- **Preconditions**: Fresh home page.
- **What is verified**: The error message text and absence of a session.
- **Expected result**: As listed per variant. User remains on the home page.
- **Variants**: `2A` username `standard_user`, empty password gives "Epic sadface: Password is required". `2B` empty username, password `secret_sauce` gives "Epic sadface: Username is required".
- **Does not cover**: Both fields empty (`SPEC-LOGERR-001`).

---

### `SPEC-LOGERR-003`: Wrong password for a valid user

- **Objective**: Confirm a bad password is rejected. Exercises `INV-LOGERR-002`, `INV-LOGERR-005` and `INV-LOGERR-006`.
- **Preconditions**: Fresh home page.
- **What is verified**: Submitting `standard_user` with an incorrect password. The message text, URL and absence of a session. The message is recorded for comparison in `SPEC-LOGERR-004`.
- **Expected result**: "Epic sadface: Username and password do not match any user in this service"; user remains on the home page; no session.
- **Does not cover**: Password-case and whitespace variants (`SPEC-LOGERR-005`, `SPEC-LOGERR-006`).

---

### `SPEC-LOGERR-004`: Unknown user

- **Objective**: Confirm an unknown username is rejected without revealing that it is unknown. Exercises `INV-LOGERR-002` and `INV-LOGERR-005`.
- **Preconditions**: Fresh home page.
- **What is verified**: Submitting a username that is not in the credentials panel, with the shared password. Message text, URL, absence of a session.
- **Expected result**: The message is identical, character for character, to the one in `SPEC-LOGERR-003`.
- **Does not cover**: Account-lockout after repeated failures (the site has no such feature).

---

### `SPEC-LOGERR-005`: Credentials are case-sensitive

- **Objective**: Confirm matching is case-sensitive. Exercises `INV-LOGERR-003`.
- **Preconditions**: Fresh home page.
- **What is verified**: The message and the URL after submitting each variant.
- **Expected result**: Rejected with the `INV-LOGERR-002` message in every variant.
- **Variants**: `5A` `STANDARD_USER` with `secret_sauce`. `5B` `standard_user` with `SECRET_SAUCE`. `5C` `Standard_User` with `secret_sauce`.
- **Does not cover**: Whitespace handling (`SPEC-LOGERR-006`).

---

### `SPEC-LOGERR-006`: Whitespace is not trimmed

- **Objective**: Confirm surrounding whitespace is significant. Exercises `INV-LOGERR-003`.
- **Preconditions**: Fresh home page.
- **What is verified**: The message and the URL after submitting each variant.
- **Expected result**: Rejected with the `INV-LOGERR-002` message in every variant.
- **Variants**: `6A` leading space before the username. `6B` trailing space after the username. `6C` trailing space after the password. `6D` whitespace-only username with the correct password. `6E` valid username with a whitespace-only password. `6F` an internal space in the username (`standard user`). `6G` a zero-width character appended to the username.
- **Does not cover**: Tabs and newlines (the fields cannot hold them).

---

### `SPEC-LOGERR-007`: Locked-out user is refused

- **Objective**: Confirm the locked-out demo user cannot log in, and that lock status is not leaked. Exercises `INV-LOGERR-004`, `INV-LOGERR-006` and `INV-LOGERR-013`.
- **Preconditions**: Fresh home page.
- **What is verified**: Message text, URL and absence of a session after submitting `locked_out_user` in each variant.
- **Expected result**: As listed per variant; the browser stays on the home page URL and no session exists.
- **Variants**: `7A` correct password `secret_sauce` gives "Epic sadface: Sorry, this user has been locked out." `7B` a wrong password gives the `INV-LOGERR-002` message. `7C` an empty password gives "Epic sadface: Password is required".
- **Does not cover**: Unlocking the account (the site offers no way to).

---

### `SPEC-LOGERR-008`: Error message can be dismissed

- **Objective**: Confirm the user can clear the message. Exercises `INV-LOGERR-007`.
- **Preconditions**: Home page with an error shown (from an empty submit).
- **What is verified**: Activating the dismiss control, then the presence of the message and the state of the form.
- **Expected result**: The message is gone, the form is still present and a subsequent submit works.
- **Does not cover**: Auto-dismiss behavior (the message does not time out).

---

### `SPEC-LOGERR-009`: Error message is accessible

- **Objective**: Confirm the error is perceivable to assistive technology users. Exercises `INV-LOGERR-008`.
- **Preconditions**: Home page with an error shown.
- **What is verified**: The message is exposed with the alert role. The dismiss control is found by the name "Dismiss error". The dismiss control can be reached with the Tab key from the password field and activated with the keyboard.
- **Expected result**: All three hold.
- **Does not cover**: Screen-reader announcement timing.

---

### `SPEC-LOGERR-010`: Typed values are retained after rejection

- **Objective**: Confirm users do not have to retype everything. Exercises `INV-LOGERR-009`.
- **Preconditions**: Fresh home page.
- **What is verified**: Field contents after a rejected attempt with `standard_user` and a wrong password.
- **Expected result**: The username field still holds `standard_user` and the password field still holds the entered (masked) value.
- **Does not cover**: Browser autofill or password-manager behavior.

---

### `SPEC-LOGERR-011`: Recovery after an error

- **Objective**: Confirm a user can fix their mistake and continue. Exercises `INV-LOGERR-010`.
- **Preconditions**: Home page after a rejected attempt.
- **What is verified**: Correcting the failing field and submitting again.
- **Expected result**: The browser URL equals the product listing URL and no error message is shown there.
- **Variants**: `11A` recover after "Username is required". `11B` recover after "Password is required". `11C` recover after wrong password. `11D` recover after dismissing the error first.
- **Does not cover**: Recovery after the locked-out message (the user can never succeed).

---

### `SPEC-LOGERR-012`: Hostile and unusual input

- **Objective**: Confirm odd input is handled as plain invalid credentials. Exercises `INV-LOGERR-011`.
- **Preconditions**: Fresh home page. Script execution is observable (for example a dialog listener or a page flag).
- **What is verified**: Message text, URL, absence of a session, that no script ran and no dialog opened, and that the form is still usable afterwards.
- **Expected result**: The `INV-LOGERR-002` message in every variant and none of the other effects.
- **Variants**: `12A` SQL-like text (for example a tautology with a comment marker). `12B` a script tag. `12C` an HTML tag with an event handler. `12D` 500-character username and password. `12E` non-ASCII text (accented letters, emoji, right-to-left text). `12F` 10,000-character username and password.
- **Does not cover**: Penetration testing of the server.

---

### `SPEC-LOGERR-013`: Repeated failures show a single message

- **Objective**: Confirm errors do not accumulate. Exercises `INV-LOGERR-012`.
- **Preconditions**: Fresh home page.
- **What is verified**: The number of error messages visible after three consecutive rejected submissions, one using the Enter key.
- **Expected result**: Exactly one message is visible each time, showing the latest error.
- **Does not cover**: Rate limiting (the site has none).

---

### `SPEC-LOGERR-014`: Near-miss usernames are rejected

- **Objective**: Confirm only the exact username is accepted. Exercises `INV-LOGERR-003`.
- **Preconditions**: Fresh home page.
- **What is verified**: The message, URL and absence of a session after submitting each variant with the correct shared password.
- **Expected result**: Rejected with the `INV-LOGERR-002` message in every variant.
- **Variants**: `14A` a prefix of a real username (`standard_use`). `14B` a real username with an extra character (`standard_user1`). `14C` a real username with one Cyrillic look-alike letter. `14D` a real username written in full-width characters.
- **Does not cover**: Case and whitespace differences (`SPEC-LOGERR-005`, `SPEC-LOGERR-006`).

---

### `SPEC-LOGERR-015`: Error message lifecycle

- **Objective**: Confirm when the error message stays and when it goes. Exercises `INV-LOGERR-014`.
- **Preconditions**: Home page with an error shown (from an empty submit).
- **What is verified**: Whether the message is present after each action.
- **Expected result**: As listed per variant.
- **Variants**: `15A` typing into a field leaves the message visible. `15B` reloading the page removes the message and leaves the form empty. `15C` a successful login after the error reaches the product listing URL with no message shown.
- **Does not cover**: Dismissing the message (`SPEC-LOGERR-008`).

---
## 4. Test Environment & Constraints

- The application under test is a public third-party demo site. It cannot be changed, so any real defect found is recorded under constitution rule 9, not fixed.
- Every scenario runs on Chromium, Firefox and WebKit (constitution rule 4).
- Rejected logins have no server-side effect and the site has no lockout or rate limiting, so scenarios can run in any order and repeatedly.
- Look-alike and zero-width characters are written as explicit Unicode escapes in the test code so they cannot be silently normalized by an editor.
- Error message wording is asserted exactly. If the site changes its wording, that is a spec change, not a test tweak.

---

## 5. Implementation Mapping

Each scenario is implemented by the pytest function of the same name in
`testing/tests/test_login_errors.py`
(e.g. `test_SPEC_LOGERR_001`). Variants are parametrized cases of that function. Markers, execution budgets, and gate status are
documented in that file's header, not here.
