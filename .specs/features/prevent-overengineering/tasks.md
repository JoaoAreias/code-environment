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

### K8: Scope, grill and domain model agree
**Delivers**: no file presets a scope or sizes the grill by it; every grill reads the whole domain model; `CONTEXT.md` holds terms, relationships and rules; records state the purpose.
**Covers**: AUD-01, AUD-02, AUD-10, AUD-11, AUD-14, AUD-15, AUD-18, AUD-20, AUD-22, AUD-25 · AUD-01.S1, AUD-02.S1, AUD-10.S1, AUD-11.S1, AUD-14.S1, AUD-15.S1, AUD-18.S1, AUD-20.S1, AUD-22.S1, AUD-25.S1
**Blocked by**: K7
**Tasks**: T28, T29, T30, T31, T32, T33, T34, T35, T36

### K9: Tests follow the Scenarios everywhere
**Delivers**: the Scenarios set how many tests exist; the fake rules cover library test doubles and real queries; building asks only what matters.
**Covers**: AUD-01, AUD-03, AUD-08, AUD-09, AUD-16, AUD-17, AUD-19, AUD-25 · AUD-01.S1, AUD-03.S1, AUD-08.S1, AUD-09.S1, AUD-16.S1, AUD-17.S1, AUD-19.S1, AUD-25.S1
**Blocked by**: K8
**Tasks**: T37, T38, T39, T40, T41, T42, T43

### K10: Design and architecture skills speak one language
**Delivers**: Design raises concerns only with a concrete case and names things in the domain's terms; `codebase-design` and the architecture review use the design vocabulary and follow the simplicity and test rules.
**Covers**: AUD-04, AUD-07, AUD-08, AUD-10, AUD-12, AUD-15, AUD-21 · AUD-04.S1, AUD-07.S1, AUD-08.S1, AUD-10.S1, AUD-12.S1, AUD-15.S1, AUD-21.S1
**Blocked by**: K9
**Tasks**: T44, T45, T46, T47, T48, T49

### K11: Reviewers, older contradictions and the README
**Delivers**: both reviewers need a concrete case and guard the domain rules; `prototype` and `sub-agents.md` stop contradicting themselves; the README describes the current flow.
**Covers**: AUD-01, AUD-05, AUD-06, AUD-08, AUD-13, AUD-21, AUD-23, AUD-24, AUD-25, AUD-26 · AUD-01.S1, AUD-05.S1, AUD-06.S1, AUD-08.S1, AUD-13.S1, AUD-21.S1, AUD-23.S1, AUD-24.S1, AUD-25.S1, AUD-26.S1
**Blocked by**: K10
**Tasks**: T50, T51, T52, T53, T54, T55, T56, T57, T58, T59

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

### Phase 8: K8 Scope, grill and domain model agree

```
T28 → T29 → T30 → T31 → T32 → T33 → T34 → T35 → T36
```

### Phase 9: K9 Tests follow the Scenarios everywhere

```
T37 → T38 → T39 → T40 → T41 → T42 → T43
```

### Phase 10: K10 Design and architecture skills speak one language

```
T44 → T45 → T46 → T47 → T48 → T49
```

### Phase 11: K11 Reviewers, older contradictions and the README

```
T50 → T51 → T52 → T53 → T54 → T55 → T56 → T57 → T58 → T59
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

- [x] Each Then step of FIX-10.S1 holds for the file
- [x] Gate check passes: build gate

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

- [x] Each Then step of FIX-11.S1 holds for the file
- [x] Gate check passes: build gate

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

- [x] Each Then step of FIX-12.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: FIX-12.S1
**Gate**: build
**Commit**: `docs(tdd): name the core in the seam rule`

---

### Phase 8: K8 Scope, grill and domain model agree

#### T28: Hand off bug fixes to Specify without a preset scope

**What**: Remove every "Small" preset from the hand-off (the Phase 5 title, the Small spec, "Start its Specify phase at Small scope", the sizing-rules sentence) and say Specify proposes the scope at the end of the grill; remove the "neighbouring cases" sentence and say Specify asks by the grilling rules.
**Where**: `skills/diagnosing-bugs/SKILL.md`
**Depends on**: None
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-01, AUD-20
**Fixes**: audit item 1 and B: diagnosing-bugs/SKILL.md:116,118,148-150,167

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of AUD-01.S1 and AUD-20.S1 holds for the file
- [x] `rg -n "Small|neighbouring cases" skills/diagnosing-bugs/SKILL.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-01.S1, AUD-20.S1
**Gate**: build
**Commit**: `fix(diagnosing-bugs): hand off to Specify without a preset scope`

---
#### T29: Stop presetting scope and sizing the grill in SKILL.md

