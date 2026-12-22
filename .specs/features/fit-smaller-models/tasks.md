# Fit Smaller Models Tasks

## Execution Protocol (MANDATORY -- do not skip)

Implement these tasks with the `spec-driven` skill: **activate it by name and follow its Execute flow and Critical Rules.** Do not search for skill files by filesystem path. The skill is the source of truth for the full flow (Execution Approval, per-task cycle, sub-agent delegation, adequacy review, Verifier, discrimination sensor).

**Do not start before Execution Approval:** a `/spec-review` ran, its Findings have Dispositions, and the human said to execute.

**If the skill cannot be activated, STOP and tell the user - do not proceed without it.**

This plan is built with the skills as they are installed today. The repository's own skill files change under it and are not installed during Execute (D-prevent-overengineering.31).

---

**Spec**: `.specs/features/fit-smaller-models/spec.md`
**Design**: `.specs/features/fit-smaller-models/design.md`
**Grilling Record**: `.specs/decisions/fit-smaller-models.md`
**Status**: Draft

---

## Test Coverage Matrix

> Generated from codebase, project guidelines, and spec - confirm before Execute. Guidelines found: none (no `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING*` or test config); D-grill-in-spec-driven.38 sets the test strategy, and the six existing files under `tests/` were sampled.

| Code Layer | Required Test Type | Proof type | Location Pattern | Run Command |
| ---------- | ------------------ | ---------- | ---------------- | ----------- |
| Scripts (`skills/spec-driven/scripts/*.py`) | integration (`unittest`, fixture repository in a temp dir, script run as a subprocess) | test | `tests/test_*.py`, fixtures in `tests/fixtures/<case>/` | `python3 -m unittest discover -s tests` |
| Installer and renderer (`install.sh`, `render-adapters.js`) | integration (`unittest`, temp `CLAUDE_CONFIG_DIR`, `OPENCODE_CONFIG_DIR` and `PI_CODING_AGENT_DIR`) | test | `tests/test_install.py` | `python3 -m unittest discover -s tests` |
| The rule that refuses a plan (`skills/spec-driven/scripts/separation.py`) | unit (`unittest`, the module imported, fixture repository in a temp dir) | test | `tests/test_separation.py`, fixtures in `tests/fixtures/<case>/` | `python3 -m unittest discover -s tests` |
| The skill tree's size and layout (`tests/skill_layout.py`) | integration (`unittest`, against a fixture tree and against this repository's own tree) | test | `tests/test_skill_layout.py` | `python3 -m unittest discover -s tests` |
| Skill and agent prose (`skills/**/*.md`, `agents/*.md`, `README.md`), the earlier specs, the trial report | inspect | inspect | `validation.md` Scenario-Anchored table, one row per `inspect` Scenario | build gate only |

Fixture rule (D-grill-in-spec-driven.38): sample specs, plans and reports are files under `tests/fixtures/<case>/`, copied in by `tests/fixtures.py`; no test function contains sample Scenario text. A sample test is stored as `<name>.py.txt`, and `build_repo` drops the `.txt` suffix when it copies the file.

## Gate Check Commands

> Generated from codebase - confirm before Execute.

| Gate Level | When to Use | Command |
| ---------- | ----------- | ------- |
| Quick | After tasks with unit tests only | not used: this repository has no unit-only tests |
| Full | After a Task that names a `test` Scenario | `python3 -m unittest discover -s tests && python3 skills/spec-driven/scripts/validate_scenarios.py fit-smaller-models --root . --only <the Task's test Scenario IDs> --since HEAD` |
| Build | After a Task that names only `inspect` Scenarios or none, and after each phase | `bash -n install.sh && node --check render-adapters.js && python3 -m py_compile skills/spec-driven/scripts/*.py && python3 -m unittest discover -s tests && python3 skills/spec-driven/scripts/validate_spec.py fit-smaller-models --root . && python3 skills/spec-driven/scripts/validate_tasks.py fit-smaller-models --root .` |

---

## Tickets

### K1: The size and layout of a skills tree can be checked
**Delivers**: A check exists that says which file of a skills tree is above its word limit, so every later Ticket can be held to the limits.
**Covers**: PIECE-01 · PIECE-01.S2
**Blocked by**: none
**Tasks**: T1

### K2: The author gets each phase's facts from a script
**Delivers**: One command prints what a phase needs: whether graphify is installed, the rule files, the Decisions that bind the work, the legacy decision sources, the skill's directory and the Piece to open. Without graphify it stops, and for Execute it says where the Spec Review stands.
**Covers**: CTX-01, CTX-02, CTX-03 · CTX-01.S1, CTX-02.S1, CTX-03.S1, CTX-03.S2, CTX-03.S3
**Blocked by**: none
**Tasks**: T2, T3, T4, T44

### K3: The completion gate cannot be talked past
**Delivers**: The gate fails a report that does not state a pass, and it runs the Scenario checks itself, for the feature and for every feature. A report written before this change still passes.
**Covers**: GATE-01, KEEP-01, GATE-02 · GATE-01.S1, GATE-01.S2, GATE-01.S3, KEEP-01.S1, GATE-02.S1, GATE-02.S2
**Blocked by**: none
**Tasks**: T5, T6

### K4: Plans in the new shape pass the gates, and older plans still do
**Delivers**: A spec with two scopes and no copied tables passes, a task plan without a diagram passes, a Task may name its code file and its test file, and plans written before this change pass as before.
**Covers**: SCOPE-01, KEEP-02, GONE-02, RULE-06 · SCOPE-01.S1, KEEP-02.S1, SCOPE-01.S2, GONE-02.S2, KEEP-02.S2, RULE-06.S1, RULE-06.S2
**Blocked by**: none
**Tasks**: T7, T8, T9

### K5: The agents that check the work get fixed instructions and script-built contexts
**Delivers**: The Verifier is an agent like the two reviewers, rendered for Claude Code, opencode and omp. A script builds its context and hands every checker the binding Decisions. The Change Review context lists files outside every Task and can say that the Sonar evidence is missing.
**Covers**: AGENT-02, REV-02, SONAR-02, REV-03, PIECE-05, AGENT-01, AGENT-04, FAIL-01, REV-01 · AGENT-02.S1, AGENT-02.S2, REV-02.S1, SONAR-02.S1, REV-03.S1, AGENT-01.S1, AGENT-04.S1, FAIL-01.S1, AGENT-01.S2, REV-01.S1, SONAR-02.S2
**Blocked by**: K2
**Tasks**: T10, T11, T12, T13, T14, T15, T16, T17, T18

### K6: Planning is read one Piece at a time
**Delivers**: Specify, Design, Tasks and the handling of a review are Pieces of at most 1,100 words that name what follows, with one spec template, two scopes and a stop after each phase. The grill and the Grilling Record are Pieces too.
**Covers**: SCOPE-01, GONE-01, DISC-01, PIECE-04, STOP-01, ORDER-01, REV-04, PIECE-01, RULE-01, PIECE-05 · SCOPE-01.S4, GONE-01.S2, DISC-01.S1, PIECE-04.S1, STOP-01.S1, ORDER-01.S1, REV-04.S1, RULE-01.S1
**Blocked by**: K2, K4
**Tasks**: T46, T19, T20, T21, T22, T23, T24, T25

### K7: Execute and verification are read one Piece at a time
**Delivers**: The per-Task rules are one Piece opened at every Task, a failed verification goes to the user item by item, a missing agent type stops the skill, the Lessons layer is gone, and the workflow's whole skill tree passes its limits.
**Covers**: PIECE-03, FAIL-02, PIECE-05, AGENT-03, SONAR-01, GONE-01, PIECE-01, PIECE-02, TRIG-01, GONE-02, RULE-05, SCOPE-01 · PIECE-03.S1, FAIL-02.S1, AGENT-03.S1, SONAR-01.S1, GONE-01.S1, PIECE-01.S1, PIECE-02.S1, RULE-05.S1, PIECE-05.S1, TRIG-01.S1, GONE-02.S1, SCOPE-01.S3
**Blocked by**: K1, K3, K5, K6
**Tasks**: T26, T27, T28, T29, T30, T31

### K8: The neighboring skills say one thing in fewer words
**Delivers**: The six skills that hand their result to the workflow are shortened to at most 7,500 words together and no longer contradict it, a bug diagnosis commits its red test as a Scenario, and the four unrelated skills lose their contradictions.
**Covers**: RULE-02, RULE-03, NEIGH-01, RULE-04 · RULE-02.S1, NEIGH-01.S1, RULE-03.S1, RULE-04.S1
**Blocked by**: K1, K6
**Tasks**: T32, T33, T34, T35, T36, T37, T38

### K9: The earlier specs and the README tell the truth
**Delivers**: The Scenarios of the three earlier features that pinned the old skill text are retired, and the README describes the workflow as it now is.
**Covers**: RETIRE-01, DOC-01 · RETIRE-01.S1, DOC-01.S1
**Blocked by**: K7, K8
**Tasks**: T39, T40, T41, T42

### K11: The defects found before the trial are fixed
**Delivers**: The phase-start block names a draft record, lists a nested `docs/adr/` only for the paths it governs and prints a feature's own Decisions once; the Verifier gets one list of commands; the grill gets three rules back; the Scenario check runs at every Task that has a test; and five smaller statements in the Pieces are corrected.
**Covers**: CTX-04, CTX-05, CTX-06, AGENT-02, RULE-07, RULE-08 · CTX-04.S1, CTX-05.S1, CTX-06.S1, AGENT-02.S3, RULE-07.S1, RULE-08.S1
**Blocked by**: K7, K8
**Tasks**: T47, T48, T49, T50, T51, T52, T53

### K10: The shrink is tried on the smaller model
**Delivers**: GLM 5.3 Flash runs the first trial's request on opencode twice, with the skills as they were and with the new skills, and a report says which of the first trial's mistakes occurred in each run.
**Covers**: TRIAL-01 · TRIAL-01.S1
**Blocked by**: K9, K11
**Tasks**: T45, T43

