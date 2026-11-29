# Prevent Overengineering Tasks

## Execution Protocol (MANDATORY -- do not skip)

Implement these tasks with the `spec-driven` skill: **activate it by name and follow its Execute flow and Critical Rules.** Do not search for skill files by filesystem path. The skill is the source of truth for the full flow (Execution Approval, per-task cycle, sub-agent delegation, adequacy review, Verifier, discrimination sensor).

**Do not start before Execution Approval:** a `/spec-review` ran, its Findings have Dispositions, and the human said to execute.

**If the skill cannot be activated, STOP and tell the user - do not proceed without it.**

**Note for this feature:** the installed spec-driven still follows the old rules until the user runs `./install.sh` after this feature (D-prevent-overengineering.31). Where the old skill and this plan disagree (the sweep, eight review dimensions, agent-chosen scope), this plan wins.

---

**Spec**: `.specs/features/prevent-overengineering/spec.md`
**Design**: `.specs/features/prevent-overengineering/design.md`
**Grilling Record**: `.specs/decisions/prevent-overengineering.md`
**Status**: Draft

---

## Test Coverage Matrix

> Generated from codebase, project guidelines, and spec - confirm before Execute. Guidelines found: none (no `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING*`, coverage config). Existing tests: `tests/test_*.py` (`unittest`) cover the scripts and the installer, which this feature does not change.

| Code Layer | Required Test Type | Proof type | Coverage Expectation | Location Pattern | Run Command |
| ---------- | ------------------ | ---------- | -------------------- | ---------------- | ----------- |
| Skill and agent prose (`skills/**/SKILL.md`, `skills/**/references/*.md`, `skills/tdd/*.md`, `agents/*.md`) | inspect | inspect | Every `inspect` Scenario checked once by the Verifier against the final files | one row per Scenario in `validation.md`'s Scenario-Anchored table (`file:line` and reason in the evidence cell) | build gate only |
| Deterministic scripts and installer (unchanged) | none | none | - (regression only) | `tests/test_*.py` | `python3 -m unittest discover -s tests -v` |

## Gate Check Commands

> Generated from codebase - confirm before Execute.

| Gate Level | When to Use | Command |
| ---------- | ----------- | ------- |
| Quick | regression of the unchanged scripts | `python3 -m unittest discover -s tests -v` |
| Full | not used: this feature has no integration or e2e layer | `python3 -m unittest discover -s tests -v` |
| Build | every task (all tasks are prose) | `bash -n install.sh && node --check render-adapters.js && python3 -m py_compile skills/spec-driven/scripts/*.py && python3 -m unittest discover -s tests -v && python3 skills/spec-driven/scripts/validate_spec.py prevent-overengineering --root . && python3 skills/spec-driven/scripts/validate_tasks.py prevent-overengineering --root .` |

No task passes Scenario IDs to `validate_scenarios.py --only`: every Scenario is `inspect` and is proven by the Verifier.

---

## Tickets

### K1: The grill asks what matters
**Delivers**: every grill starts from the purpose, asks only about the purpose, hard-to-reverse decisions and cheaper improvements, recommends the simplest option, and settles menial branches as one-line defaults.
**Covers**: GRL-01, GRL-02, GRL-03, GRL-04, GRL-05, GRL-06 · GRL-01.S1, GRL-02.S1, GRL-03.S1, GRL-04.S1, GRL-05.S1, GRL-06.S1
**Blocked by**: none
**Tasks**: T1, T2

### K2: Specify adds only what is needed
**Delivers**: the user confirms the scope, the spec has no sweep table, the agent asks about a risk only when it names a concrete case, and every addition names its need.
**Covers**: SPC-01, SPC-02, SPC-03, SPC-04, SPC-05, SPC-06 · SPC-01.S1, SPC-02.S1, SPC-03.S1, SPC-04.S1, SPC-05.S1, SPC-06.S1
**Blocked by**: K1
**Tasks**: T3, T4

### K3: Design puts architecture where the purpose is
**Delivers**: a design names the core with the user, gives it typed interfaces, connectors and a coupling direction, writes each peripheral part as one typed line, and follows Postel's law at the edge.
**Covers**: DES-01, DES-02, DES-03, DES-04, DES-05, DES-06, DES-07, DES-08 · DES-01.S1, DES-02.S1, DES-03.S1, DES-04.S1, DES-05.S1, DES-06.S1, DES-07.S1, DES-08.S1
**Blocked by**: K2
**Tasks**: T5, T6

### K4: Tests use honest seams
**Delivers**: functions receive the real dependencies they use, test doubles sit at the wire, and tests assert outcomes instead of what a double received.
**Covers**: TST-01, TST-02, TST-03 · TST-01.S1, TST-02.S1, TST-03.S1
**Blocked by**: K3
**Tasks**: T7, T8

