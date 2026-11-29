# Prevent Overengineering Tasks

## Execution Protocol (MANDATORY -- do not skip)

Implement these tasks with the `spec-driven` skill: **activate it by name and follow its Execute flow and Critical Rules.** Do not search for skill files by filesystem path. The skill is the source of truth for the full flow (Execution Approval, per-task cycle, sub-agent delegation, adequacy review, Verifier, discrimination sensor).

**Do not start before Execution Approval:** a `/spec-review` ran, its Findings have Dispositions, and the human said to execute.

**If the skill cannot be activated, STOP and tell the user - do not proceed without it.**

**Note for this feature:** the installed spec-driven still follows the old rules until the user runs `./install.sh` after this feature (D-prevent-overengineering.31). Where the old skill and this plan disagree (the sweep, eight review dimensions, agent-chosen scope, `specify.md`'s own interview rules), this plan wins.

---

**Spec**: `.specs/features/prevent-overengineering/spec.md`
**Design**: `.specs/features/prevent-overengineering/design.md`
**Grilling Record**: `.specs/decisions/prevent-overengineering.md`
**Spec Reviews**: `.specs/features/prevent-overengineering/spec-review-1.md`, `.specs/features/prevent-overengineering/spec-review-2.md`, `.specs/features/prevent-overengineering/spec-review-3.md` (Dispositions applied)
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

### K1: The grill asks what matters, in the domain's language
**Delivers**: every grill reads the glossary, starts from the purpose, models the domain, asks only about the purpose, hard-to-reverse decisions and cheaper improvements, recommends the simplest option, and settles menial branches as one-line defaults; `domain-modeling` follows the same filter and owns what is written.
**Covers**: GRL-01, GRL-02, GRL-03, GRL-05, GRL-06, GRL-07, GRL-08 · GRL-01.S1, GRL-02.S1, GRL-03.S1, GRL-05.S1, GRL-06.S1, GRL-07.S1, GRL-08.S1
**Blocked by**: none
**Tasks**: T1, T2, T3

### K2: Specify runs the grill and adds only what is needed
**Delivers**: Specify runs the same grill core and adds only spec-specific steps; the user confirms the scope at the end of the grill, the spec has no sweep table, the agent asks about a risk only when it names a concrete case, and every addition names its need.
**Covers**: SPC-01, SPC-02, SPC-03, SPC-04, SPC-05, SPC-06, SPC-07, SPC-08, SPC-09 · SPC-01.S1, SPC-02.S1, SPC-03.S1, SPC-04.S1, SPC-05.S1, SPC-06.S1, SPC-07.S1, SPC-08.S1, SPC-09.S1
**Blocked by**: K1
**Tasks**: T4, T5

### K3: Design puts architecture where the purpose is
**Delivers**: a design maps the spec's core to modules with the user, gives it typed interfaces, connectors and a coupling direction, writes each peripheral part as one typed line, and follows Postel's law at the edge.
**Covers**: DES-01, DES-02, DES-03, DES-04, DES-05, DES-06, DES-07, DES-08 · DES-01.S1, DES-02.S1, DES-03.S1, DES-04.S1, DES-05.S1, DES-06.S1, DES-07.S1, DES-08.S1
**Blocked by**: K2
**Tasks**: T6, T7

### K4: Tests check core behaviour through real code
**Delivers**: every test proves one core behaviour by running it for real, the Scenario draws the line and everything outside it is faked through typed fakes, and broken tests that break these rules are removed.
**Covers**: TST-01, TST-02, TST-03, TST-04 · TST-01.S1, TST-02.S1, TST-03.S1, TST-04.S1
**Blocked by**: K3
**Tasks**: T8, T9, T10, T11

### K5: Reviews can shrink a plan
**Delivers**: both reviewers judge a Simplicity dimension that removes what no need requires, every additive Finding cites a need or a concrete case, and failure-mode checks respect the risks the grill accepted.
**Covers**: REV-01, REV-02, REV-03, REV-04, REV-05, REV-06, REV-07 · REV-01.S1, REV-02.S1, REV-03.S1, REV-04.S1, REV-05.S1, REV-06.S1, REV-07.S1
**Blocked by**: K2, K3, K4
**Tasks**: T12, T13, T14

### K6: Fix Verifier round 1
**Delivers**: every skill and agent file, and the glossary, that states a test rule, the fake-or-mock rule or the meaning of "the scope" agrees with the new rules, and the leftover old wording is gone.
**Covers**: FIX-01, FIX-02, FIX-03, FIX-04, FIX-05, FIX-06, FIX-07, FIX-08, FIX-09 · FIX-01.S1, FIX-02.S1, FIX-03.S1, FIX-04.S1, FIX-05.S1, FIX-06.S1, FIX-07.S1, FIX-08.S1, FIX-09.S1
**Blocked by**: K1, K2, K4, K5
**Tasks**: T15, T16, T17, T18, T19, T20, T21, T22, T23, T24

### K7: Fix K6 worker findings
**Delivers**: the remaining restatements of the test rule and of the record-writing rule point to their owners, and `tdd` describes the new Design.
**Covers**: FIX-10, FIX-11, FIX-12 · FIX-10.S1, FIX-11.S1, FIX-12.S1
**Blocked by**: K6
**Tasks**: T25, T26, T27

---

## Execution Plan

Each phase is one Ticket. Phases are ordered and run sequentially - each phase completes before the next begins, and tasks within a phase execute in order.

### Phase 1: K1 The grill asks what matters, in the domain's language

```
T1 → T2 → T3
```

### Phase 2: K2 Specify runs the grill and adds only what is needed

```
T4 → T5
```

### Phase 3: K3 Design puts architecture where the purpose is

```
T6 → T7
```

### Phase 4: K4 Tests check core behaviour through real code

```
T8 → T9 → T10 → T11
```

### Phase 5: K5 Reviews can shrink a plan

```
T12 → T13 → T14
```

### Phase 6: K6 Fix Verifier round 1

```
T15 → T16 → T17 → T18 → T19 → T20 → T21 → T22 → T23 → T24
```

### Phase 7: K7 Fix K6 worker findings

```
T25 → T26 → T27
```

---

## Task Breakdown

### Phase 1: K1 The grill asks what matters, in the domain's language

#### T1: Make the grilling skill domain-driven and ask only what matters

**What**: Replace "relentlessly about every aspect" with the domain-driven core: read the glossary first, the purpose first and in the glossary's terms, questions that model the domain, recording as `domain-modeling` says without restating it, the three kinds of question, vagueness challenged only where it bears on them, one-line defaults for menial branches, the simplest-recommendation rule with the rigor-words rule, the pattern rule, the improvement rule, and tactical patterns only with a need. Leave the Binds wording unchanged.
**Where**: `skills/grilling/SKILL.md`
**Depends on**: None
**Reuses**: the existing "One question per turn", "Two escapes" and "Say what each decision binds" sections
**Requirement**: GRL-01, GRL-02, GRL-03, GRL-05, GRL-06, GRL-07

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of GRL-01.S1, GRL-02.S1, GRL-03.S1, GRL-05.S1, GRL-06.S1 and GRL-07.S1 is stated in the file
- [x] `rg -n "every aspect" skills/grilling/SKILL.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: GRL-01.S1, GRL-02.S1, GRL-03.S1, GRL-05.S1, GRL-06.S1, GRL-07.S1
**Gate**: build
**Commit**: `feat(grilling): make the grill domain-driven and ask only what matters`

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

- [x] The description no longer says "relentless"
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: GRL-02.S1
**Gate**: build
**Commit**: `docs(grill-with-docs): describe the interview without "relentless"`

---
#### T3: Put domain-modeling's scenario habit under the grill's filter

**What**: Add the line that `grilling` decides what is asked and this skill decides what is written, and replace "Discuss concrete scenarios" with "Test boundaries that matter": a scenario only where a concept's boundary bears on the purpose or a hard-to-reverse decision, other boundaries as one-line defaults. Keep the other four habits.
**Where**: `skills/domain-modeling/SKILL.md`
**Depends on**: T2
**Reuses**: the "During the session" section
**Requirement**: GRL-08

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of GRL-08.S1 holds for the file
- [x] `rg -n "Invent scenarios that probe edge cases" skills/domain-modeling/SKILL.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: GRL-08.S1
**Gate**: build
**Commit**: `feat(domain-modeling): test only the concept boundaries that matter`

---
### Phase 2: K2 Specify runs the grill and adds only what is needed

#### T4: Add the need test, user-set scope and test-removal rule to SKILL.md

**What**: Add Critical Rule 13 (the need test), extend Execution contract rule 3 so a touched rule-breaking test is removed, never claimed (pointing to `standards.md` section 3), say in Auto-Sizing that the agent proposes the scope as the last question of the grill and the user confirms it with every later change asked, and remove sweep wording from the scope table.
**Where**: `skills/spec-driven/SKILL.md`
**Depends on**: T3
**Reuses**: the Critical Rules list, the Execution contract and the Auto-Sizing table
**Requirement**: SPC-01, SPC-03, SPC-04, TST-04

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of SPC-01.S1 is stated in Critical Rule 13
- [x] Execution contract rule 3 says a touched rule-breaking test is removed, never claimed
- [x] `rg -n -i sweep skills/spec-driven/SKILL.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: SPC-01.S1, SPC-03.S1, SPC-04.S1, TST-04.S1
**Gate**: build
**Commit**: `feat(spec-driven): add the need test and let the user set the scope`

---
#### T5: Make specify.md run the grilling core and add only spec-specific steps

**What**: Replace the restated interview rules with a pointer to `grilling`, remove "Never accept fuzzy answers", the walk-every-branch rule, the branch table and the "Edge cases matter" tip, set the order (Redundant Feature question, purpose, domain and other questions, scope as the last question), turn "Close with the dimensions sweep" into the private risk check with "accept the risk" as a Decision, keep the Design-only rule for patterns, libraries and code structure with its reason, narrow the foreign-plan step and the closure gate's ambiguity rule, make the failure-mode Scenario rule follow the Grilling Record, and update the templates (no sweep table, the Problem Statement asks for the purpose and the core, the failure placeholder for handled risks only, optional sections only with content).
**Where**: `skills/spec-driven/references/specify.md`
**Depends on**: T4
**Reuses**: the Implicit-Requirement Dimensions table (kept as the checklist)
**Requirement**: SPC-02, SPC-03, SPC-04, SPC-05, SPC-06, SPC-07, SPC-08, SPC-09

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of SPC-02.S1 and SPC-05.S1 to SPC-09.S1 is stated in the file
- [x] `rg -n "Never accept fuzzy|every piece of user-visible|Edge cases matter|Implicit-requirement sweep" skills/spec-driven/references/specify.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: SPC-02.S1, SPC-03.S1, SPC-04.S1, SPC-05.S1, SPC-06.S1, SPC-07.S1, SPC-08.S1, SPC-09.S1
**Gate**: build
**Commit**: `feat(spec-driven): run the grilling core in Specify and replace the sweep`

---
### Phase 3: K3 Design puts architecture where the purpose is

#### T6: Reframe design.md around the three structures and Middle Out

**What**: Load the Simplicity section of `coding-principles.md`, map the spec's core to modules as one grill question, describe modules, components and connectors, and allocation with Middle Out weighting and public side only, add the coupling rule (abstractions only as structural `Protocol`s toward outside systems or for dependencies a Scenario's test must fake) and Postel's law, type the template signatures, drop the Error Handling table and per-component blocks, and replace the "Interfaces first" and 3+ split tips with the reason-based split rule.
**Where**: `skills/spec-driven/references/design.md`
**Depends on**: T5
**Reuses**: the existing Load Context, Decision-recording and Tech Decisions parts
**Requirement**: DES-01, DES-02, DES-03, DES-04, DES-05, DES-06, DES-07

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of DES-01.S1 to DES-07.S1 is stated in the file
- [x] `rg -n "Interfaces first|3\+ things" skills/spec-driven/references/design.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: DES-01.S1, DES-02.S1, DES-03.S1, DES-04.S1, DES-05.S1, DES-06.S1, DES-07.S1
**Gate**: build
**Commit**: `feat(spec-driven): design the core with Middle Out over three structures`

---
#### T7: Judge type-adding smells only in the core

**What**: Make Data Clumps and Primitive Obsession apply only to the core named by the spec, and not at all when no spec names one.
**Where**: `skills/spec-driven/references/standards.md`
**Depends on**: T6
**Reuses**: the Smell Baseline entries
**Requirement**: DES-08

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of DES-08.S1 is stated in the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: DES-08.S1
**Gate**: build
**Commit**: `feat(spec-driven): judge type-adding smells only in the core`

---
### Phase 4: K4 Tests check core behaviour through real code

#### T8: Rewrite the mocking guide around the Scenario's line

**What**: Require real dependencies as typed parameters, forbid test-only parameters, rewrite "When to Mock" so the Scenario draws the line (what its behaviour includes runs for real, everything outside it, other core functionality included, is a simple fake typed by a structural `Protocol`), add the `GenerateInvoices` example and its flow variant, forbid config-only and mock-only tests and assertions on what a fake received except outbound messages, and remove the SDK-style section.
**Where**: `skills/tdd/mocking.md`
**Depends on**: T7
**Reuses**: the existing file structure
**Requirement**: TST-01, TST-02, TST-03

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of TST-01.S1 and TST-02.S1 is stated in the file
- [x] The file states the rule of TST-03.S1
- [x] `rg -n -i "SDK" skills/tdd/mocking.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: TST-01.S1, TST-02.S1, TST-03.S1
**Gate**: build
**Commit**: `feat(tdd): let the Scenario decide what a test fakes`

