# Spec Template

Copy to `testing/specs/<component>-test-spec.md`, replace every `<...>` placeholder, and delete the HTML comments from the copy. Optional sections may be deleted; all others are required. The template scaffolds structure and does not restate the constitution. Read rules 3 and 9 in [constitution.md](../constitution.md) before writing.

---

```markdown
# Test Specification: <Component / Behavior Under Test>

- **Specification ID**: `SPEC-<AREA>`  <!-- short uppercase mnemonic; all scenario and invariant IDs use this prefix -->
- **Target Component**: <page, feature or service under test, e.g. the login page at />
- **Domain**: <test domain and file, e.g. UI Testing (`testing/tests/test_<component>.py`)>
- **Status**: <Draft | Proposed | Implemented. If any invariant is currently violated by a real defect, name the invariant and link the tracking item here (rule 9). Example: Implemented. Known issue: `INV-XXX-000` is currently violated, tracked by [Bug NNNNNN](<url>).>

---

## 1. System Overview & Architecture

<!-- Just enough context for a reader to understand WHY each invariant is testable and what it protects. -->

<Describe the component under test, its role in the application, and the user-facing behavior the tests will exercise.>

---

## 2. Invariants

<!-- Normative pass/fail criteria. Stable IDs `INV-<AREA>-NNN`, numbered from 001. Stated as "shall/must" so a test can falsify them. Never deleted; if superseded, mark it so. A known violation keeps its invariant and gains a "Known violation" note with owner and tracking ID (rule 9). -->

- **`INV-<AREA>-001` (<Short Name>)**: <The property that must always hold, stated so a test can falsify it.>
- **`INV-<AREA>-002` (<Short Name>)**: <...>

### 2a. Known Violations

- **`KV-<AREA>-001` (<Invariant>)**: <Description of the violation>
  - <Link to bug or backlog item>

---

## 3. Test Scenarios

<!-- One subsection per scenario, ID `SPEC-<AREA>-NNN`. Numbers are stable and never reused. Each scenario maps to exactly one pytest function of the same ID. "Does not cover" is required. -->

### `SPEC-<AREA>-001`: <Scenario Name>

- **Objective**: <what this establishes, and which invariants it exercises (`INV-...`)>
- **Preconditions**: <state the application must be in; include ordering constraints>
- **What is verified**: <the concrete observations/assertions>
- **Expected result**: <pass criteria, including tolerated deviations and their rationale>
- **Does not cover**: <related behavior deliberately left to another scenario>

---

### `SPEC-<AREA>-002`: <Scenario Name>

- **Objective**: <...>
- **Preconditions**: <...>
- **What is verified**: <...>
- **Expected result**: <...>
- **Known failure**: <current behavior and violated invariant, if currently failing>  <!-- delete if N/A -->
- **Does not cover**: <...>

<!-- For variants, prefer a "Variants" field over separate IDs: `2A` <description>, `2B` <description>, each with its expected result. -->

---

## 4. Test Environment & Constraints (optional)

<!-- Realities of the environment: test accounts, rate limits, browser limits, timing budgets, ordering constraints, required fixtures. -->

- <constraint, with the reason it exists>

---

## 5. Implementation Mapping

Each scenario is implemented by the pytest function of the same name in
`<path to test file, e.g. testing/tests/test_<component>.py>`
(e.g. `test_SPEC_<AREA>_001`). Markers, execution budgets, and gate status are
test-harness details documented in that file's header, not here.
```