**What**: Remove "(Small scope for a small fix)" from Critical Rule 8, make the Specify column of the Auto-Sizing table describe the spec each scope gets instead of a shorter or longer grill, remove "; approach question" from the Large row's Design cell so no row ties the approach question to a scope, and add `coding-principles.md` at Design to the Context Loading list.
**Where**: `skills/spec-driven/SKILL.md`
**Depends on**: T28
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-01, AUD-02, AUD-15, AUD-25
**Fixes**: audit items 1, 2, 16 and the K8 worker blocker: SKILL.md:36,61-64

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of AUD-01.S1 and AUD-02.S1 holds for the file
- [x] No row of the Auto-Sizing table mentions the approach question (the SKILL.md step of AUD-15.S1)
- [x] The Context Loading list names coding-principles.md at Design
- [x] `rg -n "Short grill|Small scope for a small fix" skills/spec-driven/SKILL.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-01.S1, AUD-02.S1, AUD-15.S1, AUD-25.S1
**Gate**: build
**Commit**: `fix(spec-driven): stop presetting scope and sizing the grill`

---
#### T30: Untie the grill from scope in specify.md

**What**: Reword "at every scope, Small included" and "At every scope" so the grill and the private risk check do not depend on a scope, drop "a short grill" from the Small template note, mark the P2 and P3 stories (rule and template) as written only when the grill settled one, and reword the Tip that says the escapes keep trivial branches cheap.
**Where**: `skills/spec-driven/references/specify.md`
**Depends on**: T29
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-02, AUD-18, AUD-25
**Fixes**: audit items 2, 13 and B: specify.md:74,103,142,205,347-387,456

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of AUD-02.S1 and AUD-18.S1 holds for the file
- [x] `rg -n "short grill|keep trivial branches cheap" skills/spec-driven/references/specify.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-02.S1, AUD-18.S1, AUD-25.S1
**Gate**: build
**Commit**: `fix(spec-driven): untie the grill from scope in specify.md`

---
#### T31: Read the whole domain model before the grill

**What**: Say the whole `CONTEXT.md` (terms, Relationships and Rules) is read before the first question, that relationships and rules the grill settles are recorded as `domain-modeling` says, and reword the sentence that says the escapes keep a trivial branch cheap.
**Where**: `skills/grilling/SKILL.md`
**Depends on**: T30
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-11, AUD-25
**Fixes**: audit items 11, 13: grilling/SKILL.md:16,22,60

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The grilling Then step of AUD-11.S1 and of AUD-25.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-11.S1, AUD-25.S1
**Gate**: build
**Commit**: `feat(grilling): read the whole domain model before the grill`

---
#### T32: Point grill-with-docs to domain-modeling for what is written

**What**: Replace the restated record and glossary steps of "What the session writes" with a pointer to `domain-modeling`, keeping only what is specific to this skill (`Specs: none` in the header and the index row).
**Where**: `skills/grill-with-docs/SKILL.md`
**Depends on**: T31
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-10
**Fixes**: audit item 10: grill-with-docs/SKILL.md:22-34

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The grill-with-docs Then step of AUD-10.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-10.S1
**Gate**: build
**Commit**: `docs(grill-with-docs): point record steps to domain-modeling`

---
#### T33: Keep relationships and rules in CONTEXT.md

**What**: Replace "It is a glossary and nothing else" with what `CONTEXT.md` now holds (terms, Relationships, Rules, no implementation details), and add that a relationship or a rule is written the moment the grill settles it.
**Where**: `skills/domain-modeling/SKILL.md`
**Depends on**: T32
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-11
**Fixes**: audit item 11: domain-modeling/SKILL.md:65-69

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The domain-modeling Then steps of AUD-11.S1 hold for the file
- [x] `rg -n "glossary and nothing else" skills/domain-modeling/SKILL.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-11.S1
**Gate**: build
**Commit**: `feat(domain-modeling): keep relationships and rules in CONTEXT.md`

---
#### T34: Add Relationships and Rules to the CONTEXT.md format

**What**: Add a Relationships section and a Rules section after the terms in the structure example, with the rules for them: one line per entry, written only when the grill settles it, no implementation details; Rules holds always-true rules and lifecycles.
**Where**: `skills/domain-modeling/CONTEXT-FORMAT.md`
**Depends on**: T33
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-11
**Fixes**: audit item 11: CONTEXT-FORMAT.md

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The CONTEXT-FORMAT Then steps of AUD-11.S1 hold for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-11.S1
**Gate**: build
**Commit**: `feat(domain-modeling): add Relationships and Rules to the format`

---
#### T35: State the purpose in a Grilling Record's Context

**What**: Add to the Context of the record template, and to the completeness rules, one line stating the purpose the grill settled, and make the Related line list the terms, relationships and rules added or changed in `CONTEXT.md`.
**Where**: `skills/domain-modeling/GRILLING-RECORD-FORMAT.md`
**Depends on**: T34
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-22
**Fixes**: audit B and the K8 worker report: GRILLING-RECORD-FORMAT.md Context and :88

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of AUD-22.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-22.S1
**Gate**: build
**Commit**: `docs(domain-modeling): state the purpose in a record's Context`

---
#### T36: Define Collaborator and Runtime facility in the glossary

**What**: Add the two terms under Tests, as D-prevent-overengineering.38 defines them.
**Where**: `CONTEXT.md`
**Depends on**: T35
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-14
**Fixes**: audit item 11: CONTEXT.md

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of AUD-14.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-14.S1
**Gate**: build
**Commit**: `docs(context): define Collaborator and Runtime facility`