---
#### T9: State the behaviour-test and failure-mode rules in standards.md

**What**: In section 3, state that every test proves one core behaviour with the Scenario drawing the line and everything outside it faked, forbid config-only and mock-only tests and assertions on what a fake received except outbound messages, make "Touch it, claim it or drop it" remove a broken test that breaks the rule and re-prove its Scenario with a real test, and make the failure-mode rule of Scenario quality read the Grilling Records first.
**Where**: `skills/spec-driven/references/standards.md`
**Depends on**: T8
**Reuses**: the Implementation-Coupled Test red flags and "Touch it, claim it or drop it"
**Requirement**: TST-03, TST-04, REV-07

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The file states the rules of TST-03.S1 and TST-04.S1, and the record-first failure-mode rule of REV-07.S1
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: TST-03.S1, TST-04.S1, REV-07.S1
**Gate**: build
**Commit**: `feat(spec-driven): require behaviour tests and record-first failure-mode checks`

---
#### T10: State the behaviour-test rule in implement.md

**What**: Point the test rules' mocking step to `mocking.md`'s rule, rewrite Check B's "Both may be needed" line so a call is asserted only when the behaviour is an outbound message, and remove a broken test that breaks the behaviour rule, re-proving its Scenario with a real test.
**Where**: `skills/spec-driven/references/implement.md`
**Depends on**: T9
**Reuses**: the existing test rules and adequacy Check B
**Requirement**: TST-03, TST-04

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of TST-03.S1 and TST-04.S1 holds for the file
- [x] `rg -n "Both may be needed" skills/spec-driven/references/implement.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: TST-03.S1, TST-04.S1
**Gate**: build
**Commit**: `feat(spec-driven): test core behaviour through real code during Execute`

---
#### T11: Point coding-principles' touched-test rule at standards.md

**What**: Change the Test Integrity line about touched tests so a rule-breaking test is removed, never claimed, pointing to `standards.md` section 3.
**Where**: `skills/spec-driven/references/coding-principles.md`
**Depends on**: T10
**Reuses**: the Test Integrity list
**Requirement**: TST-04

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The line about touched tests says a rule-breaking test is removed, never claimed, and points to `standards.md` section 3
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: TST-04.S1
**Gate**: build
**Commit**: `docs(spec-driven): remove rule-breaking tests instead of claiming them`

---
### Phase 5: K5 Reviews can shrink a plan

#### T12: Add Simplicity to the review report format

**What**: Add Simplicity as the ninth row of the dimension table, add the rules that an additive recommendation cites a need or a concrete case and that a removal is offered when one exists, change the Major entry to "a missing test for a failure mode the Spec handles", and state that eight-dimension reports stay valid.
**Where**: `skills/spec-driven/references/finding-format.md`
**Depends on**: T11
**Reuses**: the existing dimension table and Rules list
**Requirement**: REV-01, REV-03, REV-07

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of REV-01.S1 (for this file), REV-03.S1 and REV-07.S1 (for this file) is stated in the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: REV-01.S1, REV-03.S1, REV-07.S1
**Gate**: build
**Commit**: `feat(spec-driven): add the Simplicity dimension to review reports`

---
#### T13: Give the Spec Reviewer the Simplicity dimension

**What**: Assess eight dimensions, add the Simplicity block with Speculative Generality moved into it, make the Verification failure-mode check read the Grilling Records first, and replace the `N/A` re-check under Production Risk with the concrete-case rule.
**Where**: `agents/spec-reviewer.md`
**Depends on**: T12
**Reuses**: the "What to check" structure
**Requirement**: REV-01, REV-02, REV-05, REV-06, REV-07

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of REV-02.S1, REV-05.S1, REV-06.S1 and REV-07.S1 holds for the file
- [x] `rg -n "N/A because" agents/spec-reviewer.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: REV-01.S1, REV-02.S1, REV-05.S1, REV-06.S1, REV-07.S1
**Gate**: build
**Commit**: `feat(agents): give the Spec Reviewer a Simplicity dimension`

