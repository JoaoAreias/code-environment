# Adopt SDD Ideas Tasks

## Execution Protocol (MANDATORY -- do not skip)

Implement these tasks with the `spec-driven` skill: **activate it by name and follow its Execute flow and Critical Rules.** Do not search for skill files by filesystem path. The skill is the source of truth for the full flow (Execution Approval, per-task cycle, sub-agent delegation, adequacy review, Verifier, discrimination sensor).

**Do not start before Execution Approval:** a `/spec-review` ran, its Findings have Dispositions, and the human said to execute.

**If the skill cannot be activated, STOP and tell the user - do not proceed without it.**

---

**Spec**: `.specs/features/adopt-sdd-ideas/spec.md`
**Design**: `.specs/features/adopt-sdd-ideas/design.md`
**Grilling Record**: `.specs/decisions/adopt-sdd-ideas.md`
**Status**: In Progress

---

## Test Coverage Matrix

> Generated from codebase, project guidelines, and spec - confirm before Execute. Guidelines found: none (no `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING*` or test config); D-grill-in-spec-driven.38 sets the test strategy, and the five existing files under `tests/` were sampled.

| Code Layer | Required Test Type | Proof type | Location Pattern | Run Command |
| ---------- | ------------------ | ---------- | ---------------- | ----------- |
| Scripts (`skills/spec-driven/scripts/*.py`) | integration (`unittest`, fixture repository in a temp dir, script run as a subprocess) | test | `tests/test_*.py`, fixtures in `tests/fixtures/<case>/` | `python3 -m unittest discover -s tests` |
| Installer and renderer (`install.sh`, `render-adapters.js`) | integration (`unittest`, temp `CLAUDE_CONFIG_DIR` and `OPENCODE_CONFIG_DIR`) | test | `tests/test_install.py` | `python3 -m unittest discover -s tests` |
| Skill and agent prose (`skills/**/*.md`, `agents/*.md`, `README.md`) | inspect | inspect | `validation.md` Scenario-Anchored table, one row per `inspect` Scenario | build gate only |

Fixture rule (D-grill-in-spec-driven.38): sample specs and reports are files under `tests/fixtures/<case>/`, copied in by `tests/fixtures.py`; no test function contains sample Scenario text. A sample test is stored as `<name>.py.txt`, which `is_test_path` rejects, and `build_repo` drops the `.txt` suffix when it copies the file, so sample tests are never scanned as this repository's own tests (spec-review-1 SR1-F1). T1 makes that change to `tests/fixtures.py`.

## Gate Check Commands

> Generated from codebase - confirm before Execute.

| Gate Level | When to Use | Command |
| ---------- | ----------- | ------- |
| Quick | After tasks with unit tests only | not used: this repository has no unit-only tests |
| Full | After tasks with integration tests | `python3 -m unittest discover -s tests && python3 skills/spec-driven/scripts/validate_scenarios.py adopt-sdd-ideas --root . --only <the task's test Scenario IDs> --since HEAD` |
| Build | After phase completion, or for a Task with only `inspect` Scenarios | `bash -n install.sh && node --check render-adapters.js && python3 -m py_compile skills/spec-driven/scripts/*.py && python3 -m unittest discover -s tests && python3 skills/spec-driven/scripts/validate_spec.py adopt-sdd-ideas --root . && python3 skills/spec-driven/scripts/validate_tasks.py adopt-sdd-ideas --root .` |

---

## Tickets

### K1: Retire a Scenario and check unchanged-behavior criteria
**Delivers**: A Scenario marked retired needs no proof, a test still claiming it is reported by name, and criteria under Unchanged Behavior are checked like any other.
**Covers**: XSPEC-01, XSPEC-02, UNCH-02 · XSPEC-01.S1, XSPEC-02.S1, UNCH-02.S1
**Blocked by**: none
**Tasks**: T1, T2, T3

### K2: Check every feature's tests, by ID and text
**Delivers**: One command checks the test Scenarios of every feature; two features may use the same Scenario ID without a wrong result, and breaks older than the base commit only warn.
**Covers**: DRIFT-04, DRIFT-01, DRIFT-02 · DRIFT-04.S1, DRIFT-04.S2, DRIFT-01.S1, DRIFT-01.S2, DRIFT-02.S1, DRIFT-02.S2, DRIFT-02.S3
**Blocked by**: K1
**Tasks**: T4, T5, T6

### K3: Only an independent Verifier passes a Change
**Delivers**: A report without the independent-Verifier line fails the completion gate, the same-agent fallback is gone, and the Verifier runs the cross-feature check.
**Covers**: VERI-01, VERI-02, DRIFT-03 · VERI-01.S1, VERI-02.S1, DRIFT-03.S1
**Blocked by**: K2
**Tasks**: T7, T8, T9

### K4: A plan can change or retire an earlier Scenario
**Delivers**: A spec declares its changes to earlier specs, Tasks and Execute apply each in one commit, and the Spec Reviewer judges them.
**Covers**: XSPEC-04, XSPEC-06, XSPEC-05, XSPEC-07 · XSPEC-04.S1, XSPEC-06.S1, XSPEC-05.S1, XSPEC-07.S1
**Blocked by**: K1
**Tasks**: T10, T11, T12, T13

### K5: Reviewers are limited and show their reading
**Delivers**: Reviewers cannot use edit tools or start sub-agents where the harness allows it, both reports open with the reviewer's summary, and review grills are argued from evidence or escalated.
**Covers**: TOOLS-01, TOOLS-02, SUMM-01, SUMM-02, SUMM-03, CONTEST-01, CONTEST-02 · TOOLS-01.S1, TOOLS-02.S1, SUMM-01.S1, SUMM-02.S1, SUMM-03.S1, CONTEST-01.S1, CONTEST-02.S1
**Blocked by**: none
**Tasks**: T14, T15, T16, T17, T18, T19

### K6: Specs state unchanged behavior and are checked as a set
**Delivers**: Specs can state behavior a fix must not change, property-based tests count as proofs, and conflicting or surprising criteria are caught at the gate and in review.
**Covers**: UNCH-01, UNCH-03, PBT-01, REQS-01, REQS-02 · UNCH-01.S1, UNCH-03.S1, PBT-01.S1, REQS-01.S1, REQS-02.S1
**Blocked by**: K1
**Tasks**: T20, T21, T22, T23, T24

### K7: Kiro and OpenSpec material is read, and the README is current
**Delivers**: Review prep lists Kiro steering, OpenSpec config and an OpenSpec change's current specs, and the README describes the new rules.
**Covers**: INTEROP-01, INTEROP-02, INTEROP-03, DOC-02 · INTEROP-01.S1, INTEROP-02.S1, INTEROP-02.S2, INTEROP-03.S1, DOC-02.S1
**Blocked by**: K3, K5
**Tasks**: T25, T26, T27, T28