---
### Phase 9: K9 Tests follow the Scenarios everywhere

#### T37: Let the Scenarios set the tests in tasks.md

**What**: Remove the depth targets by code layer (the "strong default", the Coverage Expectation column and table, "may exceed the current repo's depth") so the matrix keeps the test type, location and run command; say every `test` Scenario gets a test and no test exists without one; remove the mandatory "ASK About MCPs and Skills" step and say the agent picks tools and names them only on a Task that needs one; replace the interface-first example Tasks and the "Handles error cases from design" line.
**Where**: `skills/spec-driven/references/tasks.md`
**Depends on**: None
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-03, AUD-16, AUD-25
**Fixes**: audit items 3, 13 and B: tasks.md:67,76,97-116,157,210-217,306-347

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of AUD-03.S1 and AUD-16.S1 holds for the file, and the tasks.md step of AUD-25.S1
- [x] `rg -n "All branches|error/failure path|Key query paths|may exceed the current repo|Coverage Expectation|which tools should I use|UserService interface|error cases from design" skills/spec-driven/references/tasks.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-03.S1, AUD-16.S1, AUD-25.S1
**Gate**: build
**Commit**: `fix(spec-driven): let the Scenarios set the tests in tasks.md`

---
#### T38: Drop layer coverage targets from implement.md

**What**: Make Check A require a test for every `test` Scenario of the Task and nothing by code layer (including its "(per-layer depth)" title, the "Repo depth is a floor" sentence of the Bound and the "per-layer depth met" checkbox of the template), state the two cases of AUD-09 in test rule 4 or point to `mocking.md`, and add the outbound-message exception to the shallow-pattern and anti-pattern lines about call counts.
**Where**: `skills/spec-driven/references/implement.md`
**Depends on**: T37
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-03, AUD-09, AUD-25
**Fixes**: audit items 3, 9, 13 and the K8 worker report: implement.md:88,159,169-172,179,202,209,440

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The implement.md Then steps of AUD-03.S1, AUD-09.S1 and AUD-25.S1 hold for the file
- [x] `rg -n "error/failure path|Coverage Expectation|per-layer depth|Repo depth is a floor" skills/spec-driven/references/implement.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-03.S1, AUD-09.S1, AUD-25.S1
**Gate**: build
**Commit**: `fix(spec-driven): drop layer coverage targets from implement.md`

---
#### T39: Drop layer coverage targets from validate.md

**What**: Replace the two "Per-layer Coverage Expectation" rows with a check that every `test` Scenario has its test and no test exists without one.
**Where**: `skills/spec-driven/references/validate.md`
**Depends on**: T38
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-03
**Fixes**: audit item 3: validate.md:136,305

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The validate.md Then steps of AUD-03.S1 hold for the file
- [x] `rg -n "Coverage Expectation|edge \+ error" skills/spec-driven/references/validate.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-03.S1
**Gate**: build
**Commit**: `fix(spec-driven): drop layer coverage targets from validate.md`

---
#### T40: State the two fake cases in mocking.md

**What**: Say a third-party client whose library ships a test double is passed in real with that double and gets no `Protocol` or fake class, that `Protocol` fakes are for collaborators the project owns and for libraries without one, and that a database query inside the Scenario's behaviour runs through the real repository against a local stand-in database; make the rule and the `httpx` example agree.
**Where**: `skills/tdd/mocking.md`
**Depends on**: T39
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-09
**Fixes**: audit items 7, 9: mocking.md:7,39

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The mocking.md Then steps of AUD-09.S1 hold for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-09.S1
**Gate**: build
**Commit**: `fix(tdd): use library test doubles and real queries where due`

---
#### T41: Align the test standards and Repeated Switches

**What**: In section 3, state the two cases of AUD-09 or point to `mocking.md` without contradicting it; in the Smell Baseline, fix Repeated Switches first with one shared lookup table and offer polymorphism only in the core.
**Where**: `skills/spec-driven/references/standards.md`
**Depends on**: T40
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-09, AUD-19
**Fixes**: audit items 9 and B: standards.md:37,67

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The standards.md Then step of AUD-09.S1 and each Then step of AUD-19.S1 hold for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-09.S1, AUD-19.S1
**Gate**: build
**Commit**: `fix(spec-driven): align the test standards and Repeated Switches`

---
#### T42: Drop the preset scope and share the design vocabulary in tdd

**What**: Remove "(a bug fix is a Small Specify)" and say `codebase-design` adds its terms (depth, leverage, locality, seam, adapter) on top of the vocabulary of `design.md`.
**Where**: `skills/tdd/SKILL.md`
**Depends on**: T41
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-01, AUD-08
**Fixes**: audit items 1, 8: tdd/SKILL.md:10,51

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The tdd Then steps of AUD-01.S1 and AUD-08.S1 hold for the file
- [x] `rg -n "Small Specify" skills/tdd/SKILL.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-01.S1, AUD-08.S1
**Gate**: build
**Commit**: `fix(tdd): drop the preset scope and share one design vocabulary`

