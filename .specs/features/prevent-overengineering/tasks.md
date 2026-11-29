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
**Spec Reviews**: `.specs/features/prevent-overengineering/spec-review-1.md` (Dispositions applied)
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
**Delivers**: every grill reads the glossary, starts from the purpose, models the domain, asks only about the purpose, hard-to-reverse decisions and cheaper improvements, recommends the simplest option, and settles menial branches as one-line defaults.
**Covers**: GRL-01, GRL-02, GRL-03, GRL-05, GRL-06, GRL-07 · GRL-01.S1, GRL-02.S1, GRL-03.S1, GRL-05.S1, GRL-06.S1, GRL-07.S1
**Blocked by**: none
**Tasks**: T1, T2

### K2: Specify runs the grill and adds only what is needed
**Delivers**: Specify runs the same grill core and adds only spec-specific steps; the user confirms the scope at the end of the grill, the spec has no sweep table, the agent asks about a risk only when it names a concrete case, and every addition names its need.
**Covers**: SPC-01, SPC-02, SPC-03, SPC-04, SPC-05, SPC-06, SPC-07, SPC-08, SPC-09 · SPC-01.S1, SPC-02.S1, SPC-03.S1, SPC-04.S1, SPC-05.S1, SPC-06.S1, SPC-07.S1, SPC-08.S1, SPC-09.S1
**Blocked by**: K1
**Tasks**: T3, T4

### K3: Design puts architecture where the purpose is
**Delivers**: a design maps the spec's core domain to modules with the user, gives it typed interfaces, connectors and a coupling direction, writes each peripheral part as one typed line, and follows Postel's law at the edge.
**Covers**: DES-01, DES-02, DES-03, DES-04, DES-05, DES-06, DES-07, DES-08 · DES-01.S1, DES-02.S1, DES-03.S1, DES-04.S1, DES-05.S1, DES-06.S1, DES-07.S1, DES-08.S1
**Blocked by**: K2
**Tasks**: T5, T6

### K4: Tests check behaviour through real code
**Delivers**: functions receive the real dependencies they use, test doubles sit at the wire, tests run real code and check behaviour, and broken tests that break these rules are removed.
**Covers**: TST-01, TST-02, TST-03, TST-04 · TST-01.S1, TST-02.S1, TST-03.S1, TST-04.S1
**Blocked by**: K3
**Tasks**: T7, T8, T9

### K5: Reviews can shrink a plan
**Delivers**: both reviewers judge a Simplicity dimension that removes what no need requires, every additive Finding cites a need or a concrete case, and failure-mode checks respect the risks the grill accepted.
**Covers**: REV-01, REV-02, REV-03, REV-04, REV-05, REV-06, REV-07 · REV-01.S1, REV-02.S1, REV-03.S1, REV-04.S1, REV-05.S1, REV-06.S1, REV-07.S1
**Blocked by**: K2, K3, K4
**Tasks**: T10, T11, T12

---

## Execution Plan

Each phase is one Ticket. Phases are ordered and run sequentially - each phase completes before the next begins, and tasks within a phase execute in order.

### Phase 1: K1 The grill asks what matters, in the domain's language

```
T1 → T2
```

### Phase 2: K2 Specify runs the grill and adds only what is needed

```
T3 → T4
```

### Phase 3: K3 Design puts architecture where the purpose is

```
T5 → T6
```

### Phase 4: K4 Tests check behaviour through real code

```
T7 → T8 → T9
```

### Phase 5: K5 Reviews can shrink a plan

```
T10 → T11 → T12
```

---

## Task Breakdown

### Phase 1: K1 The grill asks what matters, in the domain's language

#### T1: Rewrite the interview rules in the grilling skill

**What**: Replace "relentlessly about every aspect" with the domain-driven core: read the glossary first, the purpose first and in the glossary's terms, questions that model the domain with terms written to the glossary as they are settled, the three kinds of question, vagueness challenged only where it bears on them, one-line defaults for menial branches, the simplest-recommendation rule with the rigor-words rule, the pattern rule, the improvement rule, and tactical patterns only with a need. Leave the Binds wording unchanged.
**Where**: `skills/grilling/SKILL.md`
**Depends on**: None
**Reuses**: the existing "One question per turn", "Two escapes" and "Say what each decision binds" sections
**Requirement**: GRL-01, GRL-02, GRL-03, GRL-05, GRL-06, GRL-07

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of GRL-01.S1, GRL-02.S1, GRL-03.S1, GRL-05.S1, GRL-06.S1 and GRL-07.S1 is stated in the file
- [ ] `rg -n "every aspect" skills/grilling/SKILL.md` finds nothing
- [ ] Gate check passes: build gate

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