### K8: Fix CR1
**Delivers**: the cross-feature check fails on any missing or drifted test with no comparison against a base commit, and a fully retired criterion keeps its text, so following the rules never fails the spec gate.
**Covers**: DRIFT-01, DRIFT-02, DRIFT-03, XSPEC-04 · DRIFT-01.S3, DRIFT-03.S1, XSPEC-04.S1
**Blocked by**: K2, K3, K4, K7
**Tasks**: T29, T30, T31

### K9: Fix Verifier round 2
**Delivers**: a test proves that the cross-feature check asks no proof of a retired Scenario, and the Spec Reviewer no longer expects a row for a fully retired criterion.
**Covers**: XSPEC-01, XSPEC-07 · XSPEC-01.S2, XSPEC-07.S1
**Blocked by**: K8
**Tasks**: T32, T33

### K10: Fix Verifier round 3
**Delivers**: a test proves that, under the cross-feature check, one feature's test does not prove a Scenario with the same ID in another feature, and two descriptions match the code.
**Covers**: DRIFT-04 · DRIFT-04.S3
**Blocked by**: K9
**Tasks**: T34, T35

### K11: Fix Verifier round 4
**Delivers**: tests prove the two behaviors a criterion states and round 4 found unproven, and the Verifier's sensor counts a surviving mutant as a gap only for behavior a criterion states.
**Covers**: DRIFT-01, VERI-01, SENSOR-01 · DRIFT-01.S4, VERI-01.S2, SENSOR-01.S1
**Blocked by**: K10
**Tasks**: T36, T37, T38

### K12: Fix Verifier round 5
**Delivers**: tests prove four behaviors whose criteria were wider than their Scenarios: a wrong Verifier line fails, a retired claim fails under the cross-feature check, the reviewers' denied tools are exactly the three named, and every Kiro steering file is listed.
**Covers**: VERI-01, XSPEC-02, TOOLS-01, INTEROP-01 · VERI-01.S3, XSPEC-02.S2, TOOLS-01.S1, INTEROP-01.S1
**Blocked by**: K11
**Tasks**: T39, T40, T41, T42

---

## Execution Plan

Each phase is one Ticket. Phases run in order, and tasks within a phase run in order.

### Phase 1: K1 Retire a Scenario and check unchanged-behavior criteria

```
T1 → T2 → T3
```

### Phase 2: K2 Check every feature's tests, by ID and text

```
T4 → T5 → T6
```

### Phase 3: K3 Only an independent Verifier passes a Change

```
T7 → T8 → T9
```

### Phase 4: K4 A plan can change or retire an earlier Scenario

```
T10 → T11 → T12 → T13
```

### Phase 5: K5 Reviewers are limited and show their reading

```
T14 → T15 → T16 → T17 → T18 → T19
```

### Phase 6: K6 Specs state unchanged behavior and are checked as a set

```
T20 → T21 → T22 → T23 → T24
```

### Phase 7: K7 Kiro and OpenSpec material is read, and the README is current

```
T25 → T26 → T27 → T28
```

### Phase 8: K8 Fix CR1

```
T29 → T30 → T31
```

### Phase 9: K9 Fix Verifier round 2

```
T32 → T33
```

### Phase 10: K10 Fix Verifier round 3

```
T34 → T35
```

### Phase 11: K11 Fix Verifier round 4

```
T36 → T37 → T38
```

### Phase 12: K12 Fix Verifier round 5

```
T39 → T40 → T41 → T42
```

---

## Task Breakdown

### Phase 1: K1 Retire a Scenario and check unchanged-behavior criteria

#### T1: Parse the `retired` proof type

**What**: `parse_spec` accepts `**Proof**: retired`, and `validate_scenarios.py` requires neither a test nor a `validation.md` row for a retired Scenario.
**Where**: `skills/spec-driven/scripts/scenarios_lib.py` (also `skills/spec-driven/scripts/validate_scenarios.py` and `tests/fixtures.py`; test in `tests/test_validate_scenarios.py`, fixture under `tests/fixtures/`)
**Depends on**: None
**Reuses**: `PROOF_RE`, `parse_spec`, `tests/fixtures.py` `build_repo`
**Requirement**: XSPEC-01

**Done when**:

- [x] XSPEC-01.S1 holds through the script's command line, proven by one test per Scenario
- [x] Gate check passes: full, with `--only XSPEC-01.S1`
- [x] Test count: the suite grows by 1 and no test is removed

**Tests**: integration
**Scenarios**: XSPEC-01.S1
**Gate**: full

**Commit**: `feat(spec-driven): accept retired Scenarios without a proof`

---

#### T2: Fail a test that claims a retired Scenario

**What**: `validate_scenarios.py` reports an error naming the test and the Scenario ID when a test carries a retired Scenario's ID and text.
**Where**: `skills/spec-driven/scripts/validate_scenarios.py` (test in `tests/test_validate_scenarios.py`, fixture under `tests/fixtures/`)
**Depends on**: T1
**Reuses**: the claim loop in `run`
**Requirement**: XSPEC-02

**Done when**:

- [x] XSPEC-02.S1 holds through the script's command line, proven by one test per Scenario
- [x] Gate check passes: full, with `--only XSPEC-02.S1`
- [x] Test count: the suite grows by 1 and no test is removed

**Tests**: integration
**Scenarios**: XSPEC-02.S1
**Gate**: full

**Commit**: `feat(spec-driven): fail tests that claim a retired Scenario`

---

#### T3: Read criteria under `## Unchanged Behavior`

**What**: `parse_spec` reads criteria under a `## Unchanged Behavior` heading as it reads `## Edge Cases`, so `validate_spec.py` fails one without a Scenario.
**Where**: `skills/spec-driven/scripts/scenarios_lib.py` (test in `tests/test_validate_spec.py`, fixture under `tests/fixtures/`)
**Depends on**: T2
**Reuses**: the heading pattern in `parse_spec`
**Requirement**: UNCH-02

**Done when**:

- [x] UNCH-02.S1 holds through the script's command line, proven by one test per Scenario
- [x] Gate check passes: full, with `--only UNCH-02.S1`
- [x] Test count: the suite grows by 1 and no test is removed

**Tests**: integration
**Scenarios**: UNCH-02.S1
**Gate**: full

**Commit**: `feat(spec-driven): check criteria under Unchanged Behavior`

---

### Phase 2: K2 Check every feature's tests, by ID and text

#### T4: Match a test to a Scenario by ID and text