### K12: Fix verification round 1
**Delivers**: fixes for VR1-1 (no test notices when the gate loses the feature's own Scenario check) and VR1-2 (no test notices when the gate stops failing a report with no verdict line)
**Covers**: GATE-01, GATE-02 · GATE-01.S4, GATE-02.S2
**Blocked by**: K10
**Tasks**: T54, T55

### K13: Fix verification round 2
**Delivers**: a fix for VR2-1 (no test notices when a path stops overlapping an Area or a nested `docs/adr/` folder inside it)
**Covers**: CTX-05 · CTX-05.S2
**Blocked by**: K12
**Tasks**: T56

### K14: Fix verification round 3
**Delivers**: fixes for VR3-1 (PIECE-05.S1 does not say what holds when a step acts on a whole rule) and VR3-2 (no test notices when a review context loses its Decision lines), and the user's decision on how the verification loop ends (D-fit-smaller-models.58): a round after a fix Ticket checks only the fixes
**Covers**: PIECE-05, REV-03, FAIL-03, FAIL-04 · PIECE-05.S1, REV-03.S2, REV-03.S3, FAIL-03.S1, FAIL-04.S1
**Blocked by**: K13
**Tasks**: T57, T58, T59, T60, T61

### K15: The limits are raised and the loop's scripts are tested
**Delivers**: the layout check at 1,200 words per Piece and 24,000 in all, tests for what the loop's scripts do, the loop's prose rules recorded as built, and a spec gate that rejects a Proof line naming Scenarios
**Covers**: PIECE-01, PIECE-03, LOOP-01 to LOOP-08, PROOF-01 · PIECE-01.S1, PIECE-01.S2, PIECE-03.S2, PIECE-03.S3, LOOP-01.S1, LOOP-01.S2, LOOP-01.S3, LOOP-02.S1, LOOP-03.S1, LOOP-04.S1, LOOP-05.S1, LOOP-06.S1, LOOP-07.S1, LOOP-08.S1, PROOF-01.S1, PROOF-01.S2
**Blocked by**: K14
**Tasks**: T62, T63, T64, T65, T66, T67, T87

### K16: The grill works from the glossary
**Delivers**: the glossary's lines printed at the start of Specify, the glossary pass before the first question, the glossary written after every answer, and a risk check that leaves a line per risk in the record
**Covers**: CTX-07, ASK-01, DOM-01, DOM-02, RISK-01, SCOPE-02 · CTX-07.S1, CTX-07.S2, CTX-07.S3, ASK-01.S1, DOM-02.S1, DOM-01.S1, RISK-01.S1, SCOPE-02.S1
**Blocked by**: K15
**Tasks**: T68, T69, T70, T71, T72

### K17: Edge cases become Scenarios or questions
**Delivers**: a Piece for the Scenarios with the seven kinds of boundary, the Meanwhile pass, the Scenario after a failure, and criteria that state a business rule apart from its wire contract
**Covers**: EDGE-01, EDGE-02, EDGE-04, EDGE-05, EDGE-06, EDGE-07 · EDGE-01.S1, EDGE-02.S1, EDGE-04.S1, EDGE-05.S1, EDGE-06.S1, EDGE-07.S1
**Blocked by**: K16
**Tasks**: T74, T75

### K18: The design is grilled and keeps business rules apart
**Delivers**: the separation stated before the simplicity rules, the Core question as a table of business rules with the module each is tested through, the same table for a feature without a design, and a Task that pins what it moves
**Covers**: SEP-01, SEP-03, OWN-01, DES-01, MOVE-01 · SEP-01.S1, SEP-03.S1, OWN-01.S1, DES-01.S1, MOVE-01.S1
**Blocked by**: K17
**Tasks**: T76, T77, T86

### K22: A plan that breaks the separation is refused
**Delivers**: a plan whose table keeps a business rule in an Interface file, or proves it outside its module, is refused unless a Decision of the user lets it through, and Tasks and Execute do not start on it
**Covers**: CORE-01, CORE-02, CORE-03, CORE-04 · CORE-01.S1, CORE-01.S2, CORE-01.S3, CORE-02.S1, CORE-02.S2, CORE-03.S1, CORE-03.S2, CORE-03.S3, CORE-04.S1, CORE-04.S2, CORE-04.S3
**Blocked by**: K18
**Tasks**: T88, T89, T90, T91

### K23: The script prints Interface files and Waiting points
**Delivers**: the Interface files listed at the start of Specify and Design, the Waiting points printed for the boundary "meanwhile", and every path kept when the flag is repeated
**Covers**: CTX-09, CTX-10, CTX-11 · CTX-09.S1, CTX-09.S2, CTX-09.S3, CTX-10.S1, CTX-10.S2, CTX-10.S3, CTX-11.S1
**Blocked by**: K22
**Tasks**: T92, T93, T94

### K19: Tests reach the code through the business rule, and code follows the repository
**Delivers**: the extended test rule with one bad and one good test, the per-Task block that names what to read first, and the Piece that works one Task
**Covers**: TEST-01, TEST-02, LOOP-10, CTX-08, CONV-01, SEP-02, STATE-01, DOUBT-01 · TEST-01.S1, TEST-02.S1, LOOP-10.S1, CTX-08.S1, CTX-08.S2, CTX-08.S3, CONV-01.S1, SEP-02.S1, STATE-01.S1, DOUBT-01.S1
**Blocked by**: K23
**Tasks**: T78, T79, T80, T81

### K20: The reviewers and the Verifier check each lens
**Delivers**: one check per Lens for the reviewers with a table in their report, and a Verifier that searches the test files and says how each test makes its When happen
**Covers**: SEP-01, LENS-01, LOOP-09 · SEP-01.S2, LENS-01.S1, LOOP-09.S1
**Blocked by**: K19
**Tasks**: T82, T83, T95

### K21: The README matches, and the run after the build is made
**Delivers**: a README that describes the workflow as built, and one run of GLM on a new request, judged by the five lenses
**Covers**: DOC-01, TRIAL-02 · DOC-01.S1, TRIAL-02.S1
**Blocked by**: K20
**Tasks**: T84, T85

---

## Execution Plan

Each phase is one Ticket. Phases are ordered and run sequentially - each phase completes before the next begins, and tasks within a phase execute in order.

### Phase 1: K1 The size and layout of a skills tree can be checked

```
T1
```

### Phase 2: K2 The author gets each phase's facts from a script

```
T2 → T3 → T4 → T44
```

### Phase 3: K3 The completion gate cannot be talked past

```
T5 → T6
```

### Phase 4: K4 Plans in the new shape pass the gates, and older plans still do

```
T7 → T8 → T9
```

### Phase 5: K5 The agents that check the work get fixed instructions and script-built contexts

```
T10 → T11 → T12 → T13 → T14 → T15 → T16 → T17 → T18
```

### Phase 6: K6 Planning is read one Piece at a time

```
T46 → T19 → T20 → T21 → T22 → T23 → T24 → T25
```

### Phase 7: K7 Execute and verification are read one Piece at a time

```
T26 → T27 → T28 → T29 → T30 → T31
```

### Phase 8: K8 The neighboring skills say one thing in fewer words

```
T32 → T33 → T34 → T35 → T36 → T37 → T38
```

### Phase 9: K9 The earlier specs and the README tell the truth

```
T39 → T40 → T41 → T42
```

### Phase 10: K11 The defects found before the trial are fixed

```
T47 → T48 → T49 → T50 → T51 → T52 → T53
```

### Phase 11: K10 The shrink is tried on the smaller model

```
T45 → T43
```

### Phase 12: K12 Fix verification round 1

```
T54 → T55
```

### Phase 13: K13 Fix verification round 2

```
T56
```

### Phase 14: K14 Fix verification round 3

```
T57 → T58 → T59 → T60 → T61
```

### Phase 15: K15 The limits are raised and the loop's scripts are tested

```
T62 → T63 → T64 → T65 → T66 → T67 → T87
```

### Phase 16: K16 The grill works from the glossary

```
T68 → T69 → T70 → T71 → T72
```

### Phase 17: K17 Edge cases become Scenarios or questions

```
T74 → T75
```

### Phase 18: K18 The design is grilled and keeps business rules apart

```
T76 → T77 → T86
```

### Phase 19: K22 A plan that breaks the separation is refused

```
T88 → T89 → T90 → T91
```

### Phase 20: K23 The script prints Interface files and Waiting points

```
T92 → T93 → T94
```

### Phase 21: K19 Tests reach the code through the business rule, and code follows the repository

```
T78 → T79 → T80 → T81
```

### Phase 22: K20 The reviewers and the Verifier check each lens

```
T82 → T83 → T95
```

### Phase 23: K21 The README matches, and the run after the build is made

```
T84 → T85
```

The Tickets K15 to K23 hold the Tasks of the two re-grills (33 Tasks, one of them already built). At Execute they pack into batches of whole phases: K15 and K16 (12 Tasks), K17, K18 and K22 (9), K23 and K19 (7), K20 and K21 (5).

At Execute the Tasks pack into batches of whole phases of about seven Tasks: K1 to K4 (10 Tasks), K5 (9), K6 (8), K7 (6), K8 (7), K9 and K10 (6). That is more than one batch, so the sub-agent offer is made first.

---

## Task Breakdown

### Phase 1: K1 The size and layout of a skills tree can be checked

#### T1: Check the word limits of a skills tree

**What**: `check(root)` in `tests/skill_layout.py` classifies each Markdown file of a skills tree by its path (Piece, Trigger file, agent file) and returns one message for each file above its word limit and for a total above its limit.
**Where**: `tests/skill_layout.py` (test in `tests/test_skill_layout.py`, fixture under `tests/fixtures/`)
**Depends on**: None
**Reuses**: `tests/fixtures.py` `build_repo`
**Requirement**: PIECE-01

**Done when**:

- [x] PIECE-01.S2 holds, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only PIECE-01.S2`

**Tests**: integration
**Scenarios**: PIECE-01.S2
**Gate**: full

**Commit**: `test(layout): check the word limits of a skills tree`

---

### Phase 2: K2 The author gets each phase's facts from a script

#### T2: Move the fact-finding functions into `phase_start.py`

**What**: `Stop`, `run`, `must_git`, `ensure_graphify`, `refresh_graph`, `standard_sources`, `feature_records`, `features_dir`, `latest`, `disposition_status` and `SKILL_DIR` move from `prep_review.py` to a new `phase_start.py`, and `prep_review.py` imports them. No behavior changes.
**Where**: `skills/spec-driven/scripts/phase_start.py` (also `skills/spec-driven/scripts/prep_review.py`)
**Depends on**: None
**Reuses**: the eleven definitions, unchanged
**Requirement**: CTX-01

**Done when**:

- [x] The deliverable above is in place and the build gate passes
- [x] Gate check passes: build

**Tests**: none
**Gate**: build

**Commit**: `refactor(scripts): move the fact-finding functions into phase_start.py`

---

#### T3: Print the phase block

**What**: `phase_start.py <phase> [feature] [--paths ...]` prints the repository, the skill's directory, graphify and the refreshed graph, the rule files, one line per binding Decision with its ID, title and record, the legacy decision sources that exist, the feature's record with the Choice of each of its Decisions, and the Piece to open. `standard_sources` no longer lists a file under `docs/research/`.
**Where**: `skills/spec-driven/scripts/phase_start.py` (test in `tests/test_phase_start.py`, fixture under `tests/fixtures/`)
**Depends on**: T2
**Reuses**: `refresh_graph`, `standard_sources`, `feature_records`
**Requirement**: CTX-01

**Done when**:

- [x] CTX-01.S1 holds, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only CTX-01.S1`

**Tests**: integration
**Scenarios**: CTX-01.S1
**Gate**: full

**Commit**: `feat(scripts): print the facts a phase needs`

---

#### T4: Stop the phase when graphify is missing

**What**: Without graphify, `phase_start.py` prints a line that starts with `STOP: graphify is not installed`, tells the agent to ask the user to install it, and exits 1.
**Where**: `skills/spec-driven/scripts/phase_start.py` (test in `tests/test_phase_start.py`)
**Depends on**: T3
**Reuses**: `ensure_graphify`, `Stop`
**Requirement**: CTX-02

**Done when**:

- [x] CTX-02.S1 holds, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only CTX-02.S1`

**Tests**: integration
**Scenarios**: CTX-02.S1
**Gate**: full

**Commit**: `feat(scripts): stop a phase when graphify is missing`

---

#### T44: Say where the Spec Review stands when Execute starts

**What**: For `execute`, the block says that the feature has no Spec Review yet, or names the latest review file and its Findings without a Disposition, or says that every Finding of it has one.
**Where**: `skills/spec-driven/scripts/phase_start.py` (test in `tests/test_phase_start.py`, fixtures under `tests/fixtures/`)
**Depends on**: T4
**Reuses**: `latest`, `disposition_status`
**Requirement**: CTX-03

**Done when**:

- [x] CTX-03.S1, CTX-03.S2, CTX-03.S3 hold, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only CTX-03.S1,CTX-03.S2,CTX-03.S3`

**Tests**: integration
**Scenarios**: CTX-03.S1, CTX-03.S2, CTX-03.S3
**Gate**: full

**Commit**: `feat(scripts): say where the Spec Review stands when Execute starts`

---

### Phase 3: K3 The completion gate cannot be talked past

#### T5: Read the verdict from the report's own line

**What**: `validate_state.py` takes the verdict from the `**Verdict**:` line, or from the `**Overall**:` line of a report written before this change, fails a report with neither or with a verdict that is not a pass, and fails a feature with a `test` Scenario whose report has no sensor result.
**Where**: `skills/spec-driven/scripts/validate_state.py` (test in `tests/test_validate_state.py`, fixtures under `tests/fixtures/`)
**Depends on**: None
**Reuses**: `_verdict`, `_check_feature`; the three cases under `docs/research/skill-audit/validate-state-cases/`
**Requirement**: GATE-01, KEEP-01

**Done when**:

- [x] GATE-01.S1, GATE-01.S2, GATE-01.S3, KEEP-01.S1 hold, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only GATE-01.S1,GATE-01.S2,GATE-01.S3,KEEP-01.S1`

**Tests**: integration
**Scenarios**: GATE-01.S1, GATE-01.S2, GATE-01.S3, KEEP-01.S1
**Gate**: full

**Commit**: `fix(scripts): read the verdict from the report's own line`

---

#### T6: Run the Scenario checks inside the completion gate

**What**: `validate_state.py` runs the Scenario check for the feature and for every feature, and fails with the errors of either.
**Where**: `skills/spec-driven/scripts/validate_state.py` (test in `tests/test_validate_state.py`, fixtures under `tests/fixtures/`)
**Depends on**: T5
**Reuses**: `validate_scenarios.py` and its `--all` mode
**Requirement**: GATE-02

**Done when**:

- [x] GATE-02.S1, GATE-02.S2 hold, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only GATE-02.S1,GATE-02.S2`

**Tests**: integration
**Scenarios**: GATE-02.S1, GATE-02.S2
**Gate**: full

**Commit**: `feat(scripts): run the Scenario checks inside the completion gate`

---

### Phase 4: K4 Plans in the new shape pass the gates, and older plans still do

#### T7: Accept two scopes and a spec without the copied tables

**What**: `validate_spec.py` accepts `Scope: Small` and `Scope: Full`, reads Medium, Large and Complex as Full, requires an `Assumptions` section or the older `Decisions & Assumptions`, and checks a Decisions table or a Requirement Traceability table only where the spec has one. Its error for a native spec with neither section names both section names. The Task also applies the row for `integrate-skills` GRILL-05: the criterion gets its new text and a `Changed` line, and its two Scenarios and their tests stay as they are.
**Where**: `skills/spec-driven/scripts/validate_spec.py` (also `skills/spec-driven/scripts/scenarios_lib.py` and `.specs/features/integrate-skills/spec.md`; test in `tests/test_validate_spec.py`, fixtures under `tests/fixtures/`)
**Depends on**: None
**Reuses**: `section_bounds`, `spec_scope`
**Requirement**: SCOPE-01, KEEP-02

**Done when**:

- [x] SCOPE-01.S1, KEEP-02.S1 hold, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only SCOPE-01.S1,KEEP-02.S1`

**Tests**: integration
**Scenarios**: SCOPE-01.S1, KEEP-02.S1
**Gate**: full

**Commit**: `feat(scripts): accept two scopes and a spec without the copied tables`

---

#### T8: Stop a Full plan without a design before review

**What**: `prep_review.py spec` stops and names `design.md` when a Full-scope plan has none.
**Where**: `skills/spec-driven/scripts/prep_review.py` (test in `tests/test_prep_review.py`, fixture under `tests/fixtures/`)
**Depends on**: T7
**Reuses**: `spec_scope`, the existing stop for a missing `design.md`
**Requirement**: SCOPE-01

**Done when**:

- [x] SCOPE-01.S2 holds, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only SCOPE-01.S2`

**Tests**: integration
**Scenarios**: SCOPE-01.S2
**Gate**: full

**Commit**: `feat(scripts): stop a Full plan without a design before review`

---

#### T9: Accept a task plan without the diagram, and a Task with its test file

**What**: `validate_tasks.py` no longer requires `Execution Plan`, checks a diagram against `Depends on` only where a plan has both, and gives no warning when a `Where` names one code file and its test file.
**Where**: `skills/spec-driven/scripts/validate_tasks.py` (test in `tests/test_validate_tasks.py`, fixtures under `tests/fixtures/`)
**Depends on**: T8
**Reuses**: `is_test_path` of `scenarios_lib.py`, `FILE_HINT_RE`
**Requirement**: GONE-02, KEEP-02, RULE-06

**Done when**:

- [x] GONE-02.S2, KEEP-02.S2, RULE-06.S1, RULE-06.S2 hold, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only GONE-02.S2,KEEP-02.S2,RULE-06.S1,RULE-06.S2`

**Tests**: integration
**Scenarios**: GONE-02.S2, KEEP-02.S2, RULE-06.S1, RULE-06.S2
**Gate**: full

**Commit**: `feat(scripts): accept a task plan without the diagram`

---

### Phase 5: K5 The agents that check the work get fixed instructions and script-built contexts

#### T10: Build the Verifier's context

**What**: `prep_review.py verify <feature>` prints the feature, its plan files and record, the diff base, the commands to run, the report path and the line `Faults to inject: 3`, or `Faults to inject: 5` with `--critical`.
**Where**: `skills/spec-driven/scripts/prep_review.py` (test in `tests/test_prep_review.py`, fixture under `tests/fixtures/`)
**Depends on**: None
**Reuses**: `header`, `feature_records`, `resolve_base`
**Requirement**: AGENT-02

**Done when**:

- [x] AGENT-02.S1, AGENT-02.S2 hold, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only AGENT-02.S1,AGENT-02.S2`

**Tests**: integration
**Scenarios**: AGENT-02.S1, AGENT-02.S2
**Gate**: full

**Commit**: `feat(scripts): build the Verifier's context`

---

#### T11: List the files a Change touched outside every Task

**What**: The Change Review context names each changed file that no Task's `Where` names. Files under `.specs/` are left out, and a file under a folder that a `Where` names counts as named.
**Where**: `skills/spec-driven/scripts/prep_review.py` (test in `tests/test_prep_review.py`, fixture under `tests/fixtures/`)
**Depends on**: T10
**Reuses**: `FILE_HINT_RE` of `validate_tasks.py`, the changed-file list of `prep_change`
**Requirement**: REV-02

**Done when**:

- [x] REV-02.S1 holds, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only REV-02.S1`

**Tests**: integration
**Scenarios**: REV-02.S1
**Gate**: full

**Commit**: `feat(scripts): list the files a Change touched outside every Task`

---

#### T12: Say when the Sonar evidence is missing

**What**: `prep_review.py change --no-sonar` adds one line to the Review context saying the SonarQube evidence is missing by the user's choice.
**Where**: `skills/spec-driven/scripts/prep_review.py` (test in `tests/test_prep_review.py`)
**Depends on**: T11
**Reuses**: the `--unverified` line of `prep_change`
**Requirement**: SONAR-02

**Done when**:

- [x] SONAR-02.S1 holds, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only SONAR-02.S1`

**Tests**: integration
**Scenarios**: SONAR-02.S1
**Gate**: full

**Commit**: `feat(scripts): say when the Sonar evidence is missing`

---

#### T13: Hand every checker the binding Decisions

**What**: The `spec`, `change` and `verify` contexts hold one line with the ID and title of every Decision that binds the paths under review, and the legacy decision sources that exist.
**Where**: `skills/spec-driven/scripts/prep_review.py` (test in `tests/test_prep_review.py`, fixture under `tests/fixtures/`)
**Depends on**: T12
**Reuses**: `binding_decisions` and `legacy_sources` of `phase_start.py`
**Requirement**: REV-03

**Done when**:

- [x] REV-03.S1 holds, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only REV-03.S1`

**Tests**: integration
**Scenarios**: REV-03.S1
**Gate**: full

**Commit**: `feat(scripts): hand every checker the binding Decisions`

---

#### T14: Write the reviewers' two Pieces

**What**: `report-format.md` holds the report and Finding format, with a Spec Review example that marks Functional Correctness `not assessable` and cites plan locations (C3). `review-rules.md` holds the Smell Baseline as judgment calls, the failure-mode rule and what counts as a Need (C19). `finding-format.md` and `standards.md` are deleted, and the Grandfathered Test entry of `CONTEXT.md` no longer names `standards.md`.
**Where**: `skills/spec-driven/pieces/report-format.md`, `skills/spec-driven/pieces/review-rules.md`, `CONTEXT.md` (deletes `skills/spec-driven/references/finding-format.md` and `skills/spec-driven/references/standards.md`)
**Depends on**: T13
**Reuses**: the text of the two deleted references
**Requirement**: PIECE-05

**Done when**:

- [x] The deliverable above is in place and the build gate passes
- [x] Gate check passes: build

**Tests**: none
**Gate**: build

**Commit**: `docs(spec-driven): write the reviewers' two Pieces`

---

#### T15: Add the Verifier agent

**What**: `agents/verifier.md` holds the Verifier's checklist and its report template: it writes only `validation.md`, finishes its run before it lists the failed items in one section, states its verdict on a `**Verdict**:` line, and has no code-quality table (C20, C21, C27 to C30). `install.sh` renders it for Claude Code and opencode with the reviewers' tool limits.
**Where**: `agents/verifier.md` (test in `tests/test_install.py`)
**Depends on**: T14
**Reuses**: the Verifier text of `references/validate.md` and `references/sub-agents.md`; the agent loop of `render-adapters.js`
**Requirement**: AGENT-01, AGENT-04, FAIL-01

**Done when**:

- [x] AGENT-01.S1 holds, each proven by one test that carries its ID and text
- [x] AGENT-04.S1, FAIL-01.S1 hold in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: full, with `--only AGENT-01.S1`

**Tests**: integration
**Scenarios**: AGENT-01.S1, AGENT-04.S1, FAIL-01.S1
**Gate**: full

**Commit**: `feat(agents): add the Verifier agent`

---

#### T16: Render the three agents for omp

**What**: `render-adapters.js` takes the omp agent folder as a fourth argument and writes each agent there with a header of `name`, `description` and a `tools` list with no editing tool; `install.sh` passes the folder when omp is on PATH or the folder exists, and its header comment no longer says omp reads the Claude files. One run of omp against a throwaway folder confirms that it offers the three agent types and accepts the `tools` list.
**Where**: `render-adapters.js` (also `install.sh`; test in `tests/test_install.py`)
**Depends on**: T15
**Reuses**: the opencode branch of the agent loop
**Requirement**: AGENT-01

**Done when**:

- [x] AGENT-01.S2 holds, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only AGENT-01.S2`

**Tests**: integration
**Scenarios**: AGENT-01.S2
**Gate**: full

**Commit**: `feat(install): render the three agents for omp`

---

#### T17: Rewrite the Spec Reviewer within its limit

**What**: `agents/spec-reviewer.md` is at most 1,600 words, states no rule another file owns, reads the binding Decisions from its context, runs the two discovery listings, checks use of libraries and frameworks, coupling and minimal change, and settles C1 and C2.
**Where**: `agents/spec-reviewer.md`
**Depends on**: T16
**Reuses**: `report-format.md`, `review-rules.md`
**Requirement**: REV-01

**Done when**:

- [x] The deliverable above is in place and the build gate passes
- [x] Gate check passes: build

**Tests**: none
**Gate**: build

**Commit**: `docs(agents): rewrite the Spec Reviewer within its limit`

---

#### T18: Rewrite the Change Reviewer within its limit

**What**: `agents/change-reviewer.md` is at most 1,600 words, checks use of libraries and frameworks, coupling and minimal change (with the list of files outside every Task), and reviews without SonarQube when its context says the evidence is missing.
**Where**: `agents/change-reviewer.md`
**Depends on**: T17
**Reuses**: `report-format.md`, `review-rules.md`
**Requirement**: REV-01, SONAR-02

**Done when**:

- [x] REV-01.S1, SONAR-02.S2 hold in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: REV-01.S1, SONAR-02.S2
**Gate**: build

**Commit**: `docs(agents): rewrite the Change Reviewer within its limit`

---

### Phase 6: K6 Planning is read one Piece at a time

#### T46: Fail a spec with no acceptance criterion

**What**: `validate_spec.py` turns its warning "no acceptance criteria with IDs parsed" into an error, at both scopes. No heading is required: an older spec keeps its criteria under `## User Stories` and still passes. Added at Execute by the user's decision D-fit-smaller-models.57.
**Where**: `skills/spec-driven/scripts/validate_spec.py` (test in `tests/test_validate_spec.py`, fixture under `tests/fixtures/`)
**Depends on**: None
**Reuses**: the existing criteria parse and its warning
**Requirement**: SCOPE-01

**Done when**:

- [x] SCOPE-01.S4 holds, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only SCOPE-01.S4`

**Tests**: integration
**Scenarios**: SCOPE-01.S4
**Gate**: full

**Commit**: `feat(scripts): fail a spec with no acceptance criterion`

---

#### T19: Cut Specify into three Pieces

**What**: `specify-1-start.md` (with the two discovery listings and the search for an existing capability stated in full), `specify-2-write.md` (with the one spec template and the rule that every clause of a criterion gets a Then step) and `specify-3-gate.md` replace `references/specify.md`. `foreign-plan.md`, `earlier-specs.md` and `decisions.md` are Trigger files. `references/decisions.md` is deleted. Settles C5, C10, C16 and C17.
**Where**: `skills/spec-driven/pieces/specify-1-start.md`, `skills/spec-driven/pieces/specify-2-write.md`, `skills/spec-driven/pieces/specify-3-gate.md`, `skills/spec-driven/triggers/foreign-plan.md`, `skills/spec-driven/triggers/earlier-specs.md`, `skills/spec-driven/triggers/decisions.md` (deletes `skills/spec-driven/references/specify.md` and `skills/spec-driven/references/decisions.md`)
**Depends on**: T46
**Reuses**: the text of the two deleted references; `phase_start.py`
**Requirement**: GONE-01, DISC-01

**Done when**:

- [x] GONE-01.S2, DISC-01.S1 hold in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: GONE-01.S2, DISC-01.S1
**Gate**: build

**Commit**: `docs(spec-driven): cut Specify into three Pieces`

---

#### T20: Cut Design into two Pieces

**What**: `design-1-core.md` (with the simplicity rules) and `design-2-write.md` (with the design template) replace `references/design.md`; `research.md` is a Trigger file. Settles C11.
**Where**: `skills/spec-driven/pieces/design-1-core.md`, `skills/spec-driven/pieces/design-2-write.md`, `skills/spec-driven/triggers/research.md` (deletes `skills/spec-driven/references/design.md`)
**Depends on**: T19
**Reuses**: the text of the deleted reference
**Requirement**: PIECE-04

**Done when**:

- [x] The deliverable above is in place and the build gate passes
- [x] Gate check passes: build

**Tests**: none
**Gate**: build

**Commit**: `docs(spec-driven): cut Design into two Pieces`

---

#### T21: Cut Tasks into two Pieces

**What**: `tasks-1-plan.md` (with the check that each Scenario's behavior is built by its Task or an earlier one) and `tasks-2-write.md` (with a tasks template that has no diagram, no `Depends on`, no Status line and no check tables) replace `references/tasks.md`; `tickets.md` is a Trigger file. Each of the three planning phases now ends by presenting its artifact and ending the turn. Settles C23 to C26.
**Where**: `skills/spec-driven/pieces/tasks-1-plan.md`, `skills/spec-driven/pieces/tasks-2-write.md`, `skills/spec-driven/triggers/tickets.md` (deletes `skills/spec-driven/references/tasks.md` and `skills/spec-driven/references/tickets.md`)
**Depends on**: T20
**Reuses**: the text of the two deleted references
**Requirement**: PIECE-04, STOP-01, ORDER-01

**Done when**:

- [x] PIECE-04.S1, STOP-01.S1, ORDER-01.S1 hold in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: PIECE-04.S1, STOP-01.S1, ORDER-01.S1
**Gate**: build

**Commit**: `docs(spec-driven): cut Tasks into two Pieces`

---

#### T22: Write the Piece that follows a review

**What**: `review-1-dispositions.md` replaces `references/review.md`: the Findings table, Dispositions, grilling a Finding, applying accepted Findings, recording a rejection's standing reason as a Decision, and Execution Approval. A `--no-spec` report is not committed (C15).
**Where**: `skills/spec-driven/pieces/review-1-dispositions.md` (deletes `skills/spec-driven/references/review.md`)
**Depends on**: T21
**Reuses**: the text of the deleted reference
**Requirement**: REV-04

**Done when**:

- [x] REV-04.S1 holds in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: REV-04.S1
**Gate**: build

**Commit**: `docs(spec-driven): write the Piece that follows a review`

---

#### T23: Shorten the grilling skill

**What**: `skills/grilling/SKILL.md` is at most 1,100 words, ends with a `Next:` line, and excepts a question the calling skill still owes after "decide the rest" (C5).
**Where**: `skills/grilling/SKILL.md`
**Depends on**: T22
**Reuses**: its own text
**Requirement**: PIECE-01

**Done when**:

- [x] The deliverable above is in place and the build gate passes
- [x] Gate check passes: build

**Tests**: none
**Gate**: build

**Commit**: `docs(grilling): shorten the skill to one Piece`

---

#### T24: Cut domain-modeling into a Piece and its record format

**What**: `skills/domain-modeling/SKILL.md` keeps what is written and when and no longer says what to ask (C4). `pieces/grilling-record.md` holds the record's format, the one rule on who changes a Decision, and `summary.md`. `triggers/context-format.md` holds the glossary format. The two format files at the skill's root are deleted.
**Where**: `skills/domain-modeling/SKILL.md`, `skills/domain-modeling/pieces/grilling-record.md`, `skills/domain-modeling/triggers/context-format.md` (deletes `GRILLING-RECORD-FORMAT.md` and `CONTEXT-FORMAT.md`)
**Depends on**: T23
**Reuses**: the text of the two deleted files
**Requirement**: RULE-01

**Done when**:

- [x] RULE-01.S1 holds in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: RULE-01.S1
**Gate**: build

**Commit**: `docs(domain-modeling): cut the skill into a Piece and its record format`

---

#### T25: Rewrite the entry Piece

**What**: `skills/spec-driven/SKILL.md` is at most 1,100 words: what the workflow is, the rules that hold in every phase (the Need rule, honest disagreement and the writing rules of C7, each stated once), the two scopes (C6) and the phase-start command. `pause-resume.md` is a Trigger file. `memory.md`, `coding-principles.md`, `context-limits.md` and `code-analysis.md` are deleted (C8, C14); the rules kept from `coding-principles.md` are in the homes `design.md` names.
**Where**: `skills/spec-driven/SKILL.md`, `skills/spec-driven/triggers/pause-resume.md` (deletes `skills/spec-driven/references/memory.md`, `skills/spec-driven/references/coding-principles.md`, `skills/spec-driven/references/context-limits.md` and `skills/spec-driven/references/code-analysis.md`)
**Depends on**: T24
**Reuses**: the text of the deleted references
**Requirement**: PIECE-05

**Done when**:

- [x] The deliverable above is in place and the build gate passes
- [x] Gate check passes: build

**Tests**: none
**Gate**: build

**Commit**: `docs(spec-driven): rewrite the entry Piece`

---

### Phase 7: K7 Execute and verification are read one Piece at a time

#### T26: Cut the start of Execute and the per-Task rules into Pieces

**What**: `execute-1-start.md` and `execute-2-task.md` replace the author's part of `references/implement.md`; the per-Task Piece is opened again at every Task, holds the doubt rule and the rule to touch only what the Task needs, and calls `tdd` by name. `batch-workers.md` and `touched-old-test.md` are Trigger files. Settles C12 and C18.
**Where**: `skills/spec-driven/pieces/execute-1-start.md`, `skills/spec-driven/pieces/execute-2-task.md`, `skills/spec-driven/triggers/batch-workers.md`, `skills/spec-driven/triggers/touched-old-test.md` (deletes `skills/spec-driven/references/implement.md`)
**Depends on**: None
**Reuses**: the text of the deleted reference
**Requirement**: PIECE-03

**Done when**:

- [x] PIECE-03.S1 holds in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: PIECE-03.S1
**Gate**: build

**Commit**: `docs(spec-driven): cut Execute into a start Piece and a per-Task Piece`

---

#### T27: Write the Piece that runs and follows verification

**What**: `execute-3-verify.md` has the agent build the Verifier's context with the script, start the `verifier` agent or stop, run `validate_state.py`, and on a failed report put the failed items to the user one per turn before any fix is planned. `walkthrough.md` is a Trigger file. `references/validate.md` and `references/sub-agents.md` are deleted (C22).
**Where**: `skills/spec-driven/pieces/execute-3-verify.md`, `skills/spec-driven/triggers/walkthrough.md` (deletes `skills/spec-driven/references/validate.md` and `skills/spec-driven/references/sub-agents.md`)
**Depends on**: T26
**Reuses**: the text of the two deleted references; `prep_review.py verify`
**Requirement**: FAIL-02

**Done when**:

- [x] FAIL-02.S1 holds in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: FAIL-02.S1
**Gate**: build

**Commit**: `docs(spec-driven): write the Piece that runs and follows verification`

---

#### T28: Shorten tdd to the test loop

**What**: `skills/tdd/SKILL.md` holds the loop for one Scenario and the test rule, once per Task where the old text said every cycle (C32). `triggers/fakes.md` and `triggers/test-examples.md` replace `mocking.md` and `tests.md`, with the glossary's term for an Implementation-Coupled Test (C33). The Collaborator entry of `CONTEXT.md` no longer names `mocking.md`.
**Where**: `skills/tdd/SKILL.md`, `skills/tdd/triggers/fakes.md`, `skills/tdd/triggers/test-examples.md`, `CONTEXT.md` (deletes `mocking.md` and `tests.md`)
**Depends on**: T27
**Reuses**: the text of the two deleted files
**Requirement**: PIECE-05

**Done when**:

- [x] The deliverable above is in place and the build gate passes
- [x] Gate check passes: build

**Tests**: none
**Gate**: build

**Commit**: `docs(tdd): shorten the skill to the test loop`

---

#### T29: Stop the review skills on a missing agent, and ask about SonarQube

**What**: `spec-review` and `code-review` stop and tell the user when the named agent type does not exist, show a reply that starts with `STOP:` and stop (C31), and end by naming `review-1-dispositions.md`. `code-review` asks the user what to do when SonarQube is not connected.
**Where**: `skills/spec-review/SKILL.md`, `skills/code-review/SKILL.md`
**Depends on**: T28
**Reuses**: `prep_review.py change --no-sonar`
**Requirement**: AGENT-03, SONAR-01

**Done when**:

- [x] AGENT-03.S1, SONAR-01.S1 hold in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: AGENT-03.S1, SONAR-01.S1
**Gate**: build

**Commit**: `docs(review): stop on a missing agent and ask about SonarQube`

---

#### T30: Delete the Lessons layer

**What**: `lessons.py` and `references/lessons.md` are deleted, and `prep_review.py` and `validate_state.py` no longer name Lessons.
**Where**: `skills/spec-driven/scripts/lessons.py` (deleted; also `skills/spec-driven/references/lessons.md`, `skills/spec-driven/scripts/prep_review.py`, `skills/spec-driven/scripts/validate_state.py`)
**Depends on**: T29
**Reuses**: none
**Requirement**: GONE-01

**Done when**:

- [x] GONE-01.S1 holds in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: GONE-01.S1
**Gate**: build

**Commit**: `feat(spec-driven): delete the Lessons layer`

---

#### T31: Hold the workflow's skill tree to its limits

**What**: The layout check also reports a Piece without a final `Next:` line, a sideways link, a Markdown file of unknown kind under a workflow skill, and the text `<skill-dir>`. Three tests run it on this repository. The Task ends when they pass and when the Verifier-facing checks of this Ticket hold: nine parts are Trigger files named by one line each, five rules have one home each, no unread field or dead reference is left, and only two scopes and one spec template are named.
**Where**: `tests/skill_layout.py` (test in `tests/test_skill_layout.py`; any Piece or Trigger file the checks show to be over its limit or wrongly linked)
**Depends on**: T30
**Reuses**: `check` of `tests/skill_layout.py`
**Requirement**: PIECE-01, PIECE-02, PIECE-05, TRIG-01, GONE-02, RULE-05, SCOPE-01

**Done when**:

- [x] PIECE-01.S1, PIECE-02.S1, RULE-05.S1 hold, each proven by one test that carries its ID and text
- [x] PIECE-05.S1, TRIG-01.S1, GONE-02.S1, SCOPE-01.S3 hold in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: full, with `--only PIECE-01.S1,PIECE-02.S1,RULE-05.S1`

**Tests**: integration
**Scenarios**: PIECE-01.S1, PIECE-02.S1, RULE-05.S1, PIECE-05.S1, TRIG-01.S1, GONE-02.S1, SCOPE-01.S3
**Gate**: full

**Commit**: `test(layout): hold the workflow's skill tree to its limits`

---

### Phase 8: K8 The neighboring skills say one thing in fewer words

#### T32: Rewrite diagnosing-bugs with the new hand-off

**What**: `skills/diagnosing-bugs/SKILL.md` is shortened from its per-file report, and its hand-off commits the repro as a red test that carries its Given/When/Then and a comment naming the production issue, and tells Specify to copy that Scenario into the fix's Spec (C35).
**Where**: `skills/diagnosing-bugs/SKILL.md`
**Depends on**: None
**Reuses**: `docs/research/skill-audit/per-file/skills__diagnosing-bugs__SKILL.md`
**Requirement**: RULE-02

**Done when**:

- [x] RULE-02.S1 holds in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: RULE-02.S1
**Gate**: build

**Commit**: `docs(diagnosing-bugs): commit the repro as a Scenario and shorten the skill`

---

#### T33: Rewrite codebase-design

**What**: The three files are shortened from their per-file reports; depth is defined as leverage and the diagrams that measured it by implementation are deleted (C34).
**Where**: `skills/codebase-design/SKILL.md`, `skills/codebase-design/DEEPENING.md`, `skills/codebase-design/DESIGN-IT-TWICE.md`
**Depends on**: T32
**Reuses**: the three per-file reports
**Requirement**: RULE-03

**Done when**:

- [x] The deliverable above is in place and the build gate passes
- [x] Gate check passes: build

**Tests**: none
**Gate**: build

**Commit**: `docs(codebase-design): shorten the skill and settle its contradictions`

---

#### T34: Rewrite improve-codebase-architecture

**What**: The two files are shortened from their per-file reports, and the report examples follow the rule on banned words (C36).
**Where**: `skills/improve-codebase-architecture/SKILL.md`, `skills/improve-codebase-architecture/HTML-REPORT.md`
**Depends on**: T33
**Reuses**: the two per-file reports
**Requirement**: RULE-03

**Done when**:

- [x] The deliverable above is in place and the build gate passes
- [x] Gate check passes: build

**Tests**: none
**Gate**: build

**Commit**: `docs(improve-codebase-architecture): shorten the skill and fix its examples`

---

#### T35: Rewrite grill-with-docs

**What**: `skills/grill-with-docs/SKILL.md` is shortened from its per-file report and states one action when the user wants the result built: hand it to Specify.
**Where**: `skills/grill-with-docs/SKILL.md`
**Depends on**: T34
**Reuses**: its per-file report
**Requirement**: RULE-03

**Done when**:

- [x] The deliverable above is in place and the build gate passes
- [x] Gate check passes: build

**Tests**: none
**Gate**: build

**Commit**: `docs(grill-with-docs): shorten the skill`

---

#### T36: Rewrite prototype

**What**: The three files are shortened from their per-file reports, and `UI.md` no longer fixes a top-level path (C37).
**Where**: `skills/prototype/SKILL.md`, `skills/prototype/LOGIC.md`, `skills/prototype/UI.md`
**Depends on**: T35
**Reuses**: the three per-file reports
**Requirement**: RULE-03

**Done when**:

- [x] The deliverable above is in place and the build gate passes
- [x] Gate check passes: build

**Tests**: none
**Gate**: build

**Commit**: `docs(prototype): shorten the skill and settle its contradictions`

---

#### T37: Rewrite setup-spec-driven, the last of the six

**What**: The five files are shortened from their per-file reports, the docs layout is inferred and not asked (C38), and the GitHub seed has one read command (C39). The Task ends when the six neighboring skills hold at most 7,500 words together and every row C1 to C39 of `design.md` holds in the final files.
**Where**: `skills/setup-spec-driven/SKILL.md`, `skills/setup-spec-driven/domain.md`, `skills/setup-spec-driven/issue-tracker-github.md`, `skills/setup-spec-driven/issue-tracker-gitlab.md`, `skills/setup-spec-driven/issue-tracker-local.md`
**Depends on**: T36
**Reuses**: the five per-file reports
**Requirement**: NEIGH-01, RULE-03

**Done when**:

- [x] NEIGH-01.S1, RULE-03.S1 hold in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: NEIGH-01.S1, RULE-03.S1
**Gate**: build

**Commit**: `docs(setup-spec-driven): shorten the skill and settle its contradictions`

---

#### T38: Fix the contradictions of the four unrelated skills

**What**: Rows C40 to C46 of `design.md` are settled in `caveman` and `escrita-natural`, and nothing else in the four skills changes.
**Where**: `skills/caveman/README.md`, `skills/caveman/SKILL.md`, `skills/escrita-natural/README.md`, `skills/escrita-natural/SKILL.md`
**Depends on**: T37
**Reuses**: the four per-file reports
**Requirement**: RULE-04

**Done when**:

- [x] RULE-04.S1 holds in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: RULE-04.S1
**Gate**: build

**Commit**: `docs(skills): fix the contradictions of caveman and escrita-natural`

---

### Phase 9: K9 The earlier specs and the README tell the truth

#### T39: Retire the text-pinning Scenarios of integrate-skills

**What**: Every `inspect` Scenario of the `integrate-skills` spec except READ-04.S1 gets `**Proof**: retired` and a `Changed` line naming this feature.
**Where**: `.specs/features/integrate-skills/spec.md`
**Depends on**: None
**Reuses**: `skills/spec-driven/triggers/earlier-specs.md`
**Requirement**: RETIRE-01

**Done when**:

- [x] The deliverable above is in place and the build gate passes
- [x] Gate check passes: build

**Tests**: none
**Gate**: build

**Commit**: `docs(spec): retire the text-pinning Scenarios of integrate-skills`

---

#### T40: Retire the text-pinning Scenarios of adopt-sdd-ideas

**What**: The same for every `inspect` Scenario of the `adopt-sdd-ideas` spec.
**Where**: `.specs/features/adopt-sdd-ideas/spec.md`
**Depends on**: T39
**Reuses**: `skills/spec-driven/triggers/earlier-specs.md`
**Requirement**: RETIRE-01

**Done when**:

- [x] The deliverable above is in place and the build gate passes
- [x] Gate check passes: build

**Tests**: none
**Gate**: build

**Commit**: `docs(spec): retire the text-pinning Scenarios of adopt-sdd-ideas`

---

#### T41: Retire the text-pinning Scenarios of prevent-overengineering

**What**: The same for every `inspect` Scenario of the `prevent-overengineering` spec except FIX-23.S1, FIX-24.S1 and AUD-14.S1. `validate_spec.py` then reports no error on any of the three specs.
**Where**: `.specs/features/prevent-overengineering/spec.md`
**Depends on**: T40
**Reuses**: `skills/spec-driven/triggers/earlier-specs.md`
**Requirement**: RETIRE-01

**Done when**:

- [x] RETIRE-01.S1 holds in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: RETIRE-01.S1
**Gate**: build

**Commit**: `docs(spec): retire the text-pinning Scenarios of prevent-overengineering`

---

#### T42: Bring the README up to date

**What**: `README.md` names two scopes, describes Pieces, Trigger files, the phase-start command and the Verifier agent, and no longer describes a Lessons layer. It still names the two Grilling Records that FIX-24.S1 of `prevent-overengineering` requires.
**Where**: `README.md`
**Depends on**: T41
**Reuses**: the final skills and scripts
**Requirement**: DOC-01

**Done when**:

- [x] DOC-01.S1 holds in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: DOC-01.S1
**Gate**: build

**Commit**: `docs(readme): describe the workflow as it now is`

---

### Phase 10: K11 The defects found before the trial are fixed

#### T47: Name a draft record in the phase-start block

**What**: The `Feature record:` line also finds a record that has no row in `summary.md`: a record whose header names the feature in `Specs` and reads `Status: draft` is named, with the words that it is a draft to resume.
**Where**: `skills/spec-driven/scripts/phase_start.py` (test in `tests/test_phase_start.py`, fixture under `tests/fixtures/`)
**Depends on**: None
**Reuses**: `read_record`, `_records`
**Requirement**: CTX-04

**Done when**:

- [x] CTX-04.S1 holds, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only CTX-04.S1`

**Tests**: integration
**Scenarios**: CTX-04.S1
**Gate**: full

**Commit**: `fix(scripts): name a draft record in the phase-start block`

---

#### T48: List a nested `docs/adr/` only for the paths it governs

**What**: `legacy_sources` takes the paths of the work: it lists the root `docs/adr/` and a nested `docs/adr/` only when the folder that holds it overlaps one of the paths. `prep_review.py` passes the paths under review.
**Where**: `skills/spec-driven/scripts/phase_start.py` (also `skills/spec-driven/scripts/prep_review.py`; test in `tests/test_phase_start.py`, fixture under `tests/fixtures/`)
**Depends on**: T47
**Reuses**: `_overlaps`
**Requirement**: CTX-05

**Done when**:

- [x] CTX-05.S1 holds, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only CTX-05.S1`

**Tests**: integration
**Scenarios**: CTX-05.S1
**Gate**: full

**Commit**: `fix(scripts): list a nested docs/adr only for the paths it governs`

---

#### T49: Print a feature's own Decisions once

**What**: The Decisions of the feature's own record are printed once, with their Choice, and are left out of the `Binding Decision:` lines.
**Where**: `skills/spec-driven/scripts/phase_start.py` (test in `tests/test_phase_start.py`, fixture under `tests/fixtures/`)
**Depends on**: T48
**Reuses**: `binding_decisions`, `own_decisions`
**Requirement**: CTX-06

**Done when**:

- [x] CTX-06.S1 holds, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only CTX-06.S1`

**Tests**: integration
**Scenarios**: CTX-06.S1
**Gate**: full

**Commit**: `fix(scripts): print a feature's own Decisions once`

---

#### T50: Give the Verifier one list of commands

**What**: The Verification context lists the Scenario check for the feature with `--since` and the diff base, and the Scenario check with `--all`. `agents/verifier.md` tells the Verifier to run the commands its context lists and no longer keeps a list of its own.
**Where**: `skills/spec-driven/scripts/prep_review.py` (also `agents/verifier.md`; test in `tests/test_prep_review.py`)
**Depends on**: T49
**Reuses**: `prep_verify`
**Requirement**: AGENT-02

**Done when**:

- [x] AGENT-02.S3 holds, each proven by one test that carries its ID and text
- [x] Gate check passes: full, with `--only AGENT-02.S3`

**Tests**: integration
**Scenarios**: AGENT-02.S3
**Gate**: full

**Commit**: `fix(scripts): give the Verifier one list of commands`

---

#### T51: Put three rules of the grill back

**What**: `skills/grilling/SKILL.md` again tells the agent to call out a term that conflicts with the glossary, to test a concept's boundary with a concrete case when it bears on the purpose or on a hard-to-reverse decision, and to check what the user says against the code. The Piece stays within 1,100 words.
**Where**: `skills/grilling/SKILL.md`
**Depends on**: T50
**Reuses**: the three rules of the old `skills/domain-modeling/SKILL.md` (`git show 8755d5b:skills/domain-modeling/SKILL.md`)
**Requirement**: RULE-07

**Done when**:

- [x] RULE-07.S1 holds in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: RULE-07.S1
**Gate**: build

**Commit**: `docs(grilling): put three rules of the grill back`

---

#### T52: Run the Scenario check at every Task that has a test

**What**: `execute-2-task.md` and `tasks-1-plan.md` have the Scenario check run in the gate of every Task that names a `test` Scenario, at a Quick gate as at a Full one. The per-Task Piece also runs the Build gate after the last Task of a Ticket, and no longer has the agent set a Status in a traceability table.
**Where**: `skills/spec-driven/pieces/execute-2-task.md`, `skills/spec-driven/pieces/tasks-1-plan.md`
**Depends on**: T51
**Reuses**: the gate text of both Pieces
**Requirement**: RULE-08

**Done when**:

- [x] RULE-08.S1 holds in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: RULE-08.S1
**Gate**: build

**Commit**: `docs(spec-driven): run the Scenario check at every Task that has a test`

---

#### T53: Correct five statements the check found

**What**: `execute-3-verify.md` says the Verifier never gets the cheapest model when the harness lets a model be chosen. `design-1-core.md` tells Design to add a new path to the record's Areas and run the phase-start command again. `review-1-dispositions.md` has the agent run `git status` when a reviewer returns and names the commit to restore from. `skills/tdd/SKILL.md` sends the reader back to the step after the tests, not to the gate. `test-examples.md` says a test asserts every Then step of its Scenario.
**Where**: `skills/spec-driven/pieces/execute-3-verify.md`, `skills/spec-driven/pieces/design-1-core.md`, `skills/spec-driven/pieces/review-1-dispositions.md`, `skills/tdd/SKILL.md`, `skills/tdd/triggers/test-examples.md`
**Depends on**: T52
**Reuses**: the five passages
**Requirement**: RULE-03

**Done when**:

- [x] The deliverable above is in place and the build gate passes
- [x] Gate check passes: build

**Tests**: none
**Gate**: build

**Commit**: `docs(skills): correct five statements the check before the trial found`

---

### Phase 11: K10 The shrink is tried on the smaller model

#### T45: Run the baseline trial

**What**: The skills as they were before this feature (commit `8755d5b`, checked out in a separate worktree) are installed into throwaway folders, the first trial's request is run with GLM 5.3 Flash on opencode in a fresh clone of the same project, the sessions are saved under `~/Documents/sdd-trials/`, and the report gets its baseline column. If opencode does not read the throwaway skills, or the model cannot be reached, the Task stays open and the user is told.
**Where**: `docs/research/small-model-trial-2.md`
**Depends on**: None
**Reuses**: `docs/research/small-model-trial-glm.md`; the driver and renderer saved with the first trial
**Requirement**: TRIAL-01

**Done when**:

- [x] The deliverable above is in place and the build gate passes
- [x] Gate check passes: build

**Tests**: none
**Gate**: build

**Commit**: `docs(research): report the baseline trial on opencode`

---

#### T43: Run the second trial and report it

**What**: The new skills are installed into throwaway folders, the first trial's request is run again with GLM 5.3 Flash on opencode in a fresh clone of the same project, the sessions are saved under `~/Documents/sdd-trials/`, and the report says for each of the first trial's 13 mistakes whether it occurred in the baseline run and in this one, and lists the mistakes that occurred with the new skills as items for the user to decide. If opencode does not read the throwaway skills, or the model cannot be reached, the Task stays open and the user is told.
**Where**: `docs/research/small-model-trial-2.md`
**Depends on**: T45
**Reuses**: `docs/research/small-model-trial-glm.md`; the driver and renderer saved with the first trial
**Requirement**: TRIAL-01

**Done when**:

- [x] TRIAL-01.S1 holds in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: TRIAL-01.S1
**Gate**: build

**Commit**: `docs(research): report the second trial with GLM 5.3 Flash`

---

### Phase 12: K12 Fix verification round 1

#### T54: Prove the feature's own Scenario check with a case only it catches

**What**: GATE-02.S2 is rewritten in place in `spec.md`, with a `**Changed**` line: its Given becomes a feature alpha whose report says PASS on its verdict line and marks its `inspect` Scenario ALPHA-01.S1 as GAP. The test of GATE-02.S2 carries the new text and builds its repository from a new fixture case; the fixture case it used before is removed when nothing else uses it. No production code changes.
**Where**: `tests/test_validate_state.py` (fixture under `tests/fixtures/`; the Scenario in `.specs/features/fit-smaller-models/spec.md`)
**Depends on**: None
**Reuses**: `fixtures.build_repo`, the fixture cases `state-alpha-pass` and `base`
**Requirement**: GATE-02
**Fixes**: VR1-1

**Done when**:

- [x] GATE-02.S2 holds in its rewritten form, proven by one test that carries its ID and text
- [x] With the feature's own Scenario check taken out of `validate_state.py`, that test fails; checked by applying and reverting the change
- [x] Gate check passes: full, with `--only GATE-02.S2`

**Tests**: integration
**Scenarios**: GATE-02.S2
**Gate**: full

**Commit**: `test(scripts): prove the gate's own check with an inspect Scenario`

---

#### T55: Prove that a report with no verdict line fails the gate

**What**: One test proves GATE-01.S4: a report that has the sensor result line, the independent-Verifier line and `file:line` evidence, and no verdict line, fails the completion gate with the message that names the missing line. No production code changes.
**Where**: `tests/test_validate_state.py` (fixture under `tests/fixtures/`)
**Depends on**: T54
**Reuses**: `fixtures.build_repo`, the fixture cases `base`, `state-test-scenario` and `state-complete-pass`
**Requirement**: GATE-01
**Fixes**: VR1-2

**Done when**:

- [x] GATE-01.S4 holds, proven by one test that carries its ID and text
- [x] With the error for a missing verdict line taken out of `validate_state.py`, that test fails; checked by applying and reverting the change
- [x] Gate check passes: full, with `--only GATE-01.S4`

**Tests**: integration
**Scenarios**: GATE-01.S4
**Gate**: full

**Commit**: `test(scripts): prove that a report with no verdict line fails the gate`

---

### Phase 13: K13 Fix verification round 2

#### T56: Prove that a path lists the nested ADR folders inside it

**What**: One test proves CTX-05.S2: run for the path `src/`, the phase-start block lists the root `docs/adr/` and the nested `src/billing/docs/adr/`, and not the one under `tests/fixtures/`. No production code changes.
**Where**: `tests/test_phase_start.py`
**Depends on**: None
**Reuses**: `fixtures.build_repo`, the fixture cases `phase-start` and `phase-start-nested-adr`
**Requirement**: CTX-05
**Fixes**: VR2-1

**Done when**:

- [x] CTX-05.S2 holds, proven by one test that carries its ID and text
- [x] With `or a.startswith(p + "/")` taken out of `_overlaps` in `phase_start.py`, that test fails; checked by applying and reverting the change
- [x] Gate check passes: full, with `--only CTX-05.S2`

**Tests**: integration
**Scenarios**: CTX-05.S2
**Gate**: full

**Commit**: `test(scripts): prove that a path lists the nested ADR folders inside it`

---

### Phase 14: K14 Fix verification round 3

#### T57: Say in PIECE-05.S1 where a rule may be stated in full

**What**: PIECE-05.S1 is rewritten in place in `spec.md`, with a `**Changed**` line: each of the five rules is stated in full in its home, and in no other file except `SKILL.md`. No skill file changes. The row of `design.md`'s table of homes is corrected the same way: the home is the Piece of the step, and `SKILL.md` states the rule in full as well (SR2-F12).
**Where**: `.specs/features/fit-smaller-models/spec.md` (also `.specs/features/fit-smaller-models/design.md`)
**Depends on**: None
**Reuses**: the Scenario as written
**Requirement**: PIECE-05
**Fixes**: VR3-1

**Done when**:

- [ ] PIECE-05.S1 holds in the final files, for the Verifier to confirm by reading them
- [ ] Gate check passes: build

**Tests**: inspect
**Scenarios**: PIECE-05.S1
**Gate**: build

**Commit**: `docs(spec): say where a rule may be stated in full`

---

#### T58: Prove that the Change Review context lists the binding Decisions

**What**: One test proves REV-03.S2: after commits that change `src/a.py` and `src/b.py`, `prep_review.py change demo` prints the line of the Decision whose Areas are `src/` and not the one whose Areas are `docs/`. No production code changes.
**Where**: `tests/test_prep_review.py`
**Depends on**: T57
**Reuses**: `commit_case`, the fixture cases `base`, `change-outside-base`, `change-outside-edit` and `review-decisions`
**Requirement**: REV-03
**Fixes**: VR3-2

**Done when**:

- [ ] REV-03.S2 holds, proven by one test that carries its ID and text
- [ ] With `*decision_lines(root, changed),` taken out of `prep_change`, that test fails; checked by applying and reverting the change
- [ ] Gate check passes: full, with `--only REV-03.S2`

**Tests**: integration
**Scenarios**: REV-03.S2
**Gate**: full

**Commit**: `test(scripts): prove the Change Review lists the binding Decisions`

---

#### T59: Prove that the review of a teammate's plan lists the binding Decisions

**What**: One test proves REV-03.S3: for the plan `docs/rfcs/042-billing.md`, `prep_review.py spec` prints the line of the Decision whose Areas are `docs/` and not the one whose Areas are `src/`. No production code changes.
**Where**: `tests/test_prep_review.py`
**Depends on**: T58
**Reuses**: the fixture cases `foreign-rfc` and `review-decisions`
**Requirement**: REV-03
**Fixes**: VR3-2

**Done when**:

- [ ] REV-03.S3 holds, proven by one test that carries its ID and text
- [ ] With `decision_lines(root, files)` replaced by an empty list in the foreign-plan branch, that test fails; checked by applying and reverting the change
- [ ] Gate check passes: full, with `--only REV-03.S3`

**Tests**: integration
**Scenarios**: REV-03.S3
**Gate**: full

**Commit**: `test(scripts): prove a foreign plan's review lists the Decisions`

---

#### T60: Say in the Verification context when a round is a re-verification

**What**: `prep_review.py verify` prints, for a feature that has a `validation.md` and whose last Ticket holds only Tasks with a `**Fixes**` field: a `Round:` line that names that Ticket and the report, one `Fix Task:` line per Task with what it fixes and the Scenarios it names, and a faults line that says to plant no new fault. In every other case its output stays as it is. `parse_tasks` also returns a Task's `**Fixes**` field.
**Where**: `skills/spec-driven/scripts/prep_review.py` (also `skills/spec-driven/scripts/validate_tasks.py`; test in `tests/test_prep_review.py`)
**Depends on**: T59
**Reuses**: `parse_tasks`, `parse_tickets`, the fixture cases `base` and `tasks-fix-ticket`
**Requirement**: FAIL-03
**Fixes**: D-fit-smaller-models.58

**Done when**:

- [ ] FAIL-03.S1 holds, proven by one test that carries its ID and text
- [ ] Gate check passes: full, with `--only FAIL-03.S1`

**Tests**: integration
**Scenarios**: FAIL-03.S1
**Gate**: full

**Commit**: `feat(scripts): say when a verification round is a re-verification`

---

#### T61: Have a re-verification round check only the fixes

**What**: `agents/verifier.md` gets a section for a round whose context says re-verification: check only the failed items of the report it starts from, the Scenarios the fix Tasks name, the Tasks, the gate and the Scenario commands; plant no new fault, re-planting only a surviving fault the report lists as a failed item; edit the report in place and keep the rows not checked. `execute-3-verify.md` tells the agent to leave a failed report in place. `CONTEXT.md` and `README.md` say what a re-verification round is. The word limits still hold.
**Where**: `agents/verifier.md`, `skills/spec-driven/pieces/execute-3-verify.md` (also `CONTEXT.md`, `README.md`)
**Depends on**: T60
**Reuses**: the Verifier's run steps and report template
**Requirement**: FAIL-04
**Fixes**: D-fit-smaller-models.58

**Done when**:

- [ ] FAIL-04.S1 holds in the final files, for the Verifier to confirm by reading them
- [ ] Gate check passes: build

**Tests**: inspect
**Scenarios**: FAIL-04.S1
**Gate**: build

**Commit**: `docs(agents): have a re-verification round check only the fixes`

---

### Phase 15: K15 The limits are raised and the loop's scripts are tested

#### T62: Raise the word limits in the layout check

**What**: `tests/skill_layout.py` allows 1,200 words per Piece and Trigger file and 24,000 for the Pieces and agent files together; an agent file stays at 1,600. The tests of PIECE-01.S1 and PIECE-01.S2 carry the Scenario text of the spec, and the fixture tree's over-limit Piece holds 1,201 words.
**Where**: `tests/skill_layout.py` (test in `tests/test_skill_layout.py`, fixture under `tests/fixtures/`)
**Depends on**: None
**Reuses**: `check`, the fixture tree of T1
**Requirement**: PIECE-01

**Done when**:

- [ ] PIECE-01.S1, PIECE-01.S2 hold, each proven by one test that carries its ID and text
- [ ] Gate check passes: full, with `--only PIECE-01.S1,PIECE-01.S2`

**Tests**: integration
**Scenarios**: PIECE-01.S1, PIECE-01.S2
**Gate**: full

**Commit**: `test(layout): raise the word limits to 1,200 and 24,000`

---

#### T63: Prove the per-Task command

**What**: Two tests prove PIECE-03.S2 and PIECE-03.S3 against fixture plans: one with T1 ticked and T2 unticked, one with every Task ticked. No production code changes; `task_block` was built during the loop.
**Where**: `tests/test_phase_start.py` (fixtures under `tests/fixtures/`)
**Depends on**: T62
**Reuses**: `run_script`, `build_repo`, `task_block` as built
**Requirement**: PIECE-03

**Done when**:

- [ ] PIECE-03.S2, PIECE-03.S3 hold, each proven by one test that carries its ID and text
- [ ] With `task_block` returning the first Task whatever its boxes say, the test of PIECE-03.S2 fails; checked by applying and reverting the change
- [ ] Gate check passes: full, with `--only PIECE-03.S2,PIECE-03.S3`

**Tests**: integration
**Scenarios**: PIECE-03.S2, PIECE-03.S3
**Gate**: full

**Commit**: `test(scripts): prove the per-Task command`

---

#### T64: Keep a note apart from a retired Scenario

**What**: `retire_scenarios.py` leaves a blank line between a retired Scenario's `Changed` line and a note that follows it. Three tests in a new `tests/test_retire_scenarios.py` prove LOOP-01.S1 to LOOP-01.S3 on fixture specs. The fixture of LOOP-01.S2 also holds an `inspect` Scenario without a report row and a Scenario that two tests claim, and both stay as they are (SR2-F1).
**Where**: `skills/spec-driven/scripts/retire_scenarios.py` (test in `tests/test_retire_scenarios.py`, fixtures under `tests/fixtures/`)
**Depends on**: T63
**Reuses**: `build_repo`, `run_script`, the fixture case `same-id-alpha-tested` for a proven and an unproven Scenario
**Requirement**: LOOP-01

**Done when**:

- [ ] LOOP-01.S1, LOOP-01.S2, LOOP-01.S3 hold, each proven by one test that carries its ID and text
- [ ] Gate check passes: full, with `--only LOOP-01.S1,LOOP-01.S2,LOOP-01.S3`

**Tests**: integration
**Scenarios**: LOOP-01.S1, LOOP-01.S2, LOOP-01.S3
**Gate**: full

**Commit**: `fix(scripts): keep a note apart from a retired Scenario`

---

#### T65: Prove the Verifier's fallback base

**What**: One test proves LOOP-02.S1: in a fixture repository with no `main` or `master` branch, `prep_review.py verify demo` takes the last commit that changed `spec-review-1.md` as its diff base. No production code changes.
**Where**: `tests/test_prep_review.py`
**Depends on**: T64
**Reuses**: `commit_case`, the fixture case `base`
**Requirement**: LOOP-02

**Done when**:

- [ ] LOOP-02.S1 holds, each proven by one test that carries its ID and text
- [ ] With the fallback branch of `resolve_base` taken out, that test fails; checked by applying and reverting the change
- [ ] Gate check passes: full, with `--only LOOP-02.S1`

**Tests**: integration
**Scenarios**: LOOP-02.S1
**Gate**: full

**Commit**: `test(scripts): prove the fallback base of the verification context`

---

#### T66: Prove that the spec gate reads across sub-headings

**What**: One test proves LOOP-03.S1 on a fixture spec whose `## Acceptance Criteria` holds a `###` sub-heading with a criterion that has no Scenario. No production code changes.
**Where**: `tests/test_validate_spec.py` (fixture under `tests/fixtures/`)
**Depends on**: T65
**Reuses**: `build_repo`, a new fixture spec
**Requirement**: LOOP-03

**Done when**:

- [ ] LOOP-03.S1 holds, each proven by one test that carries its ID and text
- [ ] With `section_bounds` ending a section at any deeper heading, that test fails; checked by applying and reverting the change
- [ ] Gate check passes: full, with `--only LOOP-03.S1`

**Tests**: integration
**Scenarios**: LOOP-03.S1
**Gate**: full

**Commit**: `test(scripts): prove the spec gate reads across sub-headings`

---

#### T67: Record the loop's prose rules as built

**What**: Already built, outside the flow, in the commits `eec4c26` to `7cd5a6d` of the small-model loop: every question in the reply's text and never answered by the agent, the scope question in fixed words, a harness message that is never a go-ahead, no waiver of the review read into a message, an unasked question in a Finding put to the user, plan edits committed after the Findings are applied, the spec template and not an older spec's layout, an `Unchanged Behavior` criterion only for a behaviour the user named, a fix Task that adds a Scenario first, and no option to defer an error in another feature. This Task records that work so that its Scenarios have a Task. It changes no file, and the later Tasks of this round keep those sentences.
**Where**: `skills/grilling/SKILL.md`, `skills/spec-driven/SKILL.md`, `skills/spec-driven/pieces/specify-1-start.md`, `skills/spec-driven/pieces/specify-2-write.md`, `skills/spec-driven/pieces/execute-1-start.md`, `skills/spec-driven/pieces/review-1-dispositions.md`, `skills/spec-driven/pieces/execute-3-verify.md`, `skills/spec-driven/triggers/tickets.md`
**Depends on**: T66
**Reuses**: the loop's commits, documented in `docs/research/small-model-loop/`
**Requirement**: LOOP-04, LOOP-05, LOOP-06, LOOP-07, LOOP-08

**Done when**:

- [x] LOOP-04.S1, LOOP-05.S1, LOOP-06.S1, LOOP-07.S1, LOOP-08.S1 hold in the final files, for the Verifier to confirm by reading them
- [x] Gate check passes: build

**Tests**: inspect
**Scenarios**: LOOP-04.S1, LOOP-05.S1, LOOP-06.S1, LOOP-07.S1, LOOP-08.S1
**Gate**: build

**Commit**: `chore(exp): iteration 1 to iteration 8 of the small-model loop`

---

#### T87: Reject a Proof line that names Scenarios

**What**: `parse_spec` in `scenarios_lib.py` reports a `**Proof**:` line that names a Scenario ID as a problem, with the message to give each Scenario's fence its own Proof line; the change is taken from `exp/quality-loop`. Two tests prove PROOF-01.S1 and PROOF-01.S2 on fixture specs: the prototype's `spec-proof-names-scenarios`, and one whose Proof line holds a note and no Scenario ID.
**Where**: `skills/spec-driven/scripts/scenarios_lib.py` (test in `tests/test_validate_spec.py`, fixtures under `tests/fixtures/`)
**Depends on**: T67
**Reuses**: `PROOF_RE`, `SCEN_ID_RE`, the problems of `parse_spec`, the prototype's fixture
**Requirement**: PROOF-01

**Done when**:

- [ ] PROOF-01.S1, PROOF-01.S2 hold, each proven by one test that carries its ID and text
- [ ] Gate check passes: full, with `--only PROOF-01.S1,PROOF-01.S2`

**Tests**: integration
**Scenarios**: PROOF-01.S1, PROOF-01.S2
**Gate**: full

**Commit**: `feat(scripts): reject a Proof line that names Scenarios`

---

### Phase 16: K16 The grill works from the glossary

#### T68: Print the glossary's Relationships and Rules at the start of Specify

**What**: `phase_start.py` gains `glossary_lines(root, paths)`, taken from `exp/quality-loop`, and the `specify` block prints its lines: one naming the terms, one per Relationship and one per Rule of the `CONTEXT.md` files that govern the paths, or one line saying that no glossary was found. In a repository with a `CONTEXT-MAP.md` the lines come from each context whose folder overlaps the paths.
**Where**: `skills/spec-driven/scripts/phase_start.py` (test in `tests/test_phase_start.py`, fixtures under `tests/fixtures/`)
**Depends on**: None
**Reuses**: `phase_block`, `_overlaps`, `run_script`, `build_repo`
**Requirement**: CTX-07

**Done when**:

- [ ] CTX-07.S1, CTX-07.S2, CTX-07.S3 hold, each proven by one test that carries its ID and text
- [ ] Gate check passes: full, with `--only CTX-07.S1,CTX-07.S2,CTX-07.S3`

**Tests**: integration
**Scenarios**: CTX-07.S1, CTX-07.S2, CTX-07.S3
**Gate**: full

**Commit**: `feat(scripts): print the glossary at the start of Specify`

---

#### T69: Put the glossary pass and the unasked questions into the grill

**What**: `skills/grilling/SKILL.md` and the new Trigger file `skills/grilling/triggers/escapes.md` are taken from `exp/quality-loop`: the glossary pass before the first question about the feature, with one row per glossary line and a cell that starts with `keeps`, `changes` or `undecided` (D-fit-smaller-models.71); nothing asked that the request already answers or that is about the code's shape; "Two escapes" behind its trigger; and the clauses the loop had cut (LOOP-09).
**Where**: `skills/grilling/SKILL.md` (also the new `skills/grilling/triggers/escapes.md`)
**Depends on**: T68
**Reuses**: the same two files on the prototype branch
**Requirement**: DOM-01, ASK-01, LOOP-09

**Done when**:

- [ ] ASK-01.S1 holds in the final files, for the Verifier to confirm by reading them
- [ ] Gate check passes: build

**Tests**: inspect
**Scenarios**: ASK-01.S1
**Gate**: build

**Commit**: `docs(grilling): work from the glossary before the first question`

---

#### T70: Give every question entry a Glossary line

**What**: `skills/domain-modeling/pieces/grilling-record.md` is taken from `exp/quality-loop`: the `Glossary` line as the last line of a question entry, in its rules and in its template (D-fit-smaller-models.72); an Answer line that holds only what the user picked; and a place in the Context for the glossary pass and the risk list.
**Where**: `skills/domain-modeling/pieces/grilling-record.md`
**Depends on**: T69
**Reuses**: the same file on the prototype branch
**Requirement**: DOM-02

**Done when**:

- [ ] The change is in place as described, and nothing else in the file changed
- [ ] Gate check passes: build

**Tests**: none
**Scenarios**: none
**Gate**: build

**Commit**: `docs(domain-modeling): add the Glossary line to a question entry`

---

#### T71: Write the glossary in the step after every answer

**What**: `skills/domain-modeling/SKILL.md` is taken from `exp/quality-loop`: the step after every answer is one sequence: append the question entry with its `Glossary` line, write the glossary when that line is not `no change`, then ask the next question.
**Where**: `skills/domain-modeling/SKILL.md`
**Depends on**: T70
**Reuses**: the same file on the prototype branch
**Requirement**: DOM-02

**Done when**:

- [ ] DOM-02.S1 holds in the final files, for the Verifier to confirm by reading them
- [ ] Gate check passes: build

**Tests**: inspect
**Scenarios**: DOM-02.S1
**Gate**: build

**Commit**: `docs(domain-modeling): write the glossary before the next question`

---

#### T72: Start Specify from the block's glossary lines, with a written risk check

**What**: `skills/spec-driven/pieces/specify-1-start.md` is taken from `exp/quality-loop`: the block's `Glossary` lines feed the glossary pass and the first message shows it; the risk check writes one line per risk into the record's Context, with its case, `no case` or `settled by` a Decision, and has the risk of copies that go stale (D-prevent-overengineering.5); the scope reasoning counts a business rule with no module of its own as an architectural choice. `skills/spec-driven/SKILL.md` names the glossary lines among what the block holds.
**Where**: `skills/spec-driven/pieces/specify-1-start.md` (also `skills/spec-driven/SKILL.md`, one sentence)
**Depends on**: T71
**Reuses**: the same two files on the prototype branch
**Requirement**: DOM-01, RISK-01, SCOPE-02, LOOP-09

**Done when**:

- [ ] DOM-01.S1, RISK-01.S1, SCOPE-02.S1 hold in the final files, for the Verifier to confirm by reading them
- [ ] Gate check passes: build

**Tests**: inspect
**Scenarios**: DOM-01.S1, RISK-01.S1, SCOPE-02.S1
**Gate**: build

**Commit**: `docs(specify): start the grill from the glossary and write the risk check`

---

### Phase 17: K17 Edge cases become Scenarios or questions

#### T74: Rename the gate Piece and list the edge cases when the spec is presented

**What**: `skills/spec-driven/pieces/specify-3-gate.md` becomes `specify-4-gate.md`, taken from `exp/quality-loop`: when it presents the spec, the agent lists the edge-case Scenarios it added and the defaults it settled.
**Where**: `skills/spec-driven/pieces/specify-4-gate.md` (renamed from `specify-3-gate.md`)
**Depends on**: None
**Reuses**: the same file on the prototype branch
**Requirement**: EDGE-01

**Done when**:

- [ ] The change is in place as described, and nothing else in the file changed
- [ ] Gate check passes: build

**Tests**: none
**Scenarios**: none
**Gate**: build

**Commit**: `docs(specify): list the edge cases when the spec is presented`

---

#### T75: Give the Scenarios a Piece of their own, with the boundary kinds

**What**: `skills/spec-driven/pieces/specify-3-scenarios.md` and `skills/spec-driven/pieces/specify-2-write.md` are taken from `exp/quality-loop`. The new Piece holds the Scenario rules, the seven kinds of boundary and the `Boundaries` line; it opens with the `boundaries` command and has the agent write the Meanwhile pass; a failure criterion gets a Scenario for the next ordinary action; a Given holds only what the outcome depends on and what the interface can build. The Piece that writes the criteria states a business rule in the glossary's terms and its wire contract as a criterion of its own, and its example of a concrete value is in the domain's terms (SR2-F11).
**Where**: `skills/spec-driven/pieces/specify-3-scenarios.md` (also `skills/spec-driven/pieces/specify-2-write.md`)
**Depends on**: T74
**Reuses**: the same two files on the prototype branch
**Requirement**: EDGE-01, EDGE-02, EDGE-04, EDGE-05, EDGE-06, EDGE-07

**Done when**:

- [ ] EDGE-01.S1, EDGE-02.S1, EDGE-04.S1, EDGE-05.S1, EDGE-06.S1, EDGE-07.S1 hold in the final files, for the Verifier to confirm by reading them
- [ ] Gate check passes: build

**Tests**: inspect
**Scenarios**: EDGE-01.S1, EDGE-02.S1, EDGE-04.S1, EDGE-05.S1, EDGE-06.S1, EDGE-07.S1
**Gate**: build

**Commit**: `docs(specify): give the Scenarios a Piece with the boundary kinds`

---

### Phase 18: K18 The design is grilled and keeps business rules apart

#### T76: State the separation first and ask the Core as a table

**What**: `skills/spec-driven/pieces/design-1-core.md` is taken from `exp/quality-loop`: the separation before the simplicity rules; the table of business rules with four columns, business rules only; no Interface file as a rule's module, and keeping a rule in one never offered; a rule's failure as an error in the glossary's terms; a rule's state in an object the interface creates, moving with the rule; the owner of a term; a contract choice asked. Added here, because the prototype lacks it: a row that names a Decision made by the user is let through (D-fit-smaller-models.94).
**Where**: `skills/spec-driven/pieces/design-1-core.md`
**Depends on**: None
**Reuses**: the same file on the prototype branch
**Requirement**: SEP-01, SEP-03, OWN-01

**Done when**:

- [ ] SEP-01.S1, SEP-03.S1, OWN-01.S1 hold in the final files, for the Verifier to confirm by reading them
- [ ] Gate check passes: build

**Tests**: inspect
**Scenarios**: SEP-01.S1, SEP-03.S1, OWN-01.S1
**Gate**: build

**Commit**: `docs(design): state the separation first and ask the Core as a table`

---

#### T77: Open the design's Core section with the table

**What**: `skills/spec-driven/pieces/design-2-write.md` is taken from `exp/quality-loop`: the Core section of the design template opens with the four-column table of business rules.
**Where**: `skills/spec-driven/pieces/design-2-write.md`
**Depends on**: T76
**Reuses**: the same file on the prototype branch
**Requirement**: DES-01

**Done when**:

- [ ] DES-01.S1 holds in the final files, for the Verifier to confirm by reading them
- [ ] Gate check passes: build

**Tests**: inspect
**Scenarios**: DES-01.S1
**Gate**: build

**Commit**: `docs(design): open the Core section with the table of business rules`

---

#### T86: Plan the Tasks of a feature without a design, and pin what a Task moves

**What**: `skills/spec-driven/pieces/tasks-1-plan.md` is taken from `exp/quality-loop`: a business rule goes into the module that holds it; a feature without a design puts the table of business rules to the user at the start of Tasks and writes it under `## Core` in `tasks.md`; a Task that moves code no test covers first pins the rules it moves. Added here: a row that names a Decision made by the user is let through.
**Where**: `skills/spec-driven/pieces/tasks-1-plan.md`
**Depends on**: T77
**Reuses**: the same file on the prototype branch
**Requirement**: SEP-02, MOVE-01

**Done when**:

- [ ] MOVE-01.S1 holds in the final files, for the Verifier to confirm by reading them
- [ ] Gate check passes: build

**Tests**: inspect
**Scenarios**: MOVE-01.S1
**Gate**: build

**Commit**: `docs(tasks): ask the Core for a feature without a design and pin what moves`

---

### Phase 19: K22 A plan that breaks the separation is refused

#### T88: Refuse a plan that keeps a business rule in an Interface file

**What**: A new module `skills/spec-driven/scripts/separation.py`, with no command line, holds `INTERFACE_LIBRARIES`, `source_files`, `interface_libraries` and `refusals`. `refusals(root, feature)` reads the first table of business rules in the feature's `design.md`, or in `tasks.md` when there is none, and returns one sentence for each row whose module is an Interface file. The code comes from `interface_libs`, `source_files` and `core_problems` of `phase_start.py` on `exp/quality-loop`, with `is_test_path` in place of the prototype's own pattern for test paths. The tests import the module (D-fit-smaller-models.104).
**Where**: `skills/spec-driven/scripts/separation.py` (test in the new `tests/test_separation.py`, fixtures under `tests/fixtures/`)
**Depends on**: None
**Reuses**: `is_test_path` of `scenarios_lib.py`; the prototype's fixtures `core-rule-in-interface` and `core-rule-in-module`
**Requirement**: CORE-01

**Done when**:

- [ ] CORE-01.S1, CORE-01.S2, CORE-01.S3 hold, each proven by one test that carries its ID and text
- [ ] Gate check passes: full, with `--only CORE-01.S1,CORE-01.S2,CORE-01.S3`

**Tests**: unit
**Scenarios**: CORE-01.S1, CORE-01.S2, CORE-01.S3
**Gate**: full

**Commit**: `feat(scripts): refuse a plan that keeps a business rule in an Interface file`

---

#### T89: Refuse a plan that proves a rule outside its module

**What**: `refusals` also returns a sentence for a row whose fourth column names neither the path nor the file name of the rule's module. The check applies only when the repository's tests are written in the module's language.
**Where**: `skills/spec-driven/scripts/separation.py` (test in `tests/test_separation.py`, fixtures under `tests/fixtures/`)
**Depends on**: T88
**Reuses**: the prototype's `test_extensions` and its fixtures `core-proven-elsewhere` and `core-page-script`
**Requirement**: CORE-02

**Done when**:

- [ ] CORE-02.S1, CORE-02.S2 hold, each proven by one test that carries its ID and text
- [ ] Gate check passes: full, with `--only CORE-02.S1,CORE-02.S2`

**Tests**: unit
**Scenarios**: CORE-02.S1, CORE-02.S2
**Gate**: full

**Commit**: `feat(scripts): refuse a plan that proves a rule outside its module`

---

#### T90: Let a Decision of the user take a row past the refusal

**What**: `refusals` accepts a row that holds the ID of a Decision when `.specs/decisions/<slug>.md` holds that Decision and marks it `Decided by: user`. A Decision the agent made, and an ID no record holds, change nothing.
**Where**: `skills/spec-driven/scripts/separation.py` (test in `tests/test_separation.py`, fixtures under `tests/fixtures/`)
**Depends on**: T89
**Reuses**: the fixture `core-rule-in-interface`, with a Grilling Record laid over it
**Requirement**: CORE-03

**Done when**:

- [ ] CORE-03.S1, CORE-03.S2, CORE-03.S3 hold, each proven by one test that carries its ID and text
- [ ] Gate check passes: full, with `--only CORE-03.S1,CORE-03.S2,CORE-03.S3`

**Tests**: unit
**Scenarios**: CORE-03.S1, CORE-03.S2, CORE-03.S3
**Gate**: full

**Commit**: `feat(scripts): let a Decision of the user take a row past the refusal`

---

#### T91: Stop Tasks and Execute on a refused plan

**What**: `phase_block` in `phase_start.py` calls `separation.refusals` for `tasks` and `execute` and raises `Stop` with `fix the design first, with the user.` followed by the refusals. `specify` and `design` do not check.
**Where**: `skills/spec-driven/scripts/phase_start.py` (test in `tests/test_phase_start.py`, fixtures under `tests/fixtures/`)
**Depends on**: T90
**Reuses**: `Stop`, `phase_block`, `run_script`, the fixtures of T88
**Requirement**: CORE-04

**Done when**:

- [ ] CORE-04.S1, CORE-04.S2, CORE-04.S3 hold, each proven by one test that carries its ID and text
- [ ] Gate check passes: full, with `--only CORE-04.S1,CORE-04.S2,CORE-04.S3`

**Tests**: integration
**Scenarios**: CORE-04.S1, CORE-04.S2, CORE-04.S3
**Gate**: full

**Commit**: `feat(scripts): stop Tasks and Execute on a refused plan`

---

### Phase 20: K23 The script prints Interface files and Waiting points

#### T92: List the Interface files at the start of Specify and Design

**What**: `phase_start.py` gains `interface_lines(root, paths)`, taken from `exp/quality-loop` and built on `separation.interface_libraries`. The blocks of `specify` and `design` hold one line per Interface file under the paths, or one line that says none was found; a test file is never listed.
**Where**: `skills/spec-driven/scripts/phase_start.py` (test in `tests/test_phase_start.py`, fixtures under `tests/fixtures/`)
**Depends on**: None
**Reuses**: `separation.source_files`, `separation.interface_libraries`
**Requirement**: CTX-09

**Done when**:

- [ ] CTX-09.S1, CTX-09.S2, CTX-09.S3 hold, each proven by one test that carries its ID and text
- [ ] Gate check passes: full, with `--only CTX-09.S1,CTX-09.S2,CTX-09.S3`

**Tests**: integration
**Scenarios**: CTX-09.S1, CTX-09.S2, CTX-09.S3
**Gate**: full

**Commit**: `feat(scripts): list the Interface files at the start of Specify and Design`

---

#### T93: Print the Waiting points of the code a behavior runs through

**What**: `phase_start.py` gains `waiting_lines(root, paths, limit=30)`, taken from `exp/quality-loop`, and accepts the word `boundaries` in place of a phase: it prints one line per Waiting point of the source files under the paths (D-fit-smaller-models.106), then the Interface file lines; past 30 it says how many more there are, and with none it says so.
**Where**: `skills/spec-driven/scripts/phase_start.py` (test in `tests/test_phase_start.py`, fixtures under `tests/fixtures/`)
**Depends on**: T92
**Reuses**: `separation.source_files`, `interface_lines`
**Requirement**: CTX-10

**Done when**:

- [ ] CTX-10.S1, CTX-10.S2, CTX-10.S3 hold, each proven by one test that carries its ID and text
- [ ] Gate check passes: full, with `--only CTX-10.S1,CTX-10.S2,CTX-10.S3`

**Tests**: integration
**Scenarios**: CTX-10.S1, CTX-10.S2, CTX-10.S3
**Gate**: full

**Commit**: `feat(scripts): print the Waiting points of the code a behavior runs through`

---

#### T94: Keep every path when the paths flag is repeated

**What**: `phase_start.py` takes `--paths` with `action="extend"`, so a flag given more than once adds its paths.
**Where**: `skills/spec-driven/scripts/phase_start.py` (test in `tests/test_phase_start.py`)
**Depends on**: T93
**Reuses**: the fixture `core-rule-in-interface`
**Requirement**: CTX-11

**Done when**:

- [ ] CTX-11.S1 hold, each proven by one test that carries its ID and text
- [ ] Gate check passes: full, with `--only CTX-11.S1`

**Tests**: integration
**Scenarios**: CTX-11.S1
**Gate**: full

**Commit**: `fix(scripts): keep every path when the paths flag is repeated`

---

### Phase 21: K19 Tests reach the code through the business rule, and code follows the repository

#### T78: Extend the test rule and show one bad and one good test

**What**: `skills/tdd/SKILL.md` and `skills/tdd/triggers/test-examples.md` are taken from `exp/quality-loop`: a test builds its Given, resets state and asserts through the public interface of the module that holds the rule, and never sets a field on a returned object; nothing in production code exists only for tests; a test makes its When happen; one test proves one Scenario; a fake holds no rule; one bad and one good test of the same Scenario; one Scenario per step of the loop.
**Where**: `skills/tdd/SKILL.md` (also `skills/tdd/triggers/test-examples.md`)
**Depends on**: None
**Reuses**: the same two files on the prototype branch
**Requirement**: TEST-01, TEST-02, LOOP-10

**Done when**:

- [ ] TEST-01.S1, TEST-02.S1, LOOP-10.S1 hold in the final files, for the Verifier to confirm by reading them
- [ ] Gate check passes: build

**Tests**: inspect
**Scenarios**: TEST-01.S1, TEST-02.S1, LOOP-10.S1
**Gate**: build

**Commit**: `docs(tdd): extend the test rule and show one bad and one good test`

---

#### T79: Move the file-name pattern to the shared library

**What**: `FILE_HINT_RE` moves from `validate_tasks.py` to `scenarios_lib.py`, and `validate_tasks.py` takes it from there. No behaviour changes.
**Where**: `skills/spec-driven/scripts/scenarios_lib.py` (also `skills/spec-driven/scripts/validate_tasks.py`)
**Depends on**: T78
**Reuses**: `FILE_HINT_RE` as written
**Requirement**: CTX-08

**Done when**:

- [ ] The change is in place as described, and nothing else in the file changed
- [ ] Gate check passes: build

**Tests**: none
**Scenarios**: none
**Gate**: build

**Commit**: `refactor(scripts): move the file-name pattern to the shared library`

---

#### T80: Name what to read first in the per-Task block

**What**: `phase_start.py` gains `nearest_tests(root, where, limit=3, words=())` and the per-Task rules, taken from `exp/quality-loop`: the block prints a `Rule files` line with the rule files of `standard_sources` and a `Nearest tests` line with up to three existing tests, ranked by folder, shared path and the words of the Task; each line says `none found` when there is nothing. The rules say that state changes only when the call it depends on has succeeded, and that the commit body says `Searched:` only for a search run in the Task and `Reuse:` otherwise.
**Where**: `skills/spec-driven/scripts/phase_start.py` (test in `tests/test_phase_start.py`, fixtures under `tests/fixtures/`)
**Depends on**: T79
**Reuses**: `task_block`, `standard_sources`, `is_test_path` and `FILE_HINT_RE` of `scenarios_lib.py`
**Requirement**: CTX-08

**Done when**:

- [ ] CTX-08.S1, CTX-08.S2, CTX-08.S3 hold, each proven by one test that carries its ID and text
- [ ] Gate check passes: full, with `--only CTX-08.S1,CTX-08.S2,CTX-08.S3`

**Tests**: integration
**Scenarios**: CTX-08.S1, CTX-08.S2, CTX-08.S3
**Gate**: full

**Commit**: `feat(scripts): name what to read first in the per-Task block`

---

#### T81: Read first, follow what was read, and reword a Given that cannot be built

**What**: `skills/spec-driven/pieces/execute-2-task.md` is taken from `exp/quality-loop`: the agent reads the rule files, the code beside the file it changes and the nearest tests, and follows them; a business rule goes into the module that holds it; the commit body says `Searched:` or `Reuse:`; a detail of a Given that the interface cannot build and that no Then depends on is reworded in the spec without a stop (D-fit-smaller-models.96).
**Where**: `skills/spec-driven/pieces/execute-2-task.md`
**Depends on**: T80
**Reuses**: the same file on the prototype branch
**Requirement**: CONV-01, SEP-02, STATE-01, DOUBT-01

**Done when**:

- [ ] CONV-01.S1, SEP-02.S1, STATE-01.S1, DOUBT-01.S1 hold in the final files, for the Verifier to confirm by reading them
- [ ] Gate check passes: build

**Tests**: inspect
**Scenarios**: CONV-01.S1, SEP-02.S1, STATE-01.S1, DOUBT-01.S1
**Gate**: build

**Commit**: `docs(execute): read first and follow what the repository has`

---

### Phase 22: K20 The reviewers and the Verifier check each lens

#### T82: Give the reviewers one check per Lens, and a table for them

**What**: `skills/spec-driven/pieces/review-rules.md` and `skills/spec-driven/pieces/report-format.md` are taken from `exp/quality-loop`: one check per Lens that names what to compare; the Waiting points for the boundary "meanwhile"; the `Lens checks` table of the report; and the sentence that keeping a part's own logic apart from its interface is never raised as a smell (SR2-F2).
**Where**: `skills/spec-driven/pieces/review-rules.md` (also `skills/spec-driven/pieces/report-format.md`)
**Depends on**: None
**Reuses**: the same two files on the prototype branch
**Requirement**: LENS-01, SEP-01

**Done when**:

- [ ] SEP-01.S2 holds in the final files, for the Verifier to confirm by reading them
- [ ] Gate check passes: build

**Tests**: inspect
**Scenarios**: SEP-01.S2
**Gate**: build

**Commit**: `docs(review): give the reviewers one check per Lens`

---

#### T83: Have the Verifier search the test files and say how each test makes its When happen

**What**: `agents/verifier.md` and `skills/spec-driven/pieces/execute-3-verify.md` are taken from `exp/quality-loop`: the search of the test files for private names and for assertions on a fake, a configuration or a declared shape; production code that only tests use listed apart; a test that reaches its Then by another path as a gap; the column for how each test makes its When happen; the clauses the loop had cut; and the Test-rule hits shown with a PASS.
**Where**: `agents/verifier.md` (also `skills/spec-driven/pieces/execute-3-verify.md`)
**Depends on**: T82
**Reuses**: the same two files on the prototype branch
**Requirement**: LENS-01, LOOP-09

**Done when**:

- [ ] LENS-01.S1, LOOP-09.S1 hold in the final files, for the Verifier to confirm by reading them
- [ ] Gate check passes: build

**Tests**: inspect
**Scenarios**: LENS-01.S1, LOOP-09.S1
**Gate**: build

**Commit**: `docs(verifier): search the test files and say how each test makes its When happen`

---

#### T95: Hold a Scenario added while applying Findings to the Scenario rules

**What**: `skills/spec-driven/pieces/review-1-dispositions.md` is taken from `exp/quality-loop`: a Scenario added while applying Findings follows the Scenario step's rules, so the code is read first and its Given is a state the interface builds. This makes the last Then of LOOP-06.S1 true; T67 names that Scenario.
**Where**: `skills/spec-driven/pieces/review-1-dispositions.md`
**Depends on**: T83
**Reuses**: the same file on the prototype branch
**Requirement**: LOOP-06

**Done when**:

- [ ] The last Then of LOOP-06.S1 holds in the final file, and nothing else in the file changed
- [ ] Gate check passes: build

**Tests**: none
**Scenarios**: none
**Gate**: build

**Commit**: `docs(review): hold a Scenario added from a Finding to the Scenario rules`

---

### Phase 23: K21 The README matches, and the run after the build is made

#### T84: Describe the round in the README

**What**: `README.md` describes the workflow as this feature leaves it: the glossary pass and the written risk check of the grill, the Scenario step with its boundaries, the table of business rules and the stop on a plan that breaks the separation, the Interface files and Waiting points the script prints, and the limits of 1,200 and 24,000 words.
**Where**: `README.md`
**Depends on**: None
**Reuses**: the README as it stands
**Requirement**: DOC-01

**Done when**:

- [ ] DOC-01.S1 holds in the final files, for the Verifier to confirm by reading them
- [ ] Gate check passes: build

**Tests**: inspect
**Scenarios**: DOC-01.S1
**Gate**: build

**Commit**: `docs(readme): describe the quality rounds`

---

#### T85: Make the run after the build and report it

**What**: One run is made as D-fit-smaller-models.66 says: GLM 5.3 Flash on opencode, a throwaway home with the skills installed from this branch, a fresh clone of `personal_assistant`, the question tool denied, and a request no earlier run has used. The judge plays the user by D-fit-smaller-models.65, plants faults in what the model builds and runs the model's tests. The report judges the result by the five lenses.
**Where**: `docs/research/small-model-quality-loop/after-the-build.md`
**Depends on**: T84
**Reuses**: the setup scripts under `~/Documents/sdd-trials/`, the reports of runs Q1 to Q7 as the form
**Requirement**: TRIAL-02

**Done when**:

- [ ] TRIAL-02.S1 holds in the final files, for the Verifier to confirm by reading them
- [ ] Gate check passes: build

**Tests**: inspect
**Scenarios**: TRIAL-02.S1
**Gate**: build

**Commit**: `docs(research): report the run after the build`

---