---
#### T14: Give the Change Reviewer the Simplicity dimension

**What**: Add the Simplicity block, limited to code the Change adds or modifies, with larger refactorings reported as one deferred line, and make the failure-mode check read the Grilling Records first.
**Where**: `agents/change-reviewer.md`
**Depends on**: T13
**Reuses**: the Spec Reviewer's Simplicity block from T13
**Requirement**: REV-01, REV-02, REV-04, REV-05, REV-07

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of REV-04.S1 is stated in the file, and REV-02.S1, REV-05.S1 and REV-07.S1 hold for it
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: REV-01.S1, REV-02.S1, REV-04.S1, REV-05.S1, REV-07.S1
**Gate**: build
**Commit**: `feat(agents): give the Change Reviewer a Simplicity dimension`

---

### Phase 6: K6 Fix Verifier round 1

#### T15: Align the tdd skill's anti-patterns with the test rule

**What**: Rewrite the Implementation-coupled anti-pattern so it no longer bans mocking internal collaborators on its own: a test fakes what lies outside the Scenario's behaviour and never the behaviour itself, pointing to `mocking.md`.
**Where**: `skills/tdd/SKILL.md`
**Depends on**: None
**Reuses**: the Anti-patterns list
**Requirement**: FIX-01
**Fixes**: Verifier round 1 gap (validation.md ranked gaps and batch reports): tdd/SKILL.md:55

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of FIX-01.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: FIX-01.S1
**Gate**: build
**Commit**: `fix(tdd): let the anti-patterns follow the Scenario's line`