**What**: `load_all_specs` returns every feature's Scenario for an ID, and `validate_scenarios.py` treats a test as proving the Scenario of that ID whose text it carries, for the drift check and the missing-test check.
**Where**: `skills/spec-driven/scripts/validate_scenarios.py` (also `skills/spec-driven/scripts/scenarios_lib.py`; tests in `tests/test_validate_scenarios.py`, fixtures under `tests/fixtures/`)
**Depends on**: None
**Reuses**: `load_all_specs`, the drift check in `run`
**Requirement**: DRIFT-04

**Done when**:

- [x] Each of DRIFT-04.S1, DRIFT-04.S2 holds through the script's command line, proven by one test per Scenario
- [x] Gate check passes: full, with `--only DRIFT-04.S1,DRIFT-04.S2`
- [x] Test count: the suite grows by 2 and no test is removed

**Tests**: integration
**Scenarios**: DRIFT-04.S1, DRIFT-04.S2
**Gate**: full

**Commit**: `fix(spec-driven): match tests to Scenarios by ID and text`

---

#### T5: Add `--all` to check every feature

**What**: `validate_scenarios.py --all` runs the missing-test check over the `test` Scenarios of every feature, names the feature in each error, and skips `inspect` Scenarios.
**Where**: `skills/spec-driven/scripts/validate_scenarios.py` (tests in `tests/test_validate_scenarios.py`, fixtures under `tests/fixtures/`)
**Depends on**: T4
**Reuses**: `run`, `main`
**Requirement**: DRIFT-01

**Done when**:

- [x] Each of DRIFT-01.S1, DRIFT-01.S2 holds through the script's command line, proven by one test per Scenario
- [x] Gate check passes: full, with `--only DRIFT-01.S1,DRIFT-01.S2`
- [x] Test count: the suite grows by 2 and no test is removed

**Tests**: integration
**Scenarios**: DRIFT-01.S1, DRIFT-01.S2
**Gate**: full

**Commit**: `feat(spec-driven): check every feature's test Scenarios with --all`

---

#### T6: Make `--all --since` warn on breaks older than the base

**What**: with `--all --since <base>`, a missing or drifted test is an error only when a test at `<base>` carried that Scenario's ID and text, and a warning otherwise.
**Where**: `skills/spec-driven/scripts/validate_scenarios.py` (tests in `tests/test_validate_scenarios.py`, fixtures under `tests/fixtures/`)
**Depends on**: T5
**Reuses**: `scenarios_lib.git`
**Requirement**: DRIFT-02

**Done when**:

- [x] Each of DRIFT-02.S1, DRIFT-02.S2, DRIFT-02.S3 holds through the script's command line, proven by one test per Scenario
- [x] Gate check passes: full, with `--only DRIFT-02.S1,DRIFT-02.S2,DRIFT-02.S3`
- [x] Test count: the suite grows by 3 and no test is removed

**Tests**: integration
**Scenarios**: DRIFT-02.S1, DRIFT-02.S2, DRIFT-02.S3
**Gate**: full

**Commit**: `feat(spec-driven): warn on breaks that predate the base`

---

### Phase 3: K3 Only an independent Verifier passes a Change

#### T7: Require the independent-Verifier line

**What**: `validate_state.py` fails a `validation.md` that lacks the line `**Verifier**: independent sub-agent`, naming the line.
**Where**: `skills/spec-driven/scripts/validate_state.py` (test in new `tests/test_validate_state.py`, fixture under `tests/fixtures/`)
**Depends on**: None
**Reuses**: `_check_feature`
**Requirement**: VERI-01

**Done when**:

- [x] VERI-01.S1 holds through the script's command line, proven by one test per Scenario
- [x] Gate check passes: full, with `--only VERI-01.S1`
- [x] Test count: the suite grows by 1 and no test is removed

**Tests**: integration
**Scenarios**: VERI-01.S1
**Gate**: full

**Commit**: `feat(spec-driven): require the independent Verifier line`

---

#### T8: Remove the same-agent Verifier fallback

**What**: the standalone fallback is removed; when no sub-agent can be started, Execute stops, says independent verification cannot run, and leaves the feature not done.
**Where**: `skills/spec-driven/SKILL.md` (also `skills/spec-driven/references/sub-agents.md`, `skills/spec-driven/references/validate.md`)
**Depends on**: T7
**Reuses**: the Verifier dispatch text
**Requirement**: VERI-02

**Done when**:

- [x] The text states every Then step of VERI-02.S1 explicitly
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: VERI-02.S1
**Gate**: build

**Commit**: `feat(spec-driven): stop when the Verifier cannot be independent`

---

#### T9: Run the cross-feature check in the Verifier

**What**: the Verifier procedure runs `validate_scenarios.py --all --since <base>`; failures become fix Tasks in the feature's fix Ticket and warnings are listed in `validation.md`.
**Where**: `skills/spec-driven/references/validate.md` (also `skills/spec-driven/references/sub-agents.md`)
**Depends on**: T8
**Reuses**: the Scenario-anchored check step
**Requirement**: DRIFT-03

**Done when**:

- [x] The text states every Then step of DRIFT-03.S1 explicitly
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: DRIFT-03.S1
**Gate**: build

**Commit**: `feat(spec-driven): verifier checks every feature's test Scenarios`

---

### Phase 4: K4 A plan can change or retire an earlier Scenario

#### T10: Add `## Changes to Earlier Specs` to the spec templates

**What**: both spec templates offer the optional section with ID, new text or `retired`, and reason columns, the `retired` proof type is described, and a criterion whose Scenarios are all retired is rewritten to say it no longer applies.
**Where**: `skills/spec-driven/references/specify.md`
**Depends on**: None
**Reuses**: the template sections
**Requirement**: XSPEC-04

**Done when**:

- [x] The text states every Then step of XSPEC-04.S1 explicitly
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: XSPEC-04.S1
**Gate**: build

**Commit**: `feat(spec-driven): declare changes to earlier specs in the plan`

---

#### T11: State the revival, legacy and foreign rules

**What**: the rules say an earlier `inspect` Scenario is retired and restated in the later feature instead of rewritten, that a retired Scenario returns only through a later feature's row, that they apply to legacy specs, and that foreign plans are never changed this way.
**Where**: `skills/spec-driven/references/specify.md`
**Depends on**: T10
**Reuses**: the section added by the previous Task
**Requirement**: XSPEC-06

**Done when**:

- [x] The text states every Then step of XSPEC-06.S1 explicitly
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: XSPEC-06.S1
**Gate**: build

**Commit**: `docs(spec-driven): state how retired Scenarios return`

---

#### T12: Require one Task per changed earlier spec