---
### Phase 10: K10 Design and architecture skills speak one language

```
T44 → T45 → T46 → T47 → T48 → T49
```

### Phase 11: K11 Reviewers, older contradictions and the README

```
T50 → T51 → T52 → T53 → T54 → T55 → T56 → T57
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

- [x] Each Then step of FIX-10.S1 holds for the file
- [x] Gate check passes: build gate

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

- [x] Each Then step of FIX-11.S1 holds for the file
- [x] Gate check passes: build gate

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

- [x] Each Then step of FIX-12.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: FIX-12.S1
**Gate**: build
**Commit**: `docs(tdd): name the core in the seam rule`

---

### Phase 8: K8 Scope, grill and domain model agree

#### T28: Hand off bug fixes to Specify without a preset scope

**What**: Remove every "Small" preset from the hand-off (the Phase 5 title, the Small spec, "Start its Specify phase at Small scope", the sizing-rules sentence) and say Specify proposes the scope at the end of the grill; remove the "neighbouring cases" sentence and say Specify asks by the grilling rules.
**Where**: `skills/diagnosing-bugs/SKILL.md`
**Depends on**: None
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-01, AUD-20
**Fixes**: audit item 1 and B: diagnosing-bugs/SKILL.md:116,118,148-150,167

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of AUD-01.S1 and AUD-20.S1 holds for the file
- [x] `rg -n "Small|neighbouring cases" skills/diagnosing-bugs/SKILL.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-01.S1, AUD-20.S1
**Gate**: build
**Commit**: `fix(diagnosing-bugs): hand off to Specify without a preset scope`

---
#### T29: Stop presetting scope and sizing the grill in SKILL.md

**What**: Remove "(Small scope for a small fix)" from Critical Rule 8, make the Specify column of the Auto-Sizing table describe the spec each scope gets instead of a shorter or longer grill, remove "; approach question" from the Large row's Design cell so no row ties the approach question to a scope, and add `coding-principles.md` at Design to the Context Loading list.
**Where**: `skills/spec-driven/SKILL.md`
**Depends on**: T28
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-01, AUD-02, AUD-15, AUD-25
**Fixes**: audit items 1, 2, 16 and the K8 worker blocker: SKILL.md:36,61-64

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of AUD-01.S1 and AUD-02.S1 holds for the file
- [x] No row of the Auto-Sizing table mentions the approach question (the SKILL.md step of AUD-15.S1)
- [x] The Context Loading list names coding-principles.md at Design
- [x] `rg -n "Short grill|Small scope for a small fix" skills/spec-driven/SKILL.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-01.S1, AUD-02.S1, AUD-15.S1, AUD-25.S1
**Gate**: build
**Commit**: `fix(spec-driven): stop presetting scope and sizing the grill`

---
#### T30: Untie the grill from scope in specify.md

**What**: Reword "at every scope, Small included" and "At every scope" so the grill and the private risk check do not depend on a scope, drop "a short grill" from the Small template note, mark the P2 and P3 stories (rule and template) as written only when the grill settled one, and reword the Tip that says the escapes keep trivial branches cheap.
**Where**: `skills/spec-driven/references/specify.md`
**Depends on**: T29
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-02, AUD-18, AUD-25
**Fixes**: audit items 2, 13 and B: specify.md:74,103,142,205,347-387,456

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of AUD-02.S1 and AUD-18.S1 holds for the file
- [x] `rg -n "short grill|keep trivial branches cheap" skills/spec-driven/references/specify.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-02.S1, AUD-18.S1, AUD-25.S1
**Gate**: build
**Commit**: `fix(spec-driven): untie the grill from scope in specify.md`

---
#### T31: Read the whole domain model before the grill

**What**: Say the whole `CONTEXT.md` (terms, Relationships and Rules) is read before the first question, that relationships and rules the grill settles are recorded as `domain-modeling` says, and reword the sentence that says the escapes keep a trivial branch cheap.
**Where**: `skills/grilling/SKILL.md`
**Depends on**: T30
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-11, AUD-25
**Fixes**: audit items 11, 13: grilling/SKILL.md:16,22,60

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The grilling Then step of AUD-11.S1 and of AUD-25.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-11.S1, AUD-25.S1
**Gate**: build
**Commit**: `feat(grilling): read the whole domain model before the grill`

---
#### T32: Point grill-with-docs to domain-modeling for what is written

**What**: Replace the restated record and glossary steps of "What the session writes" with a pointer to `domain-modeling`, keeping only what is specific to this skill (`Specs: none` in the header and the index row).
**Where**: `skills/grill-with-docs/SKILL.md`
**Depends on**: T31
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-10
**Fixes**: audit item 10: grill-with-docs/SKILL.md:22-34

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The grill-with-docs Then step of AUD-10.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-10.S1
**Gate**: build
**Commit**: `docs(grill-with-docs): point record steps to domain-modeling`

---
#### T33: Keep relationships and rules in CONTEXT.md