- [ ] The description no longer says "relentless"
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: GRL-02.S1
**Gate**: build
**Commit**: `docs(grill-with-docs): describe the interview without "relentless"`

---

### Phase 2: K2 Specify runs the grill and adds only what is needed

#### T3: Add the need test and user-set scope to SKILL.md

**What**: Add Critical Rule 13 (the need test), say in Auto-Sizing that the agent proposes the scope as the last question of the grill and the user confirms it with every later change asked, and remove sweep wording from the scope table.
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

#### T4: Make specify.md run the grilling core and add only spec-specific steps

**What**: Replace the restated interview rules with a pointer to `grilling`, remove "Never accept fuzzy answers", the walk-every-branch rule, the branch table and the "Edge cases matter" tip, set the order (Redundant Feature question, purpose, domain and other questions, scope as the last question), turn "Close with the dimensions sweep" into the private risk check with "accept the risk" as a Decision, keep the Design-only rule for patterns, libraries and code structure with its reason, narrow the foreign-plan step and the closure gate's ambiguity rule, make the failure-mode Scenario rule follow the Grilling Record, and update the templates (no sweep table, Problem Statement asks for the purpose and core domain, failure placeholder for handled risks only, optional sections only with content).
**Where**: `skills/spec-driven/references/specify.md`
**Depends on**: T3
**Reuses**: the Implicit-Requirement Dimensions table (kept as the checklist)
**Requirement**: SPC-02, SPC-03, SPC-04, SPC-05, SPC-06, SPC-07, SPC-08, SPC-09

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of SPC-02.S1, SPC-05.S1 to SPC-09.S1 is stated in the file
- [ ] `rg -n "Never accept fuzzy|every piece of user-visible|Edge cases matter|Implicit-requirement sweep" skills/spec-driven/references/specify.md` finds nothing
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: SPC-02.S1, SPC-03.S1, SPC-04.S1, SPC-05.S1, SPC-06.S1, SPC-07.S1, SPC-08.S1, SPC-09.S1
**Gate**: build
**Commit**: `feat(spec-driven): run the grilling core in Specify and replace the sweep`

---

### Phase 3: K3 Design puts architecture where the purpose is

#### T5: Reframe design.md around the three structures and Middle Out

**What**: Load the Simplicity section of `coding-principles.md`, map the spec's core domain to modules as one grill question, describe modules, components and connectors, and allocation with Middle Out weighting and public side only, add the coupling and Postel's law rules, type the template signatures, drop the Error Handling table and per-component blocks, and replace the "Interfaces first" and 3+ split tips with the reason-based split rule.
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

**What**: Make Data Clumps and Primitive Obsession apply only to the core named by the spec, and not at all when no spec names one.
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

### Phase 4: K4 Tests check behaviour through real code

#### T7: Rewrite the mocking guide

**What**: Keep mocking at system boundaries, require real dependencies as typed parameters, forbid test-only parameters, show a double at the wire, add the behaviour-through-real-code rule (no config-only or mock-only tests, no assertions on what a double received except outbound messages) and remove the SDK-style section.
**Where**: `skills/tdd/mocking.md`
**Depends on**: T6
**Reuses**: the "When to Mock" list
**Requirement**: TST-01, TST-02, TST-03

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of TST-01.S1 and TST-02.S1 is stated in the file
- [ ] The file states the rule of TST-03.S1
- [ ] `rg -n -i "SDK" skills/tdd/mocking.md` finds nothing
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: TST-01.S1, TST-02.S1, TST-03.S1
**Gate**: build
**Commit**: `feat(tdd): inject real dependencies and test behaviour through real code`

---

#### T8: State the behaviour-test and failure-mode rules in standards.md

**What**: In section 3, state the behaviour-through-real-code rule (no config-only or mock-only tests, no assertions on what a double received except outbound messages), make "Touch it, claim it or drop it" remove a broken test that breaks the rule and re-prove its Scenario with a real test, and make the failure-mode rule of Scenario quality read the Grilling Records first.
**Where**: `skills/spec-driven/references/standards.md`
**Depends on**: T7
**Reuses**: the Implementation-Coupled Test red flags
**Requirement**: TST-03, TST-04, REV-07

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] The file states the rules of TST-03.S1 and TST-04.S1, and the record-first failure-mode rule of REV-07.S1
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: TST-03.S1, TST-04.S1, REV-07.S1
**Gate**: build
**Commit**: `feat(spec-driven): require behaviour tests and record-first failure-mode checks`