**What**: Tasks and Execute require one Task per changed earlier spec, whose single commit holds the rewrite, its `Changed` line and the test updates or removals.
**Where**: `skills/spec-driven/references/tasks.md` (also `skills/spec-driven/references/implement.md`)
**Depends on**: T11
**Reuses**: the Task rules
**Requirement**: XSPEC-05

**Done when**:

- [x] The text states every Then step of XSPEC-05.S1 explicitly
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: XSPEC-05.S1
**Gate**: build

**Commit**: `feat(spec-driven): apply cross-spec changes in one Task`

---

#### T13: Have the Spec Reviewer judge cross-spec rows

**What**: the Spec Reviewer checks each `## Changes to Earlier Specs` row against the earlier spec and the tests that claim the ID.
**Where**: `agents/spec-reviewer.md`
**Depends on**: T12
**Reuses**: its Verification dimension
**Requirement**: XSPEC-07

**Done when**:

- [x] The text states every Then step of XSPEC-07.S1 explicitly
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: XSPEC-07.S1
**Gate**: build

**Commit**: `feat(agents): spec-reviewer judges changes to earlier specs`

---

### Phase 5: K5 Reviewers are limited and show their reading

#### T14: Limit the Claude Code reviewers' tools

**What**: `render-adapters.js` writes `disallowedTools: Edit, NotebookEdit, Agent` into each rendered Claude Code agent.
**Where**: `render-adapters.js` (test in `tests/test_install.py`)
**Depends on**: None
**Reuses**: `frontmatter`
**Requirement**: TOOLS-01

**Done when**:

- [x] TOOLS-01.S1 holds through the script's command line, proven by one test per Scenario
- [x] Gate check passes: full, with `--only TOOLS-01.S1`
- [x] Test count: the suite grows by 1 and no test is removed

**Tests**: integration
**Scenarios**: TOOLS-01.S1
**Gate**: full

**Commit**: `feat(install): render reviewers without edit and sub-agent tools`

---

#### T15: Deny sub-agents to the opencode reviewers

**What**: `render-adapters.js` writes a `permissions` rule denying the `subagent` action into each rendered opencode agent, and no rule denying `edit`.
**Where**: `render-adapters.js` (test in `tests/test_install.py`)
**Depends on**: T14
**Reuses**: `frontmatter`
**Requirement**: TOOLS-02

**Done when**:

- [x] TOOLS-02.S1 holds through the script's command line, proven by one test per Scenario
- [x] Gate check passes: full, with `--only TOOLS-02.S1`
- [x] Test count: the suite grows by 1 and no test is removed

**Tests**: integration
**Scenarios**: TOOLS-02.S1
**Gate**: full

**Commit**: `feat(install): deny sub-agents to opencode reviewers`

---

#### T16: Open the Spec Review with the reviewer's reading

**What**: a Spec Review report opens with "What this plan proposes" and "How the existing system works, according to this plan", two to five sentences each, before the dimension table.
**Where**: `agents/spec-reviewer.md` (also `skills/spec-driven/references/finding-format.md`)
**Depends on**: T15
**Reuses**: the report layout
**Requirement**: SUMM-01

**Done when**:

- [x] The text states every Then step of SUMM-01.S1 explicitly
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: SUMM-01.S1
**Gate**: build

**Commit**: `feat(agents): spec-reviewer opens with its reading of the plan`

---

#### T17: Open the Change Review with the reviewer's reading

**What**: a Change Review report opens with "What this Change does" before the dimension table.
**Where**: `agents/change-reviewer.md` (also `skills/spec-driven/references/finding-format.md`)
**Depends on**: T16
**Reuses**: the report layout
**Requirement**: SUMM-02

**Done when**:

- [x] The text states every Then step of SUMM-02.S1 explicitly
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: SUMM-02.S1
**Gate**: build

**Commit**: `feat(agents): change-reviewer opens with its reading of the Change`

---

#### T18: Turn a wrong summary into a Finding

**What**: when the human says a reviewer's summary is wrong, it is recorded as a Finding that the plan can be misread, with a Disposition.
**Where**: `skills/spec-driven/references/review.md`
**Depends on**: T17
**Reuses**: the steps after a reviewer returns
**Requirement**: SUMM-03

**Done when**:

- [x] The text states every Then step of SUMM-03.S1 explicitly
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: SUMM-03.S1
**Gate**: build

**Commit**: `feat(spec-driven): record a wrong reviewer summary as a Finding`

---

#### T19: Add checkable contests and ESCALATE to review grills

**What**: the grill step lets the agent dispute a Finding only with evidence the reviewer could have read, marks knowledge outside the repository `ESCALATE`, and records which it was in the Grill notes.
**Where**: `skills/spec-driven/references/review.md`
**Depends on**: T18
**Reuses**: the grill step
**Requirement**: CONTEST-01, CONTEST-02

**Done when**:

- [x] The text states every Then step of CONTEST-01.S1, CONTEST-02.S1 explicitly
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: CONTEST-01.S1, CONTEST-02.S1
**Gate**: build

**Commit**: `feat(spec-driven): argue Findings from evidence or escalate`

---

### Phase 6: K6 Specs state unchanged behavior and are checked as a set

#### T20: Add `## Unchanged Behavior` to the spec templates

**What**: both templates offer the optional section of SHALL CONTINUE TO criteria, written only when the grill settled such a behavior.
**Where**: `skills/spec-driven/references/specify.md`
**Depends on**: None
**Reuses**: the template sections
**Requirement**: UNCH-01

**Done when**:

- [x] The text states every Then step of UNCH-01.S1 explicitly
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: UNCH-01.S1
**Gate**: build

**Commit**: `feat(spec-driven): give unchanged behavior a spec section`

---

#### T21: Hand behaviors at risk from a diagnosis to Specify

**What**: the hand-off lists the behaviors the diagnosis showed the fix could break, each with a concrete case, as questions for the grill.
**Where**: `skills/diagnosing-bugs/SKILL.md`
**Depends on**: T20
**Reuses**: Phase 5
**Requirement**: UNCH-03

**Done when**:

- [x] The text states every Then step of UNCH-03.S1 explicitly
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: UNCH-03.S1
**Gate**: build

**Commit**: `feat(diagnosing-bugs): hand behaviors at risk to Specify`

---

#### T22: Allow property-based tests as proofs

**What**: a property-based test may prove a Scenario whose Given ranges over many inputs: one Scenario per test, a fixed seed, the Scenario text in its docstring, the project's own library.
**Where**: `skills/spec-driven/references/standards.md` (also `skills/tdd/SKILL.md`)
**Depends on**: T21
**Reuses**: section 3
**Requirement**: PBT-01

**Done when**:

- [x] The text states every Then step of PBT-01.S1 explicitly
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: PBT-01.S1
**Gate**: build

**Commit**: `docs(spec-driven): allow property-based tests as proofs`

---

#### T23: Add the requirement-set checks to the closure gate

**What**: `specify.md` defines the two checks (conflicting criteria; surprising behavior as a question naming the concrete case) and runs them in the closure gate.
**Where**: `skills/spec-driven/references/specify.md`
**Depends on**: T22
**Reuses**: the Requirement Closure Gate
**Requirement**: REQS-01

**Done when**:

- [x] The text states every Then step of REQS-01.S1 explicitly
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: REQS-01.S1
**Gate**: build

**Commit**: `feat(spec-driven): check the criteria as a set at the closure gate`

---

#### T24: Run the requirement-set checks in the Spec Reviewer

**What**: the Spec Reviewer runs the same list under Verification: a conflict is a Finding naming the criterion IDs, a surprising behavior a Thought Partnership Finding naming the concrete case.
**Where**: `agents/spec-reviewer.md`
**Depends on**: T23
**Reuses**: its Verification dimension
**Requirement**: REQS-02

**Done when**:

- [x] The text states every Then step of REQS-02.S1 explicitly
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: REQS-02.S1
**Gate**: build

**Commit**: `feat(agents): spec-reviewer checks the criteria as a set`

---

### Phase 7: K7 Kiro and OpenSpec material is read, and the README is current

#### T25: List Kiro steering and OpenSpec config as standards

**What**: `prep_review.py` lists every `.kiro/steering/*.md` file and `openspec/config.yaml` that exist among the Repo Standard sources.
**Where**: `skills/spec-driven/scripts/prep_review.py` (test in `tests/test_prep_review.py`, fixture under `tests/fixtures/`)
**Depends on**: None
**Reuses**: `STANDARD_SOURCES`, `STANDARD_GLOBS`
**Requirement**: INTEROP-01

**Done when**:

- [x] INTEROP-01.S1 holds through the script's command line, proven by one test per Scenario
- [x] Gate check passes: full, with `--only INTEROP-01.S1`
- [x] Test count: the suite grows by 1 and no test is removed

**Tests**: integration
**Scenarios**: INTEROP-01.S1
**Gate**: full

**Commit**: `feat(spec-driven): read Kiro steering and OpenSpec config as standards`

---

#### T26: List OpenSpec baselines in the Review context

**What**: for a target under `openspec/changes/`, the Review context lists `openspec/specs/<capability>/spec.md` for each capability with a delta, and names a capability with no current spec as new.
**Where**: `skills/spec-driven/scripts/prep_review.py` (tests in `tests/test_prep_review.py`, fixtures under `tests/fixtures/`)
**Depends on**: T25
**Reuses**: `foreign_target`
**Requirement**: INTEROP-02

**Done when**:

- [x] Each of INTEROP-02.S1, INTEROP-02.S2 holds through the script's command line, proven by one test per Scenario
- [x] Gate check passes: full, with `--only INTEROP-02.S1,INTEROP-02.S2`
- [x] Test count: the suite grows by 2 and no test is removed

**Tests**: integration
**Scenarios**: INTEROP-02.S1, INTEROP-02.S2
**Gate**: full

**Commit**: `feat(spec-driven): list current specs when reviewing an OpenSpec change`

---

#### T27: Name the Kiro and OpenSpec sources in the standards

**What**: section 1 lists `.kiro/steering/` and `openspec/config.yaml` among the Repo Standard sources.
**Where**: `skills/spec-driven/references/standards.md`
**Depends on**: T26
**Reuses**: section 1
**Requirement**: INTEROP-03

**Done when**:

- [x] The text states every Then step of INTEROP-03.S1 explicitly
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: INTEROP-03.S1
**Gate**: build

**Commit**: `docs(spec-driven): name Kiro and OpenSpec standard sources`

---

#### T28: Describe the new rules in the README

**What**: the workflow section describes retired Scenarios, the `--all` check, the independent-only Verifier and the tool-limited reviewers.
**Where**: `README.md`
**Depends on**: T27
**Reuses**: the workflow section
**Requirement**: DOC-02

**Done when**:

- [x] The text states every Then step of DOC-02.S1 explicitly
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: DOC-02.S1
**Gate**: build

**Commit**: `docs: describe retired Scenarios, --all and limited reviewers`

---

### Phase 8: K8 Fix CR1

#### T29: Fix CR1-F1, CR1-F2, CR1-F3 remove the base comparison from `--all`

**What**: `validate_scenarios.py --all` reports every missing or drifted test of a `test` Scenario as an error and makes no comparison with a base commit: `base_claims` and the pre-existing sorting are removed. The three tests of the retired Scenarios DRIFT-02.S1 to S3 are removed with their fixtures that nothing else uses, and one test proves DRIFT-01.S3.
**Where**: `skills/spec-driven/scripts/validate_scenarios.py` (tests in `tests/test_validate_scenarios.py`, fixtures under `tests/fixtures/`)
**Depends on**: None
**Reuses**: fixture `two-features-beta-drifted`
**Requirement**: DRIFT-01, DRIFT-02
**Fixes**: CR1-F1, CR1-F2, CR1-F3

**Done when**:

- [x] DRIFT-01.S3 holds through the script's command line, proven by one test
- [x] No test claims DRIFT-02.S1, DRIFT-02.S2 or DRIFT-02.S3; each removal has a `Removed test:` line in the commit body
- [x] Gate check passes: full, with `--only DRIFT-01.S3`
- [x] Test count: 50 minus 3 removed plus 1 added, 48

**Tests**: integration
**Scenarios**: DRIFT-01.S3
**Gate**: full

**Commit**: `fix(spec-driven): fail --all on any break without a base comparison`

---

#### T30: Fix CR1-F1, CR1-F3 describe the simpler cross-feature check

**What**: the Verifier procedure runs `validate_scenarios.py --all` with no `--since` comparison and no warning class; every failure becomes a fix Task in the feature's fix Ticket. The report template loses its warnings line, and the README describes the check the same way.
**Where**: `skills/spec-driven/references/validate.md` (also `skills/spec-driven/references/sub-agents.md`, `README.md`)
**Depends on**: T29
**Reuses**: the text T9 and T28 wrote
**Requirement**: DRIFT-03
**Fixes**: CR1-F1, CR1-F3

**Done when**:

- [x] The text states every Then step of DRIFT-03.S1 explicitly, and no file mentions a pre-existing warning or `--all --since`
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: DRIFT-03.S1
**Gate**: build

**Commit**: `fix(spec-driven): verifier runs --all without a base comparison`

---