**What**: Replace "It is a glossary and nothing else" with what `CONTEXT.md` now holds (terms, Relationships, Rules, no implementation details), and add that a relationship or a rule is written the moment the grill settles it.
**Where**: `skills/domain-modeling/SKILL.md`
**Depends on**: T32
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-11
**Fixes**: audit item 11: domain-modeling/SKILL.md:65-69

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The domain-modeling Then steps of AUD-11.S1 hold for the file
- [x] `rg -n "glossary and nothing else" skills/domain-modeling/SKILL.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-11.S1
**Gate**: build
**Commit**: `feat(domain-modeling): keep relationships and rules in CONTEXT.md`

---
#### T34: Add Relationships and Rules to the CONTEXT.md format

**What**: Add a Relationships section and a Rules section after the terms in the structure example, with the rules for them: one line per entry, written only when the grill settles it, no implementation details; Rules holds always-true rules and lifecycles.
**Where**: `skills/domain-modeling/CONTEXT-FORMAT.md`
**Depends on**: T33
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-11
**Fixes**: audit item 11: CONTEXT-FORMAT.md

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The CONTEXT-FORMAT Then steps of AUD-11.S1 hold for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-11.S1
**Gate**: build
**Commit**: `feat(domain-modeling): add Relationships and Rules to the format`

---
#### T35: State the purpose in a Grilling Record's Context

**What**: Add to the Context of the record template, and to the completeness rules, one line stating the purpose the grill settled, and make the Related line list the terms, relationships and rules added or changed in `CONTEXT.md`.
**Where**: `skills/domain-modeling/GRILLING-RECORD-FORMAT.md`
**Depends on**: T34
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-22
**Fixes**: audit B and the K8 worker report: GRILLING-RECORD-FORMAT.md Context and :88

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of AUD-22.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-22.S1
**Gate**: build
**Commit**: `docs(domain-modeling): state the purpose in a record's Context`

---
#### T36: Define Collaborator and Runtime facility in the glossary

**What**: Add the two terms under Tests, as D-prevent-overengineering.38 defines them.
**Where**: `CONTEXT.md`
**Depends on**: T35
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-14
**Fixes**: audit item 11: CONTEXT.md

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of AUD-14.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-14.S1
**Gate**: build
**Commit**: `docs(context): define Collaborator and Runtime facility`

---
### Phase 9: K9 Tests follow the Scenarios everywhere

#### T37: Let the Scenarios set the tests in tasks.md

**What**: Remove the depth targets by code layer (the "strong default", the Coverage Expectation column and table, "may exceed the current repo's depth") so the matrix keeps the test type, location and run command; say every `test` Scenario gets a test and no test exists without one; remove the mandatory "ASK About MCPs and Skills" step and say the agent picks tools and names them only on a Task that needs one; replace the interface-first example Tasks and the "Handles error cases from design" line.
**Where**: `skills/spec-driven/references/tasks.md`
**Depends on**: None
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-03, AUD-16, AUD-25
**Fixes**: audit items 3, 13 and B: tasks.md:67,76,97-116,157,210-217,306-347

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of AUD-03.S1 and AUD-16.S1 holds for the file, and the tasks.md step of AUD-25.S1
- [x] `rg -n "All branches|error/failure path|Key query paths|may exceed the current repo|Coverage Expectation|which tools should I use|UserService interface|error cases from design" skills/spec-driven/references/tasks.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-03.S1, AUD-16.S1, AUD-25.S1
**Gate**: build
**Commit**: `fix(spec-driven): let the Scenarios set the tests in tasks.md`

---
#### T38: Drop layer coverage targets from implement.md

**What**: Make Check A require a test for every `test` Scenario of the Task and nothing by code layer (including its "(per-layer depth)" title, the "Repo depth is a floor" sentence of the Bound and the "per-layer depth met" checkbox of the template), state the two cases of AUD-09 in test rule 4 or point to `mocking.md`, and add the outbound-message exception to the shallow-pattern and anti-pattern lines about call counts.
**Where**: `skills/spec-driven/references/implement.md`
**Depends on**: T37
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-03, AUD-09, AUD-25
**Fixes**: audit items 3, 9, 13 and the K8 worker report: implement.md:88,159,169-172,179,202,209,440

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The implement.md Then steps of AUD-03.S1, AUD-09.S1 and AUD-25.S1 hold for the file
- [x] `rg -n "error/failure path|Coverage Expectation|per-layer depth|Repo depth is a floor" skills/spec-driven/references/implement.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-03.S1, AUD-09.S1, AUD-25.S1
**Gate**: build
**Commit**: `fix(spec-driven): drop layer coverage targets from implement.md`

---
#### T39: Drop layer coverage targets from validate.md