### K5: Reviews can shrink a plan
**Delivers**: both reviewers judge a Simplicity dimension that removes what no need requires, and every additive Finding cites a need or a concrete case.
**Covers**: REV-01, REV-02, REV-03, REV-04, REV-05, REV-06 · REV-01.S1, REV-02.S1, REV-03.S1, REV-04.S1, REV-05.S1, REV-06.S1
**Blocked by**: K2, K3, K4
**Tasks**: T9, T10, T11

---

## Execution Plan

Each phase is one Ticket. Phases are ordered and run sequentially - each phase completes before the next begins, and tasks within a phase execute in order.

### Phase 1: K1 The grill asks what matters

```
T1 → T2
```

### Phase 2: K2 Specify adds only what is needed

```
T3 → T4
```

### Phase 3: K3 Design puts architecture where the purpose is

```
T5 → T6
```

### Phase 4: K4 Tests use honest seams

```
T7 → T8
```

### Phase 5: K5 Reviews can shrink a plan

```
T9 → T10 → T11
```

---

## Task Breakdown

### Phase 1: K1 The grill asks what matters

#### T1: Rewrite the interview rules in the grilling skill

**What**: Replace "relentlessly about every aspect" with the purpose-first rule, the three kinds of question, one-line defaults for menial branches, the simplest-recommendation rule, the pattern rule, the improvement rule and the `feature` Binds default.
**Where**: `skills/grilling/SKILL.md`
**Depends on**: None
**Reuses**: the existing "One question per turn", "Two escapes" and "Say what each decision binds" sections
**Requirement**: GRL-01, GRL-02, GRL-03, GRL-04, GRL-05, GRL-06

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of GRL-01.S1 to GRL-06.S1 is stated in the file
- [ ] `rg -n "every aspect" skills/grilling/SKILL.md` finds nothing
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: GRL-01.S1, GRL-02.S1, GRL-03.S1, GRL-04.S1, GRL-05.S1, GRL-06.S1
**Gate**: build
**Commit**: `feat(grilling): start from the purpose and ask only what matters`

---

#### T2: Align the grill-with-docs description

**What**: Drop "relentless" from the description so it matches the grilling rules it loads.
**Where**: `skills/grill-with-docs/SKILL.md`
**Depends on**: T1
**Reuses**: the existing description
**Requirement**: GRL-02

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] The description no longer says "relentless"
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: GRL-02.S1
**Gate**: build
**Commit**: `docs(grill-with-docs): describe the interview without "relentless"`

---

### Phase 2: K2 Specify adds only what is needed

#### T3: Add the need test and user-set scope to SKILL.md

**What**: Add Critical Rule 13 (the need test), say in Auto-Sizing that the agent proposes the scope and the user confirms it with every later change asked, and remove sweep wording from the scope table.
**Where**: `skills/spec-driven/SKILL.md`
**Depends on**: T2
**Reuses**: the Critical Rules list and the Auto-Sizing table
**Requirement**: SPC-01, SPC-03, SPC-04

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of SPC-01.S1 is stated in Critical Rule 13
- [ ] `rg -n -i sweep skills/spec-driven/SKILL.md` finds nothing
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: SPC-01.S1, SPC-03.S1, SPC-04.S1
**Gate**: build
**Commit**: `feat(spec-driven): add the need test and let the user set the scope`

---

#### T4: Replace the sweep with a private risk check in specify.md

**What**: Add the scope question to the first message, turn "Close with the dimensions sweep" into the private risk check, remove the sweep table from the template, make the Problem Statement ask for the purpose, mark Goals, Success Criteria, Edge Cases and References as written only with content, and remove remaining sweep wording.
**Where**: `skills/spec-driven/references/specify.md`
**Depends on**: T3
**Reuses**: the Implicit-Requirement Dimensions table (kept as the checklist)
**Requirement**: SPC-02, SPC-03, SPC-04, SPC-05, SPC-06

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of SPC-02.S1, SPC-05.S1 and SPC-06.S1 is stated in the file
- [ ] Neither template contains "Implicit-requirement sweep"
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: SPC-02.S1, SPC-03.S1, SPC-04.S1, SPC-05.S1, SPC-06.S1
**Gate**: build
**Commit**: `feat(spec-driven): replace the sweep with a private risk check`

---

### Phase 3: K3 Design puts architecture where the purpose is

#### T5: Reframe design.md around the three structures and Middle Out

**What**: Load the Simplicity section of `coding-principles.md`, name the core as one grill question, describe modules, components and connectors, and allocation with Middle Out weighting and public side only, add the coupling and Postel's law rules, type the template signatures, drop the Error Handling table and per-component blocks, and replace the "Interfaces first" and 3+ split tips with the reason-based split rule.
**Where**: `skills/spec-driven/references/design.md`
**Depends on**: T4
**Reuses**: the existing Load Context, Decision-recording and Tech Decisions parts
**Requirement**: DES-01, DES-02, DES-03, DES-04, DES-05, DES-06, DES-07

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of DES-01.S1 to DES-07.S1 is stated in the file
- [ ] `rg -n "Interfaces first|3\+ things" skills/spec-driven/references/design.md` finds nothing
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: DES-01.S1, DES-02.S1, DES-03.S1, DES-04.S1, DES-05.S1, DES-06.S1, DES-07.S1
**Gate**: build
**Commit**: `feat(spec-driven): design the core with Middle Out over three structures`