---

#### T9: State the behaviour-test rule in implement.md

**What**: Point the test rules' mocking step to `mocking.md`'s real-dependency rule, rewrite Check B's "Both may be needed" line so a call is asserted only when the outcome is an outbound message, and remove a broken test that breaks the behaviour rule, re-proving its Scenario with a real test.
**Where**: `skills/spec-driven/references/implement.md`
**Depends on**: T8
**Reuses**: the existing test rules and adequacy Check B
**Requirement**: TST-03, TST-04

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of TST-03.S1 and TST-04.S1 holds for the file
- [ ] `rg -n "Both may be needed" skills/spec-driven/references/implement.md` finds nothing
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: TST-03.S1, TST-04.S1
**Gate**: build
**Commit**: `feat(spec-driven): test behaviour through real code during Execute`

---

### Phase 5: K5 Reviews can shrink a plan

#### T10: Add Simplicity to the review report format

**What**: Add Simplicity as the ninth row of the dimension table, add the rules that an additive recommendation cites a need or a concrete case and that a removal is offered when one exists, change the Major entry to "a missing test for a failure mode the Spec handles", and state that eight-dimension reports stay valid.
**Where**: `skills/spec-driven/references/finding-format.md`
**Depends on**: T9
**Reuses**: the existing dimension table and Rules list
**Requirement**: REV-01, REV-03, REV-07

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of REV-01.S1 (for this file), REV-03.S1 and REV-07.S1 (for this file) is stated in the file
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: REV-01.S1, REV-03.S1, REV-07.S1
**Gate**: build
**Commit**: `feat(spec-driven): add the Simplicity dimension to review reports`

---

#### T11: Give the Spec Reviewer the Simplicity dimension

**What**: Assess eight dimensions, add the Simplicity block with Speculative Generality moved into it, make the Verification failure-mode check read the Grilling Records first, and replace the `N/A` re-check under Production Risk with the concrete-case rule.
**Where**: `agents/spec-reviewer.md`
**Depends on**: T10
**Reuses**: the "What to check" structure
**Requirement**: REV-01, REV-02, REV-05, REV-06, REV-07

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of REV-02.S1, REV-05.S1, REV-06.S1 and REV-07.S1 holds for the file
- [ ] `rg -n "N/A because" agents/spec-reviewer.md` finds nothing
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: REV-01.S1, REV-02.S1, REV-05.S1, REV-06.S1, REV-07.S1
**Gate**: build
**Commit**: `feat(agents): give the Spec Reviewer a Simplicity dimension`

---

#### T12: Give the Change Reviewer the Simplicity dimension

**What**: Add the Simplicity block, limited to code the Change adds or modifies, with larger refactorings reported as one deferred line, and make the failure-mode check read the Grilling Records first.
**Where**: `agents/change-reviewer.md`
**Depends on**: T11
**Reuses**: the Spec Reviewer's Simplicity block from T11
**Requirement**: REV-01, REV-02, REV-04, REV-05, REV-07

**Tools**:

- MCP: NONE
- Skill: NONE

**Done when**:

- [ ] Each Then step of REV-04.S1 is stated in the file, and REV-02.S1, REV-05.S1 and REV-07.S1 hold for it
- [ ] Gate check passes: build gate

**Tests**: inspect
**Scenarios**: REV-01.S1, REV-02.S1, REV-04.S1, REV-05.S1, REV-07.S1
**Gate**: build
**Commit**: `feat(agents): give the Change Reviewer a Simplicity dimension`

---

## Phase Execution Map

```
Phase 1 (K1) → Phase 2 (K2) → Phase 3 (K3) → Phase 4 (K4) → Phase 5 (K5)

Phase 1:  T1 → T2
Phase 2:  T3 → T4
Phase 3:  T5 → T6
Phase 4:  T7 → T8 → T9
Phase 5:  T10 → T11 → T12
```

Execution is strictly sequential. 12 tasks pack into two batches (phases 1-3, then 4-5), so Execute offers batch sub-agents.