#### T31: Fix CR1-F4 keep the text of a fully retired criterion

**What**: the rule that a criterion whose Scenarios are all retired is rewritten to say it no longer applies is replaced by: such a criterion keeps its text, and its retired Scenarios and their `Changed` lines say it no longer holds.
**Where**: `skills/spec-driven/references/specify.md`
**Depends on**: T30
**Reuses**: step 3.6
**Requirement**: XSPEC-04
**Fixes**: CR1-F4

**Done when**:

- [x] The text states every Then step of XSPEC-04.S1 explicitly, and nothing tells the reader to rewrite a fully retired criterion
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: XSPEC-04.S1
**Gate**: build

**Commit**: `fix(spec-driven): keep the text of a fully retired criterion`

---

### Phase 9: K9 Fix Verifier round 2

#### T32: Prove that `--all` asks no proof of a retired Scenario

**What**: one test runs `validate_scenarios.py --all` on a feature with one tested Scenario and one retired Scenario without a test, and expects exit 0. No production code changes: the behavior exists and no test proved it.
**Where**: `tests/test_validate_scenarios.py`
**Depends on**: None
**Reuses**: fixtures `base` and `retired-no-test`
**Requirement**: XSPEC-01
**Fixes**: Verifier round 2 gap 1 (surviving mutant at `validate_scenarios.py:149`, `== "test"` changed to `!= "inspect"`)

**Done when**:

- [x] XSPEC-01.S2 holds through the script's command line, proven by one test
- [x] The test fails when `validate_scenarios.py:149` reads `sc["proof"] != "inspect"`
- [x] Gate check passes: full, with `--only XSPEC-01.S2`
- [x] Test count: 49

**Tests**: integration
**Scenarios**: XSPEC-01.S2
**Gate**: full

**Commit**: `test(spec-driven): prove --all asks no proof of a retired Scenario`

---

#### T33: Stop the Spec Reviewer expecting a row for a fully retired criterion

**What**: the Spec Reviewer's check of `## Changes to Earlier Specs` says a criterion whose Scenarios are all retired keeps its text and needs no row, matching `specify.md`.
**Where**: `agents/spec-reviewer.md`
**Depends on**: T32
**Reuses**: the check T13 wrote
**Requirement**: XSPEC-07
**Fixes**: Verifier round 2 gap 2 (D-adopt-sdd-ideas.17 as changed by CR1-F4)

**Done when**:

- [x] The text states every Then step of XSPEC-07.S1 explicitly and agrees with `specify.md` on a fully retired criterion
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: XSPEC-07.S1
**Gate**: build

**Commit**: `fix(agents): spec-reviewer expects no row for a fully retired criterion`

---

### Phase 10: K10 Fix Verifier round 3

#### T34: Prove matching by ID and text under `--all`

**What**: one test runs `validate_scenarios.py --all` where two features define the same Scenario ID with different text and only one has a test, and expects the other feature's Scenario to be reported as unproven. No production code changes: the behavior exists and no test proved it under `--all`.
**Where**: `tests/test_validate_scenarios.py`
**Depends on**: None
**Reuses**: fixture `same-id-alpha-tested`
**Requirement**: DRIFT-04
**Fixes**: Verifier round 3 gap 1 (surviving mutant at `validate_scenarios.py:150`, matching by ID alone)

**Done when**:

- [x] DRIFT-04.S3 holds through the script's command line, proven by one test
- [x] The test fails when `validate_scenarios.py:150` matches by Scenario ID alone
- [x] Gate check passes: full, with `--only DRIFT-04.S3`
- [x] Test count: 50

**Tests**: integration
**Scenarios**: DRIFT-04.S3
**Gate**: full

**Commit**: `test(spec-driven): prove matching by ID and text under --all`

---

#### T35: Bring two descriptions in line with the code

**What**: the `--all` help text in `validate_scenarios.py` says it reports missing and drifted tests, and `validate.md` section 2 names the `retired` proof type and says a retired Scenario gets no row.
**Where**: `skills/spec-driven/references/validate.md` (also the docstring of `skills/spec-driven/scripts/validate_scenarios.py`)
**Depends on**: T34
**Reuses**: none
**Requirement**: DRIFT-01, XSPEC-01
**Fixes**: Verifier round 3, defects 2 and 3 outside every Scenario

**Done when**:

- [x] Both descriptions match what the script does
- [x] Gate check passes: build

**Tests**: none
**Gate**: build

**Commit**: `docs(spec-driven): describe --all and retired Scenarios as built`

---

### Phase 11: K11 Fix Verifier round 4

#### T36: Prove `--all` on a feature with two test Scenarios

**What**: one test runs `validate_scenarios.py --all` on a feature with two `test` Scenarios, of which only the second has a test, and expects the first to be reported as unproven. No production code changes.
**Where**: `tests/test_validate_scenarios.py` (fixture under `tests/fixtures/`)
**Depends on**: None
**Reuses**: `build_repo`
**Requirement**: DRIFT-01
**Fixes**: Verifier round 4 gap 1 (survivors A8 and A15 at `validate_scenarios.py:151`)

**Done when**:

- [x] DRIFT-01.S4 holds through the script's command line, proven by one test
- [x] The test fails under both round 4 mutants of `validate_scenarios.py:151`
- [x] Gate check passes: full, with `--only DRIFT-01.S4`
- [x] Test count: 51

**Tests**: integration
**Scenarios**: DRIFT-01.S4
**Gate**: full

**Commit**: `test(spec-driven): prove --all on a feature with two test Scenarios`

---

#### T37: Prove that the completion gate accepts a report with the Verifier line

**What**: one test runs `validate_state.py` on a report with a PASS verdict, evidence and the Verifier line, and expects exit 0. No production code changes.
**Where**: `tests/test_validate_state.py` (fixture under `tests/fixtures/`)
**Depends on**: T36
**Reuses**: fixture `state-no-verifier-line` as the model
**Requirement**: VERI-01
**Fixes**: Verifier round 4 gap 2 (survivor S4 at `validate_state.py:118`)

**Done when**:

- [x] VERI-01.S2 holds through the script's command line, proven by one test
- [x] The test fails when `validate_state.py:118` always raises the error
- [x] Gate check passes: full, with `--only VERI-01.S2`
- [x] Test count: 52

**Tests**: integration
**Scenarios**: VERI-01.S2
**Gate**: full

**Commit**: `test(spec-driven): prove the completion gate accepts an independent report`

---

#### T38: Count a surviving mutant as a gap only for behavior a criterion states