---
#### T16: Align tests.md with the test rule

**What**: Rewrite the good and bad examples and the red flags: a good test runs real core code with a fake for a dependency outside the Scenario; bad tests fake the behaviour they should prove or only check a mock call; asserting a charge sent to a payment service is allowed as an outbound message.
**Where**: `skills/tdd/tests.md`
**Depends on**: T15
**Reuses**: the existing examples and red-flag list
**Requirement**: FIX-02
**Fixes**: Verifier round 1 gap (validation.md ranked gaps and batch reports): tdd/tests.md:5,32-42

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of FIX-02.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: FIX-02.S1
**Gate**: build
**Commit**: `fix(tdd): rewrite the test examples around the Scenario's line`

---
#### T17: Align the Change Reviewer's removed-test check and dimension list

**What**: Let a deleted test have been unclaimed or have broken the test rule, each with a `Removed test:` Claim, and move the check against active Decisions under Practical Judgment.
**Where**: `agents/change-reviewer.md`
**Depends on**: T16
**Reuses**: the Verification and Practical Judgment checks
**Requirement**: FIX-03
**Fixes**: Verifier round 1 gap (validation.md ranked gaps and batch reports): change-reviewer.md:56 and the Decisions bullet

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of FIX-03.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: FIX-03.S1
**Gate**: build
**Commit**: `fix(agents): accept rule-breaking test removals in the Change Reviewer`