---

#### T6: Judge type-adding smells only in the core

**What**: Make Data Clumps and Primitive Obsession apply only to the core.
**Where**: `skills/spec-driven/references/standards.md`
**Depends on**: T5
**Reuses**: the Smell Baseline entries
**Requirement**: DES-08

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of DES-08.S1 is stated in the file
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: DES-08.S1
**Gate**: build
**Commit**: `feat(spec-driven): judge type-adding smells only in the core`

---

### Phase 4: K4 Tests use honest seams

#### T7: Rewrite the mocking guide

**What**: Keep mocking at system boundaries, require real dependencies as typed parameters, forbid test-only parameters, show a double at the wire, add the outcome-assertion rule and remove the SDK-style section.
**Where**: `skills/tdd/mocking.md`
**Depends on**: T6
**Reuses**: the "When to Mock" list
**Requirement**: TST-01, TST-02, TST-03

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of TST-01.S1 and TST-02.S1 is stated in the file
- [ ] The file states the outcome-assertion rule of TST-03.S1
- [ ] `rg -n -i "SDK" skills/tdd/mocking.md` finds nothing
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: TST-01.S1, TST-02.S1, TST-03.S1
**Gate**: build
**Commit**: `feat(tdd): inject real dependencies and assert outcomes, not mocks`

---

#### T8: Flag assertions on test doubles in standards.md

**What**: Add to section 3's red flags: asserting what a test double received, unless the outcome is an outbound message.
**Where**: `skills/spec-driven/references/standards.md`
**Depends on**: T7
**Reuses**: the Implementation-Coupled Test red flags
**Requirement**: TST-03

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] The file states the outcome-assertion rule of TST-03.S1
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: TST-03.S1
**Gate**: build
**Commit**: `feat(spec-driven): flag assertions on what a test double received`

---

### Phase 5: K5 Reviews can shrink a plan

#### T9: Add Simplicity to the review report format

**What**: Add Simplicity as the ninth row of the dimension table, add the rules that an additive recommendation cites a need or a concrete case and that a removal is offered when one exists, and state that eight-dimension reports stay valid.
**Where**: `skills/spec-driven/references/finding-format.md`
**Depends on**: T8
**Reuses**: the existing dimension table and Rules list
**Requirement**: REV-01, REV-03

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of REV-01.S1 (for this file) and REV-03.S1 is stated in the file
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: REV-01.S1, REV-03.S1
**Gate**: build
**Commit**: `feat(spec-driven): add the Simplicity dimension to review reports`

---

#### T10: Give the Spec Reviewer the Simplicity dimension

**What**: Assess eight dimensions, add the Simplicity block with Speculative Generality moved into it, and replace the `N/A` re-check under Production Risk with the concrete-case rule.
**Where**: `agents/spec-reviewer.md`
**Depends on**: T9
**Reuses**: the "What to check" structure
**Requirement**: REV-01, REV-02, REV-05, REV-06

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of REV-02.S1, REV-05.S1 and REV-06.S1 is stated in the file
- [ ] `rg -n "N/A because" agents/spec-reviewer.md` finds nothing
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: REV-01.S1, REV-02.S1, REV-05.S1, REV-06.S1
**Gate**: build
**Commit**: `feat(agents): give the Spec Reviewer a Simplicity dimension`

---

#### T11: Give the Change Reviewer the Simplicity dimension

**What**: Add the Simplicity block, limited to code the Change adds or modifies, with larger refactorings reported as one deferred line.
**Where**: `agents/change-reviewer.md`
**Depends on**: T10
**Reuses**: the Spec Reviewer's Simplicity block from T10
**Requirement**: REV-01, REV-02, REV-04, REV-05

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of REV-04.S1 is stated in the file, and REV-02.S1 and REV-05.S1 hold for it
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: REV-01.S1, REV-02.S1, REV-04.S1, REV-05.S1
**Gate**: build
**Commit**: `feat(agents): give the Change Reviewer a Simplicity dimension`

---

## Phase Execution Map

```
Phase 1 (K1) → Phase 2 (K2) → Phase 3 (K3) → Phase 4 (K4) → Phase 5 (K5)

Phase 1:  T1 → T2
Phase 2:  T3 → T4
Phase 3:  T5 → T6
Phase 4:  T7 → T8
Phase 5:  T9 → T10 → T11
```

Execution is strictly sequential. 11 tasks pack into two batches (phases 1-3, then 4-5), so Execute offers batch sub-agents.