**What**: the discrimination sensor in `validate.md` says a surviving mutant is a gap, and a fix Task, only when it breaks behavior an Acceptance Criterion states; any other survivor is listed in `validation.md` as unproven behavior and does not fail verification.
**Where**: `skills/spec-driven/references/validate.md` (also the one-sentence summaries in `skills/spec-driven/references/sub-agents.md` and `skills/spec-driven/SKILL.md`)
**Depends on**: T37
**Reuses**: section 3 of that file
**Requirement**: SENSOR-01
**Fixes**: Verifier round 4 gaps 3 to 7 (D-adopt-sdd-ideas.34)

**Done when**:

- [x] The text states every Then step of SENSOR-01.S1 explicitly, in every place of the file that says what a surviving mutant becomes
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: SENSOR-01.S1
**Gate**: build

**Commit**: `feat(spec-driven): count surviving mutants as gaps only for stated behavior`

---

### Phase 12: K12 Fix Verifier round 5

#### T39: Prove that a different Verifier line fails the completion gate

**What**: one test runs `validate_state.py` on a report whose Verifier line names the authoring agent and expects the missing-line error. No production code changes.
**Where**: `tests/test_validate_state.py` (fixture under `tests/fixtures/`)
**Depends on**: None
**Reuses**: existing fixtures and test helpers
**Requirement**: VERI-01
**Fixes**: Verifier round 5 gap 1 (mutant S6 at `validate_state.py:118`)

**Done when**:

- [ ] VERI-01.S3 holds through the script's command line, proven by one test
- [ ] The test fails under the round 5 mutant it answers
- [ ] Gate check passes: full, with `--only VERI-01.S3`
- [ ] Test count: 53

**Tests**: integration
**Scenarios**: VERI-01.S3
**Gate**: full

**Commit**: `test(spec-driven): prove a different Verifier line fails the completion gate`

---

#### T40: Prove that a retired claim fails under `--all`

**What**: one test runs `validate_scenarios.py --all` where a test carries a retired Scenario's ID and text and expects the retired error. No production code changes.
**Where**: `tests/test_validate_scenarios.py`
**Depends on**: T39
**Reuses**: existing fixtures and test helpers
**Requirement**: XSPEC-02
**Fixes**: Verifier round 5 gap 3 (mutant X1 at `validate_scenarios.py:139`)

**Done when**:

- [ ] XSPEC-02.S2 holds through the script's command line, proven by one test
- [ ] The test fails under the round 5 mutant it answers
- [ ] Gate check passes: full, with `--only XSPEC-02.S2`
- [ ] Test count: 54

**Tests**: integration
**Scenarios**: XSPEC-02.S2
**Gate**: full

**Commit**: `test(spec-driven): prove a retired claim fails under --all`

---

#### T41: Assert the reviewers' exact denied tools

**What**: the test of TOOLS-01.S1 asserts that `disallowedTools` holds exactly `Edit`, `NotebookEdit` and `Agent`, so a tool added to the list fails it. The Scenario text is unchanged. No production code changes.
**Where**: `tests/test_install.py`
**Depends on**: T40
**Reuses**: existing fixtures and test helpers
**Requirement**: TOOLS-01
**Fixes**: Verifier round 5 gap 2 (mutant R10 at `render-adapters.js:31`)

**Done when**:

- [ ] TOOLS-01.S1 holds through the script's command line, proven by one test, with its assertion tightened
- [ ] The test fails under the round 5 mutant it answers
- [ ] Gate check passes: full, with `--only TOOLS-01.S1`
- [ ] Test count: 54

**Tests**: integration
**Scenarios**: TOOLS-01.S1
**Gate**: full

**Commit**: `test(install): assert the reviewers' exact denied tools`

---

#### T42: Prove that every Kiro steering file is listed

**What**: the fixture gains a second steering file, and the test of the rewritten INTEROP-01.S1 expects all three sources. No production code changes.
**Where**: `tests/test_prep_review.py` (fixture under `tests/fixtures/`)
**Depends on**: T41
**Reuses**: existing fixtures and test helpers
**Requirement**: INTEROP-01
**Fixes**: Verifier round 5 gap 4 (mutant X2 at `prep_review.py:165`)

**Done when**:

- [ ] INTEROP-01.S1 holds through the script's command line, proven by one test, with the Scenario text as rewritten
- [ ] The test fails under the round 5 mutant it answers
- [ ] Gate check passes: full, with `--only INTEROP-01.S1`
- [ ] Test count: 54

**Tests**: integration
**Scenarios**: INTEROP-01.S1
**Gate**: full

**Commit**: `test(spec-driven): prove every Kiro steering file is listed`

---

## Phase Execution Map

```
Phase 1 (K1) → Phase 2 (K2) → Phase 3 (K3) → Phase 4 (K4) → Phase 5 (K5) → Phase 6 (K6) → Phase 7 (K7)

Phase 1:  T1 → T2 → T3
Phase 2:  T4 → T5 → T6
Phase 3:  T7 → T8 → T9
Phase 4:  T10 → T11 → T12 → T13
Phase 5:  T14 → T15 → T16 → T17 → T18 → T19
Phase 6:  T20 → T21 → T22 → T23 → T24
Phase 7:  T25 → T26 → T27 → T28
```

Execution is strictly sequential. 28 Tasks pack into four batches of whole phases: K1 and K2 (6 Tasks), K3 and K4 (7), K5 (6), K6 and K7 (9).

---

## Task Granularity Check

| Task | Scope | Status |
| --- | --- | --- |
| T1: Parse the `retired` proof type | 1 function and its caller | ✅ Granular |
| T2: Fail a test that claims a retired Scenario | 1 file change | ✅ Granular |
| T3: Read criteria under `## Unchanged Behavior` | 1 file change | ✅ Granular |
| T4: Match a test to a Scenario by ID and text | 1 function and its caller | ✅ Granular |
| T5: Add `--all` to check every feature | 1 file change | ✅ Granular |
| T6: Make `--all --since` warn on breaks older than the base | 1 file change | ✅ Granular |
| T7: Require the independent-Verifier line | 1 file change | ✅ Granular |
| T8: Remove the same-agent Verifier fallback | one rule stated in 3 files | ✅ Granular |
| T9: Run the cross-feature check in the Verifier | one rule stated in 2 files | ✅ Granular |
| T10: Add `## Changes to Earlier Specs` to the spec templates | 1 file change | ✅ Granular |
| T11: State the revival, legacy and foreign rules | 1 file change | ✅ Granular |
| T12: Require one Task per changed earlier spec | one rule stated in 2 files | ✅ Granular |
| T13: Have the Spec Reviewer judge cross-spec rows | 1 file change | ✅ Granular |
| T14: Limit the Claude Code reviewers' tools | 1 file change | ✅ Granular |
| T15: Deny sub-agents to the opencode reviewers | 1 file change | ✅ Granular |
| T16: Open the Spec Review with the reviewer's reading | one rule stated in 2 files | ✅ Granular |
| T17: Open the Change Review with the reviewer's reading | one rule stated in 2 files | ✅ Granular |
| T18: Turn a wrong summary into a Finding | 1 file change | ✅ Granular |
| T19: Add checkable contests and ESCALATE to review grills | 1 file change | ✅ Granular |
| T20: Add `## Unchanged Behavior` to the spec templates | 1 file change | ✅ Granular |
| T21: Hand behaviors at risk from a diagnosis to Specify | 1 file change | ✅ Granular |
| T22: Allow property-based tests as proofs | one rule stated in 2 files | ✅ Granular |
| T23: Add the requirement-set checks to the closure gate | 1 file change | ✅ Granular |
| T24: Run the requirement-set checks in the Spec Reviewer | 1 file change | ✅ Granular |
| T25: List Kiro steering and OpenSpec config as standards | 1 file change | ✅ Granular |
| T26: List OpenSpec baselines in the Review context | 1 file change | ✅ Granular |
| T27: Name the Kiro and OpenSpec sources in the standards | 1 file change | ✅ Granular |
| T28: Describe the new rules in the README | 1 file change | ✅ Granular |