**What**: Replace the two "Per-layer Coverage Expectation" rows with a check that every `test` Scenario has its test and no test exists without one.
**Where**: `skills/spec-driven/references/validate.md`
**Depends on**: T38
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-03
**Fixes**: audit item 3: validate.md:136,305

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The validate.md Then steps of AUD-03.S1 hold for the file
- [x] `rg -n "Coverage Expectation|edge \+ error" skills/spec-driven/references/validate.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-03.S1
**Gate**: build
**Commit**: `fix(spec-driven): drop layer coverage targets from validate.md`

---
#### T40: State the two fake cases in mocking.md

**What**: Say a third-party client whose library ships a test double is passed in real with that double and gets no `Protocol` or fake class, that `Protocol` fakes are for collaborators the project owns and for libraries without one, and that a database query inside the Scenario's behaviour runs through the real repository against a local stand-in database; make the rule and the `httpx` example agree.
**Where**: `skills/tdd/mocking.md`
**Depends on**: T39
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-09
**Fixes**: audit items 7, 9: mocking.md:7,39

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The mocking.md Then steps of AUD-09.S1 hold for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-09.S1
**Gate**: build
**Commit**: `fix(tdd): use library test doubles and real queries where due`

---
#### T41: Align the test standards and Repeated Switches

**What**: In section 3, state the two cases of AUD-09 or point to `mocking.md` without contradicting it; in the Smell Baseline, fix Repeated Switches first with one shared lookup table and offer polymorphism only in the core.
**Where**: `skills/spec-driven/references/standards.md`
**Depends on**: T40
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-09, AUD-19
**Fixes**: audit items 9 and B: standards.md:37,67

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The standards.md Then step of AUD-09.S1 and each Then step of AUD-19.S1 hold for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-09.S1, AUD-19.S1
**Gate**: build
**Commit**: `fix(spec-driven): align the test standards and Repeated Switches`

---
#### T42: Drop the preset scope and share the design vocabulary in tdd

**What**: Remove "(a bug fix is a Small Specify)" and say `codebase-design` adds its terms (depth, leverage, locality, seam, adapter) on top of the vocabulary of `design.md`.
**Where**: `skills/tdd/SKILL.md`
**Depends on**: T41
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-01, AUD-08
**Fixes**: audit items 1, 8: tdd/SKILL.md:10,51

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The tdd Then steps of AUD-01.S1 and AUD-08.S1 hold for the file
- [x] `rg -n "Small Specify" skills/tdd/SKILL.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-01.S1, AUD-08.S1
**Gate**: build
**Commit**: `fix(tdd): drop the preset scope and share one design vocabulary`

---
#### T43: Ask during Execute only what matters

**What**: Rewrite "Before Coding" so the agent asks only when a doubt bears on the purpose or is hard to reverse and otherwise takes the simplest reading and notes it; say in the header that the file is read at Design and before every implementation.
**Where**: `skills/spec-driven/references/coding-principles.md`
**Depends on**: T42
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-17
**Fixes**: audit B: coding-principles.md:3,9-12

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of AUD-17.S1 holds for the file
- [x] `rg -n "If uncertain, ask|Present all" skills/spec-driven/references/coding-principles.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-17.S1
**Gate**: build
**Commit**: `fix(spec-driven): ask during Execute only what matters`

---
### Phase 10: K10 Design and architecture skills speak one language

#### T44: Raise design concerns only with a concrete case

**What**: Replace the must-flag-and-mitigate rule with: a concern is raised only when it names a concrete case in this feature, as one grill question with "handle it" and "accept the risk"; make Risks & Concerns list only handled concerns; point to `grilling` for design questions instead of restating its rules; say modules and public functions are named in the terms of `CONTEXT.md`; ask the approach question only when real alternatives exist, at every scope (including the scope list at the top, which says it "is always asked" at Large and Complex), and reword "no alternative scopes".
**Where**: `skills/spec-driven/references/design.md`
**Depends on**: None
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-04, AUD-10, AUD-12, AUD-15
**Fixes**: audit items 4, 10, 11, 13, B and the K8 worker report: design.md:9-10,53-61,65,71-74

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of AUD-04.S1, AUD-12.S1 and AUD-15.S1 holds for the file, and the design.md step of AUD-10.S1
- [x] `rg -n "MUST include a mitigation|always ask it|always asked|alternative scopes" skills/spec-driven/references/design.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-04.S1, AUD-10.S1, AUD-12.S1, AUD-15.S1
**Gate**: build
**Commit**: `fix(spec-driven): raise design concerns only with a concrete case`

---
#### T45: Build codebase-design on the design vocabulary