---
#### T18: Split collaborators from runtime facilities in mocking.md

**What**: State that collaborators are passed in and faked through a structural `Protocol`, and that runtime facilities (the clock, sleeping, randomness, environment variables) are read directly and mocked with the test framework; remove clocks from the list of faked dependencies; keep the parameter ban and the advice to patch time.
**Where**: `skills/tdd/mocking.md`
**Depends on**: T17
**Reuses**: the "When to Mock" list and the existing parameter-ban and Protocol sections
**Requirement**: FIX-04
**Fixes**: Verifier round 1 gap (validation.md ranked gaps and batch reports): mocking.md:25,37

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of FIX-04.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: FIX-04.S1
**Gate**: build
**Commit**: `fix(tdd): mock runtime facilities and pass collaborators in`

---
#### T19: State the fake-or-mock split in standards.md

**What**: In section 3, remove clocks from the list of dependencies faked through a `Protocol` and say that runtime facilities (the clock, sleeping, randomness, environment variables) are read directly and mocked with the test framework.
**Where**: `skills/spec-driven/references/standards.md`
**Depends on**: T18
**Reuses**: section 3, "What a test runs and asserts"
**Requirement**: FIX-04
**Fixes**: Verifier round 1 gap (validation.md ranked gaps and batch reports): standards.md:67

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The file states the split of FIX-04.S1
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: FIX-04.S1
**Gate**: build
**Commit**: `docs(spec-driven): state the fake-or-mock split in the test standards`