T8, T9, T12, T16, T17 and T22 each state one rule in two or three prose files; the rule would contradict itself if the files were committed apart. T1 and T4 change a library function together with its only caller.

---

## Diagram-Definition Cross-Check

| Task | Depends On (task body) | Diagram Shows | Status |
| --- | --- | --- | --- |
| T1 | None | None | ✅ Match |
| T2 | T1 | T1 | ✅ Match |
| T3 | T2 | T2 | ✅ Match |
| T4 | None | None | ✅ Match |
| T5 | T4 | T4 | ✅ Match |
| T6 | T5 | T5 | ✅ Match |
| T7 | None | None | ✅ Match |
| T8 | T7 | T7 | ✅ Match |
| T9 | T8 | T8 | ✅ Match |
| T10 | None | None | ✅ Match |
| T11 | T10 | T10 | ✅ Match |
| T12 | T11 | T11 | ✅ Match |
| T13 | T12 | T12 | ✅ Match |
| T14 | None | None | ✅ Match |
| T15 | T14 | T14 | ✅ Match |
| T16 | T15 | T15 | ✅ Match |
| T17 | T16 | T16 | ✅ Match |
| T18 | T17 | T17 | ✅ Match |
| T19 | T18 | T18 | ✅ Match |
| T20 | None | None | ✅ Match |
| T21 | T20 | T20 | ✅ Match |
| T22 | T21 | T21 | ✅ Match |
| T23 | T22 | T22 | ✅ Match |
| T24 | T23 | T23 | ✅ Match |
| T25 | None | None | ✅ Match |
| T26 | T25 | T25 | ✅ Match |
| T27 | T26 | T26 | ✅ Match |
| T28 | T27 | T27 | ✅ Match |

---

## Test Co-location Validation

| Task | Scenarios Named | Matrix Test Type for Them | Task Says | Status |
| --- | --- | --- | --- | --- |
| T1: Parse the `retired` proof type | XSPEC-01.S1 | integration | integration | ✅ OK |
| T2: Fail a test that claims a retired Scenario | XSPEC-02.S1 | integration | integration | ✅ OK |
| T3: Read criteria under `## Unchanged Behavior` | UNCH-02.S1 | integration | integration | ✅ OK |
| T4: Match a test to a Scenario by ID and text | DRIFT-04.S1, DRIFT-04.S2 | integration | integration | ✅ OK |
| T5: Add `--all` to check every feature | DRIFT-01.S1, DRIFT-01.S2 | integration | integration | ✅ OK |
| T6: Make `--all --since` warn on breaks older than the base | DRIFT-02.S1, DRIFT-02.S2, DRIFT-02.S3 | integration | integration | ✅ OK |
| T7: Require the independent-Verifier line | VERI-01.S1 | integration | integration | ✅ OK |
| T8: Remove the same-agent Verifier fallback | VERI-02.S1 | inspect | inspect | ✅ OK |
| T9: Run the cross-feature check in the Verifier | DRIFT-03.S1 | inspect | inspect | ✅ OK |
| T10: Add `## Changes to Earlier Specs` to the spec templates | XSPEC-04.S1 | inspect | inspect | ✅ OK |
| T11: State the revival, legacy and foreign rules | XSPEC-06.S1 | inspect | inspect | ✅ OK |
| T12: Require one Task per changed earlier spec | XSPEC-05.S1 | inspect | inspect | ✅ OK |
| T13: Have the Spec Reviewer judge cross-spec rows | XSPEC-07.S1 | inspect | inspect | ✅ OK |
| T14: Limit the Claude Code reviewers' tools | TOOLS-01.S1 | integration | integration | ✅ OK |
| T15: Deny sub-agents to the opencode reviewers | TOOLS-02.S1 | integration | integration | ✅ OK |
| T16: Open the Spec Review with the reviewer's reading | SUMM-01.S1 | inspect | inspect | ✅ OK |
| T17: Open the Change Review with the reviewer's reading | SUMM-02.S1 | inspect | inspect | ✅ OK |
| T18: Turn a wrong summary into a Finding | SUMM-03.S1 | inspect | inspect | ✅ OK |
| T19: Add checkable contests and ESCALATE to review grills | CONTEST-01.S1, CONTEST-02.S1 | inspect | inspect | ✅ OK |
| T20: Add `## Unchanged Behavior` to the spec templates | UNCH-01.S1 | inspect | inspect | ✅ OK |
| T21: Hand behaviors at risk from a diagnosis to Specify | UNCH-03.S1 | inspect | inspect | ✅ OK |
| T22: Allow property-based tests as proofs | PBT-01.S1 | inspect | inspect | ✅ OK |
| T23: Add the requirement-set checks to the closure gate | REQS-01.S1 | inspect | inspect | ✅ OK |
| T24: Run the requirement-set checks in the Spec Reviewer | REQS-02.S1 | inspect | inspect | ✅ OK |
| T25: List Kiro steering and OpenSpec config as standards | INTEROP-01.S1 | integration | integration | ✅ OK |
| T26: List OpenSpec baselines in the Review context | INTEROP-02.S1, INTEROP-02.S2 | integration | integration | ✅ OK |
| T27: Name the Kiro and OpenSpec sources in the standards | INTEROP-03.S1 | inspect | inspect | ✅ OK |
| T28: Describe the new rules in the README | DOC-02.S1 | inspect | inspect | ✅ OK |