**What**: Say the vocabulary of `design.md` is the base and this skill adds depth, leverage, locality, seam and adapter; state the mapping (a seam is where a module's public interface lives, where callers and tests meet it; a `Protocol` sits at a seam only when a test must fake what is behind it; an adapter is what satisfies the interface at a seam); remove the ban on "component"; and remove "used by its own tests" from internal seams, since tests go through the interface.
**Where**: `skills/codebase-design/SKILL.md`
**Depends on**: T44
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-07, AUD-08
**Fixes**: audit items 7, 8: codebase-design/SKILL.md:12-28,62

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The codebase-design/SKILL.md Then steps of AUD-07.S1 and AUD-08.S1 hold for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-07.S1, AUD-08.S1
**Gate**: build
**Commit**: `fix(codebase-design): build on the design vocabulary`

---
#### T46: Follow the Scenario's line in DEEPENING.md

**What**: In the dependency categories, say a local stand-in database is used when the Scenario's behaviour includes the query and the repository is faked otherwise (pointing to `mocking.md`), that a third-party client uses its library's own test double when one exists, and remove "used by its own tests" from internal seams.
**Where**: `skills/codebase-design/DEEPENING.md`
**Depends on**: T45
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-07
**Fixes**: audit item 7: DEEPENING.md:13-30

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The DEEPENING.md Then steps of AUD-07.S1 hold for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-07.S1
**Gate**: build
**Commit**: `fix(codebase-design): follow the Scenario's line in DEEPENING`

---
#### T47: Drop the flexibility brief from DESIGN-IT-TWICE.md

**What**: Replace the "Maximise flexibility" sub-agent brief with a brief that keeps the design small (for example the fewest concepts a caller must learn), so no brief asks for flexibility.
**Where**: `skills/codebase-design/DESIGN-IT-TWICE.md`
**Depends on**: T46
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-07
**Fixes**: audit item 7: DESIGN-IT-TWICE.md:26

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The DESIGN-IT-TWICE.md Then step of AUD-07.S1 holds for the file
- [x] `rg -n -i "flexib" skills/codebase-design/DESIGN-IT-TWICE.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-07.S1
**Gate**: build
**Commit**: `fix(codebase-design): drop the flexibility brief`

---
#### T48: Share one vocabulary in the architecture review

**What**: Remove the ban on "component" and "boundary" and refer to the vocabulary of `design.md` plus `codebase-design`'s extra terms; point to `grilling` and `domain-modeling` for the grilling loop instead of restating their steps and drop "walk the decision tree"; add to the candidate card a field for what the deepening removes.
**Where**: `skills/improve-codebase-architecture/SKILL.md`
**Depends on**: T47
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-08, AUD-10, AUD-21
**Fixes**: audit items 8, 10 and B: improve-codebase-architecture/SKILL.md:13,45-52,66,72

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The improve-codebase-architecture Then steps of AUD-08.S1 and AUD-10.S1 hold for the file, and each Then step of AUD-21.S1
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-08.S1, AUD-10.S1, AUD-21.S1
**Gate**: build
**Commit**: `fix(architecture-review): share one vocabulary and state removals`

---
#### T49: Allow the design vocabulary in the architecture report

**What**: Remove the "Never substitute" ban on "component" and refer to the vocabulary of `design.md` plus `codebase-design`'s extra terms.
**Where**: `skills/improve-codebase-architecture/HTML-REPORT.md`
**Depends on**: T48
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-08
**Fixes**: audit item 8: HTML-REPORT.md:110-112

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The HTML-REPORT.md Then step of AUD-08.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-08.S1
**Gate**: build
**Commit**: `docs(architecture-review): allow the design vocabulary in reports`

---
### Phase 11: K11 Reviewers, older contradictions and the README

#### T50: Require a concrete case and guard names in the Change Reviewer

**What**: Say a Functional Correctness or Production Risk Finding about a failure mode names a concrete failure case and that a risk the Grilling Records accepted is not raised; add `CONTEXT.md` to "Read first" and a check that module, function and test names do not contradict it.
**Where**: `agents/change-reviewer.md`
**Depends on**: None
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-05, AUD-13
**Fixes**: audit items 5, 11: change-reviewer.md:44,69-72

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of AUD-05.S1 holds for the file, and the Change Reviewer steps of AUD-13.S1
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-05.S1, AUD-13.S1
**Gate**: build
**Commit**: `fix(agents): require a concrete case in the Change Reviewer`

---
#### T51: Narrow un-asked branches and guard the domain rules in the Spec Reviewer

**What**: Raise an un-asked branch only when it bears on the purpose or is hard to reverse and appears nowhere in the Session path, the Decisions or the listed defaults, and remove "gray areas nobody raised"; add `CONTEXT.md` to "Read first" and the three domain checks of AUD-13.
**Where**: `agents/spec-reviewer.md`
**Depends on**: T50
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-06, AUD-13
**Fixes**: audit items 6, 11: spec-reviewer.md:41-42

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of AUD-06.S1 holds for the file, and the Spec Reviewer steps of AUD-13.S1
- [x] `rg -n "gray areas" agents/spec-reviewer.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-06.S1, AUD-13.S1
**Gate**: build
**Commit**: `fix(agents): narrow un-asked branches in the Spec Reviewer`

---
#### T52: Keep prototype logic out of the real code

**What**: Remove the sentences that say the logic module lifts into the real codebase, and point to the hand-off to Specify in `SKILL.md`.
**Where**: `skills/prototype/LOGIC.md`
**Depends on**: T51
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-23
**Fixes**: audit C: prototype/LOGIC.md:24,33,58

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The LOGIC.md Then steps of AUD-23.S1 hold for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-23.S1
**Gate**: build
**Commit**: `fix(prototype): keep prototype logic out of the real code`

---
#### T53: Keep prototype variants out of the real code

**What**: Remove the instructions to fold the winner into the existing page or promote it to a real route, and point to the hand-off to Specify in `SKILL.md`.
**Where**: `skills/prototype/UI.md`
**Depends on**: T52
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-23
**Fixes**: audit C: prototype/UI.md:100-105,112

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The UI.md Then steps of AUD-23.S1 hold for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-23.S1
**Gate**: build
**Commit**: `fix(prototype): keep prototype variants out of the real code`

---
#### T54: Drop the override note from the prototype skill

**What**: Remove the paragraph that overrides `LOGIC.md` and `UI.md`, now that they agree with rule 6.
**Where**: `skills/prototype/SKILL.md`
**Depends on**: T53
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-23
**Fixes**: audit C: prototype/SKILL.md:34

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The SKILL.md Then step of AUD-23.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-23.S1
**Gate**: build
**Commit**: `docs(prototype): drop the override note`

---
#### T55: Describe a phase as one Ticket in sub-agents.md

**What**: Replace "(Foundation → Core → Integration)" with: a phase is one Ticket.
**Where**: `skills/spec-driven/references/sub-agents.md`
**Depends on**: T54
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-24
**Fixes**: audit C: sub-agents.md:9

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of AUD-24.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-24.S1
**Gate**: build
**Commit**: `docs(spec-driven): describe a phase as one Ticket`

---
#### T56: Load lessons at every Design in lessons.md

**What**: Say confirmed lessons are loaded at the start of Specify and of every Design, as `design.md` does.
**Where**: `skills/spec-driven/references/lessons.md`
**Depends on**: T55
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-25
**Fixes**: audit item 13: lessons.md:96

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The lessons.md Then step of AUD-25.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-25.S1
**Gate**: build
**Commit**: `docs(spec-driven): load lessons at every Design`

---
#### T57: Describe the current flow in the README

**What**: Rewrite the workflow steps and the skills table rows so they describe the flow as it is now, and remove "Small Specify".
**Where**: `README.md`
**Depends on**: T56
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-01, AUD-26
**Fixes**: audit items 1, 12: README.md:75-125,183-190

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The README Then step of AUD-01.S1 and each Then step of AUD-26.S1 hold for the file
- [x] `rg -n "Small Specify" README.md` finds nothing
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-01.S1, AUD-26.S1
**Gate**: build
**Commit**: `docs(readme): describe the current flow`

---

#### T58: Name both Protocol cases in the seam definition

**What**: Make the Seam definition say a `Protocol` sits at a seam only in the cases `design.md` step 5 allows: toward an outside system or volatile periphery, or where a test must fake what is behind it.
**Where**: `skills/codebase-design/SKILL.md`
**Depends on**: T57
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-08
**Fixes**: K10 worker report: codebase-design/SKILL.md:22

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] The codebase-design Then step of AUD-08.S1 about the seam holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-08.S1
**Gate**: build
**Commit**: `fix(codebase-design): name both Protocol cases in the seam definition`