---
#### T20: State the fake-or-mock split and the new removal label in implement.md

**What**: In test rule 4, remove clocks from the list of faked dependencies and say that runtime facilities are read directly and mocked with the test framework, and relabel the example `Removed test:` line for a mock-call test as breaking the test rule.
**Where**: `skills/spec-driven/references/implement.md`
**Depends on**: T19
**Reuses**: test rule 4 and the example commit body
**Requirement**: FIX-04, FIX-08
**Fixes**: Verifier round 1 gap (validation.md ranked gaps and batch reports): implement.md:88,295

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The file states the split of FIX-04.S1
- [x] Each Then step of FIX-08.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: FIX-04.S1, FIX-08.S1
**Gate**: build
**Commit**: `docs(spec-driven): state the fake-or-mock split and relabel the removal`

---
#### T21: Give "scope" one meaning in specify.md and remove leftover wording

**What**: Rename "Keep the scope fixed" to "Keep the feature's boundary fixed" and any other use of the bare noun "the scope" for the boundary (established phrases such as "scope creep" stay), make the record-writing passage point to `domain-modeling` instead of restating its rules, and replace the "[graceful handling]" placeholders with a concrete-outcome placeholder.
**Where**: `skills/spec-driven/references/specify.md`
**Depends on**: T20
**Reuses**: the grill section and the spec templates
**Requirement**: FIX-05
**Fixes**: Verifier round 1 gap (validation.md ranked gaps and batch reports): specify.md:96,104,340,405

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of FIX-05.S1 holds for the file
- [x] `rg -n "graceful handling|Keep the scope fixed" skills/spec-driven/references/specify.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: FIX-05.S1
**Gate**: build
**Commit**: `fix(spec-driven): give scope one meaning and point record writing to domain-modeling`

---
#### T22: Describe the new Design in the Auto-Sizing table

**What**: Rewrite the Design cells of the Auto-Sizing table to name the core and the module, component-connector and allocation structures.
**Where**: `skills/spec-driven/SKILL.md`
**Depends on**: T21
**Reuses**: the Auto-Sizing table
**Requirement**: FIX-06
**Fixes**: Verifier round 1 gap (validation.md ranked gaps and batch reports): SKILL.md:61-63

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of FIX-06.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: FIX-06.S1
**Gate**: build
**Commit**: `docs(spec-driven): describe the new Design in the Auto-Sizing table`

---
#### T23: Make the example review report consistent

**What**: Replace the example's citation of a design.md "Components" section with a section the template has, and make the dimension table, the Findings and the example final message give the same count.
**Where**: `skills/spec-driven/references/finding-format.md`
**Depends on**: T22
**Reuses**: the example report
**Requirement**: FIX-07
**Fixes**: Verifier round 1 gap (validation.md ranked gaps and batch reports): finding-format.md:34 and the example counts

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of FIX-07.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: FIX-07.S1
**Gate**: build
**Commit**: `docs(spec-driven): make the example review report add up`

---

#### T24: Add the removal rule to the glossary

**What**: Add to the Grandfathered Test definition that a touched test which breaks the test rule is removed, not claimed, pointing to `standards.md` section 3.
**Where**: `CONTEXT.md`
**Depends on**: T23
**Reuses**: the existing Grandfathered Test entry
**Requirement**: FIX-09
**Fixes**: spec-review-3 SR3-F3: CONTEXT.md:132

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of FIX-09.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: FIX-09.S1
**Gate**: build
**Commit**: `docs(context): remove rule-breaking grandfathered tests`

---

### Phase 7: K7 Fix K6 worker findings

#### T25: Limit implement.md's rewrite instruction to tests the Task writes

**What**: Make the last sentence of test rule 4 name a test the Task writes, so a touched pre-existing rule-breaking test still goes to the removal rule.
**Where**: `skills/spec-driven/references/implement.md`
**Depends on**: None
**Reuses**: test rule 4
**Requirement**: FIX-10
**Fixes**: K6 worker finding: implement.md:88

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of FIX-10.S1 holds for the file
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: FIX-10.S1
**Gate**: build
**Commit**: `docs(spec-driven): limit the rewrite instruction to tests the Task writes`

---
#### T26: Point specify.md's record finishing to domain-modeling

**What**: Replace the four finishing steps of step 2.5 with one instruction to finish the record as `domain-modeling` says before writing `spec.md`, and make the Tip about writing the record as you go point to `domain-modeling`.
**Where**: `skills/spec-driven/references/specify.md`
**Depends on**: T25
**Reuses**: step 2.5 and the Tips
**Requirement**: FIX-11
**Fixes**: K6 worker finding: specify.md:129-137,462

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of FIX-11.S1 holds for the file
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: FIX-11.S1
**Gate**: build
**Commit**: `docs(spec-driven): finish the record as domain-modeling says`

---
#### T27: Name the core in tdd's seam rule

**What**: Change "`design.md` names the components and their interfaces" to say it names the core and its public interfaces.
**Where**: `skills/tdd/SKILL.md`
**Depends on**: T26
**Reuses**: "Test only at agreed seams"
**Requirement**: FIX-12
**Fixes**: K6 worker finding: tdd/SKILL.md:47

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of FIX-12.S1 holds for the file
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: FIX-12.S1
**Gate**: build
**Commit**: `docs(tdd): name the core in the seam rule`

---

## Phase Execution Map

```
Phase 1 (K1) → Phase 2 (K2) → Phase 3 (K3) → Phase 4 (K4) → Phase 5 (K5) → Phase 6 (K6) → Phase 7 (K7)

Phase 1:  T1 → T2 → T3
Phase 2:  T4 → T5
Phase 3:  T6 → T7
Phase 4:  T8 → T9 → T10 → T11
Phase 5:  T12 → T13 → T14
Phase 6:  T15 → T16 → T17 → T18 → T19 → T20 → T21 → T22 → T23 → T24
Phase 7:  T25 → T26 → T27
```

Execution is strictly sequential. 14 tasks pack into two batches (phases 1-3 with 7 tasks, then phases 4-5 with 7 tasks), so Execute offers batch sub-agents. Phase 6, the fix Ticket for Verifier round 1, holds 10 tasks in one phase, so it runs as one batch.