---
#### T59: Add the Removes field to the report's candidate card

**What**: Add a **Removes** field to the candidate card field list, matching the field `improve-codebase-architecture/SKILL.md` defines.
**Where**: `skills/improve-codebase-architecture/HTML-REPORT.md`
**Depends on**: T58
**Reuses**: the existing file; change only what the Task names
**Requirement**: AUD-21
**Fixes**: K10 worker report: HTML-REPORT.md:44-53

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [x] Each Then step of AUD-21.S1 holds for the file
- [x] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: AUD-21.S1
**Gate**: build
**Commit**: `docs(architecture-review): show what a candidate removes in the report`

---

## Phase Execution Map

```
Phase 1 (K1) → Phase 2 (K2) → Phase 3 (K3) → Phase 4 (K4) → Phase 5 (K5) → Phase 6 (K6) → Phase 7 (K7) → Phase 8 (K8) → Phase 9 (K9) → Phase 10 (K10) → Phase 11 (K11)

Phase 1:  T1 → T2 → T3
Phase 2:  T4 → T5
Phase 3:  T6 → T7
Phase 4:  T8 → T9 → T10 → T11
Phase 5:  T12 → T13 → T14
Phase 6:  T15 → T16 → T17 → T18 → T19 → T20 → T21 → T22 → T23 → T24
Phase 7:  T25 → T26 → T27
Phase 8:  T28 → T29 → T30 → T31 → T32 → T33 → T34 → T35 → T36
Phase 9:  T37 → T38 → T39 → T40 → T41 → T42 → T43
Phase 10:  T44 → T45 → T46 → T47 → T48 → T49
Phase 11:  T50 → T51 → T52 → T53 → T54 → T55 → T56 → T57 → T58 → T59
```

Execution is strictly sequential. 14 tasks pack into two batches (phases 1-3 with 7 tasks, then phases 4-5 with 7 tasks), so Execute offers batch sub-agents. Phase 6, the fix Ticket for Verifier round 1, holds 10 tasks in one phase, so it runs as one batch.

Phases 8 to 11 are the fix Tickets of the full audit of 2026-11-30: 30 tasks in four batches, one batch per Ticket (9, 7, 6 and 10 tasks).
