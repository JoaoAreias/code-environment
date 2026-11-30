# Prevent Overengineering Design

**Spec**: `.specs/features/prevent-overengineering/spec.md`
**Grilling Record**: `.specs/decisions/prevent-overengineering.md` (Design section: D-prevent-overengineering.31; Review section: .32 to .37)
**Status**: Draft (revised after Spec Reviews SR1 and SR2)

---

## Architecture Overview

The change is prose edits to existing skill and agent files, plus one warning message and its docstring in `validate_tasks.py` (K15, K16). Each rule has one home and the other files point to it. The approach was plainly right (inline edits, D-prevent-overengineering.29), so no approach question was asked.

The core is `skills/grilling/SKILL.md`: the one interview that Specify, Design, `/grill-with-docs` and the architecture review all run (D-prevent-overengineering.32). It is domain-driven (D-prevent-overengineering.33). `specify.md` adds only spec-specific steps on top of it. `domain-modeling` is loaded beside it and owns what is written (the glossary and the Grilling Record); `grilling` owns what is asked (D-prevent-overengineering.37).

```mermaid
graph TD
    G[skills/grilling/SKILL.md<br/>core interview: glossary first, purpose first,<br/>domain questions, what to ask, simplest recommendation,<br/>improvements and patterns] --> S[spec-driven Specify]
    G --> GWD[grill-with-docs]
    G --> D[spec-driven Design]
    DM[skills/domain-modeling/SKILL.md<br/>what is written: glossary, record;<br/>scenario habit under the grill's filter] --> S & GWD & D
    SK[spec-driven/SKILL.md<br/>Critical Rule: the need test<br/>scope at the end of the grill] --> S & D & SR & CR
    SP[references/specify.md<br/>spec-specific steps only: order, risk check,<br/>what-to-build improvements, template] --> S
    DS[references/design.md<br/>three structures, Middle Out from the core,<br/>coupling, Postel, typed, split rule] --> D
    ST[references/standards.md<br/>smells in the core only, behaviour tests,<br/>rule-breaking tests removed, failure modes from the record] --> D & SR & CR & E[Execute]
    MK[tdd/mocking.md<br/>real dependencies, the Scenario draws the line,<br/>fakes typed by Protocol] --> E
    CP[references/coding-principles.md<br/>rule-breaking tests removed] --> D & E
    IM[references/implement.md<br/>behaviour through real code,<br/>rule-breaking tests removed] --> E
    FF[references/finding-format.md<br/>nine dimensions, additive Findings cite a need,<br/>failure modes from the record] --> SR[spec-reviewer] & CR[change-reviewer]
```

Who reads what after the change:

| Phase or role | Reads the new rules in |
| --- | --- |
| Specify | `grilling/SKILL.md`, `domain-modeling/SKILL.md`, `spec-driven/SKILL.md`, `specify.md` |
| Design | `grilling/SKILL.md`, `domain-modeling/SKILL.md`, `design.md`, `coding-principles.md`, `standards.md` |
| Execute (tdd loop and adequacy checks) | `spec-driven/SKILL.md` (Execution contract), `tdd/mocking.md`, `implement.md`, `standards.md`, `coding-principles.md` |
| Spec Reviewer, Change Reviewer | their agent file, `finding-format.md`, `standards.md` |

---

## Code Reuse Analysis

### Reuse Table

| Planned component | Searched (terms / queries) | Nearest existing equivalent | Decision | Why |
| --- | --- | --- | --- | --- |
| Need test | `symbols --match simplicity,overengineer,yagni`; `rg -i "speculative generality"` | `coding-principles.md` Simplicity; `standards.md:40` Speculative Generality | Extend | the rule exists for code at Execute; it becomes a Critical Rule for every phase |
| Domain-driven, purpose-first grill | `rg -n "relentless\|every aspect"`; read `grilling/SKILL.md` and `specify.md` in full | `grilling/SKILL.md:6`; `specify.md:49` (read the glossary); `domain-modeling/SKILL.md` (glossary duties) | Extend in place | the interview rules already live in `grilling`; `specify.md`'s copies are removed |
| Private risk check | `rg -n -i sweep` | `specify.md:16-30,115-121` | Extend in place | the dimension table stays as the checklist; the form goes |
| Simplicity dimension | `rg -n "Speculative Generality\|seven dimensions"` | `agents/spec-reviewer.md:48`, `finding-format.md` dimension table | Extend | the Speculative Generality clause moves into it |
| Middle Out design | `rg -n -i "interfaces first\|3\+ things"` | `design.md:121-257` template and Tips | Extend in place | the template is reframed, not replaced by a new file |
| Behaviour tests through real code | `rg -n -i "dependency injection\|SDK\|Both may be needed"`; read `codebase-design/DEEPENING.md` | `tdd/mocking.md:16-60`, `standards.md:76,86`, `implement.md:88,185`, `standards.md` "Touch it, claim it or drop it", `SKILL.md:31`, `coding-principles.md:44`; `DEEPENING.md:29` (production plus test adapters; K12 adds the exception for a `Protocol` toward an outside system) | Extend in place | the boundary rule and the removal Claim exist; the injection rule and the "both may be needed" line are corrected |

No component is New.

---

## Components

Each component is one existing file. Only the public side is listed: what the file must say when done.

### `skills/grilling/SKILL.md` (core)
- **Says**: when the session keeps a glossary, read `CONTEXT.md` (and `CONTEXT-MAP.md`) before the first question; make the purpose clear first and state it in the glossary's terms; ask questions that model the domain (concepts, meaning, relationships, invariants, lifecycles), and record terms and Decisions as `domain-modeling` says without restating its rules; ask only about the purpose, hard-to-reverse decisions and improvements of the same or lower cost; challenge vagueness only where it bears on those; settle menial branches as one-line defaults at the shared-understanding check; recommend the simplest option meeting the need, never justify an option with the five rigor words, and ask for the concrete case when the user says one; propose a pattern only when it names what it removes; capability ideas are deferred in one line; tactical DDD patterns only with a need. The description and line 6 lose "relentlessly about every aspect". The Binds wording is unchanged (SR1-F2).
- **Criteria**: GRL-01, GRL-02, GRL-03, GRL-05, GRL-06, GRL-07.

### `skills/domain-modeling/SKILL.md`
- **Says**: one line at the top of "During the session": `grilling` decides what is asked, this skill decides what is written and how. "Discuss concrete scenarios" becomes "Test boundaries that matter": a concrete scenario sharpens a concept's boundary only when that boundary bears on the purpose or a hard-to-reverse decision; any other boundary is settled with the simplest rule as a one-line default. The other four habits stay, including "Update `CONTEXT.md` inline", which remains the one home of the glossary-writing rule.
- **Criteria**: GRL-08.

### `skills/grill-with-docs/SKILL.md`
- **Says**: its description no longer promises a "relentless" interview; it defers to `grilling` for what is asked.
- **Criteria**: GRL-02.

### `skills/spec-driven/SKILL.md`
- **Says**: a new Critical Rule 13, the need test; Execution contract rule 3 adds that a touched test which only asserts a configuration value, only calls a mock, or asserts what a fake received (outside outbound messages) is removed, never claimed, pointing to `standards.md` section 3; the Auto-Sizing intro says the agent proposes the scope as the last question of the grill and the user confirms it, and every later change is asked; the Auto-Sizing table has no sweep wording.
- **Criteria**: SPC-01, SPC-03, SPC-04, TST-04.

### `skills/spec-driven/references/specify.md`
- **Says**: the grill section runs the interview by `grilling` and no longer restates its rules (lines 74-81, 100-103) or adds its own ("Never accept fuzzy answers", "every piece of user-visible behavior", the branch table, "Edge cases matter"); the order is Redundant Feature question, purpose, domain and other questions, scope; "Close with the dimensions sweep" becomes the private risk check, with "accept the risk" becoming a Decision; the grill raises only what-to-build improvements and leaves patterns, libraries and code structure to Design, saying why; the foreign-plan step asks only about gaps with a concrete case; the Scenario rule requires a failure-mode Scenario only for a risk the record says to handle, and an unaddressed risk becomes a grill question; the closure gate asks about an ambiguous criterion only when the ambiguity bears on the purpose; the templates drop the sweep table, their Problem Statement asks for the purpose and the core (the part of the feature that answers it, in the glossary's terms), the failure placeholder is marked for handled risks only, and Goals, Success Criteria, Edge Cases and References are written only with content.
- **Criteria**: SPC-02, SPC-03, SPC-04, SPC-05, SPC-06, SPC-07, SPC-08, SPC-09.

### `skills/spec-driven/references/design.md`
- **Says**: Load Context reads `coding-principles.md` Simplicity; step 2 maps the spec's core to modules as one grill question; steps 4 and 5 become the three structures with Middle Out weighting, public side only, typed signatures; a coupling paragraph for the core's connectors, with abstractions only as small structural `Protocol`s toward outside systems or for dependencies a Scenario's test must fake; Postel's law at outside connectors; the template sections become Core, Modules, Components and Connectors, Allocation, Reuse Table, Risks (only when found), Tech Decisions; the Error Handling table, per-component Purpose/Location/Interfaces block and TypeScript data-model blocks go; Tips replace "Interfaces first" and the 3+ split with the reason-based split rule.
- **Criteria**: DES-01 to DES-07.

### `skills/spec-driven/references/standards.md`
- **Says**: Data Clumps and Primitive Obsession are judged only in the core named by the spec, and not at all when no spec names one; section 3 requires every test to prove the behaviour one Scenario names by running it for real, with the Scenario drawing the line and everything outside it faked, and forbids config-only tests, mock-only tests and assertions on what a fake received unless the behaviour is an outbound message; "Touch it, claim it or drop it" removes a broken test that breaks these rules, with the `Removed test:` Claim, and re-proves its Scenario with a real test; the Scenario-quality failure-mode rule (line 86) reads the Grilling Records first.
- **Criteria**: DES-08, TST-03, TST-04, REV-07.

### `skills/tdd/mocking.md`
- **Says**: a function receives each dependency it really uses as a typed parameter (a repository, a client, a gateway, other core functionality); no test-only parameters (`sleep=`, `clock=`, `transport=`, `now=`); the Scenario draws the line of what is under test: what its behaviour includes runs for real, and everything outside it, other core functionality included, is replaced by a simple fake typed by a small structural `Protocol`, with the `GenerateInvoices` example (fake `ContractRepository`, fake `MakePayment`, nobody paid) and its flow variant; tests assert what the functionality produces, never config-only or mock-only, and assert what a fake received only when the behaviour is an outbound message. "When to Mock" is rewritten to this rule, and the SDK-style section is removed.
- **Criteria**: TST-01, TST-02, TST-03.

### `skills/spec-driven/references/implement.md`
- **Says**: step 4 of the test rules points to `mocking.md`'s rule (the Scenario draws the line, everything outside it is faked); Check B's line 185 says to assert the resulting state and assert a call only when the outcome is a message sent outside the system; a broken test that breaks the behaviour rule is removed with a `Removed test:` Claim and its Scenario re-proven by a real test.
- **Criteria**: TST-03, TST-04.

### `skills/spec-driven/references/coding-principles.md`
- **Says**: the Test Integrity rule about touched tests (line 44) points to `standards.md` section 3, so a touched rule-breaking test is removed, never claimed.
- **Criteria**: TST-04.

### `skills/spec-driven/references/finding-format.md`
- **Says**: the dimension table template has nine rows with Simplicity; Rules add that an additive recommendation cites a need or a concrete failure case and that a Finding that can be resolved by removing offers the removal; the Major entry reads "a missing test for a failure mode the Spec handles"; eight-dimension reports stay valid.
- **Criteria**: REV-01, REV-03, REV-07.

### `agents/spec-reviewer.md`
- **Says**: "Assess the other eight dimensions"; a Simplicity block (unneeded types, parameters, modules, abstractions, guards, Scenarios, process steps; options chosen for rigor; periphery with core-level structure; incidental coupling and needless abstractions; type annotations never a Finding; recommendations remove, merge or simplify), with Speculative Generality moved into it; the Verification failure-mode check (line 46) reads the Grilling Records first; Production Risk drops the `N/A` re-check and requires a concrete case.
- **Criteria**: REV-01, REV-02, REV-05, REV-06, REV-07.

### `agents/change-reviewer.md`
- **Says**: a Simplicity block like the Spec Reviewer's, limited to code the Change adds or modifies, with larger refactorings of existing code reported as one deferred line; the failure-mode check (line 55) reads the Grilling Records first.
- **Criteria**: REV-01, REV-02, REV-04, REV-05, REV-07.

---

## Allocation

- Source of truth is this repository. The installed copies under `~/.claude/skills/`, `~/.claude/agents/` and the opencode config are produced by `./install.sh`, which also runs `render-adapters.js` for the agents (legacy ADR 0003).
- Execute edits the repository only and does not run `install.sh` or `render-adapters.js` (D-prevent-overengineering.31). Until the user runs the installer, sessions keep using the old installed skill.
- Tests: every Scenario but FIX-31.S1 is checked by the Verifier by inspection. FIX-31.S1, the `validate_tasks.py` warning, is proven by a Scenario test in `tests/test_validate_tasks.py`. The rest of the `unittest` suite runs as a regression gate.

---

## Risks & Concerns

| Concern | Location | Impact | Mitigation |
| --- | --- | --- | --- |
| The grilling change reaches every skill that loads `grilling` | `skills/grilling/SKILL.md` | `/grill-with-docs` and `improve-codebase-architecture` grills become domain-driven and ask fewer questions | intended by D-prevent-overengineering.7 and .32; `grill-with-docs` description updated in the same Ticket |
| This plan is executed by the old installed skill | `~/.claude/skills/spec-driven` | the Verifier and reviewers follow the eight-dimension rules during this feature | `tasks.md` notes that this plan wins where the old skill disagrees |
| Spec Reviews written before the change have eight dimensions | `.specs/features/*/spec-review-*.md` | a reader may think a row is missing | `finding-format.md` states old reports stay valid (D-prevent-overengineering.30) |

---

## Tech Decisions

| Decision | See |
| --- | --- |
| Rules live inline, plus one Critical Rule | [D-prevent-overengineering.29](../../decisions/prevent-overengineering.md#d-prevent-overengineering29--rules-live-inline-plus-one-critical-rule) |
| Nine review dimensions | [D-prevent-overengineering.30](../../decisions/prevent-overengineering.md#d-prevent-overengineering30--nine-review-dimensions) |
| Execute does not run the installer | [D-prevent-overengineering.31](../../decisions/prevent-overengineering.md#d-prevent-overengineering31--execute-does-not-run-the-installer) |
| Specify runs grilling as its core | [D-prevent-overengineering.32](../../decisions/prevent-overengineering.md#d-prevent-overengineering32--specify-runs-grilling-as-its-core) |
| Planning is domain-driven | [D-prevent-overengineering.33](../../decisions/prevent-overengineering.md#d-prevent-overengineering33--planning-is-domain-driven) |
| grilling decides what to ask, domain-modeling what is written | [D-prevent-overengineering.37](../../decisions/prevent-overengineering.md#d-prevent-overengineering37--grilling-decides-what-to-ask-domain-modeling-what-is-written) |

---

## Verifier round 1 fixes (Ticket K6)

The Verifier passed every Scenario but listed files the plan never named that still state the old rules. Each fix is one existing file; no component is new.

| File | Says when done | Criteria |
| --- | --- | --- |
| `skills/tdd/SKILL.md` | the Implementation-coupled anti-pattern no longer bans fakes on its own; a test fakes what lies outside the Scenario's behaviour, pointing to `mocking.md` | FIX-01 |
| `skills/tdd/tests.md` | good and bad examples and red flags follow the Scenario's line; a charge sent to a payment service may be asserted | FIX-02 |
| `agents/change-reviewer.md` | a deleted test may be unclaimed or rule-breaking, with a `Removed test:` Claim; the Decisions check sits under Practical Judgment | FIX-03 |
| `skills/tdd/mocking.md`, `standards.md`, `implement.md` | collaborators are passed in and faked through a `Protocol`; runtime facilities (clock, sleeping, randomness, environment variables) are read directly and mocked with the test framework (D-prevent-overengineering.38); the parameter ban stands | FIX-04 |
| `skills/spec-driven/references/specify.md` | "the scope" on its own means the size, the feature's boundary is its boundary (D-prevent-overengineering.39); record writing points to `domain-modeling`; no "[graceful handling]" | FIX-05 |
| `skills/spec-driven/SKILL.md` | the Auto-Sizing Design cells name the core and the three structures | FIX-06 |
| `skills/spec-driven/references/finding-format.md` | the example report cites real template sections and its counts agree | FIX-07 |
| `skills/spec-driven/references/implement.md` | the example `Removed test:` line labels a mock-call test as breaking the test rule | FIX-08 |
| `CONTEXT.md` | a touched Grandfathered Test that breaks the test rule is removed, not claimed | FIX-09 |
| `skills/spec-driven/references/implement.md` | "rewrite it" names a test the Task writes; a touched rule-breaking test still goes to removal (K7) | FIX-10 |
| `skills/spec-driven/references/specify.md` | step 2.5 and its Tip finish the record as `domain-modeling` says, without restating its steps (K7) | FIX-11 |
| `skills/tdd/SKILL.md` | `design.md` names the core and its public interfaces (K7) | FIX-12 |

---

## Full audit fixes (Tickets K8 to K11)

The audit of 2026-11-30 read every skill, agent and doc file against D-prevent-overengineering.1 to .39 and settled .40 to .48. Each fix is one existing file; no component is new. The spec's criteria AUD-01 to AUD-26 say what each file must say when done, and `tasks.md` T28 to T60 name the file and the lines.

| Ticket | Files | Criteria |
| --- | --- | --- |
| K8 Scope, grill and domain model agree | `diagnosing-bugs/SKILL.md`, `spec-driven/SKILL.md`, `specify.md`, `grilling/SKILL.md`, `grill-with-docs/SKILL.md`, `domain-modeling/SKILL.md`, `CONTEXT-FORMAT.md`, `GRILLING-RECORD-FORMAT.md`, `CONTEXT.md` | AUD-01, 02, 10, 11, 14, 18, 20, 22, 25 |
| K9 Tests follow the Scenarios everywhere | `tasks.md`, `implement.md`, `validate.md`, `tdd/mocking.md`, `standards.md`, `tdd/SKILL.md`, `coding-principles.md` | AUD-01, 03, 08, 09, 16, 17, 19, 25 |
| K10 Design and architecture skills speak one language | `design.md`, `codebase-design/SKILL.md`, `DEEPENING.md`, `DESIGN-IT-TWICE.md`, `improve-codebase-architecture/SKILL.md`, `HTML-REPORT.md` | AUD-04, 07, 08, 10, 12, 15, 21 |
| K11 Reviewers, older contradictions and the README | `agents/change-reviewer.md`, `agents/spec-reviewer.md`, `prototype/LOGIC.md`, `prototype/UI.md`, `prototype/SKILL.md`, `sub-agents.md`, `lessons.md`, `README.md`, `codebase-design/SKILL.md` (T58), `improve-codebase-architecture/HTML-REPORT.md` (T59) | AUD-01, 05, 06, 08, 13, 21, 23, 24, 25, 26 |

Ownership after the fixes, so no rule has two homes:

- `grilling` owns what is asked. `domain-modeling` owns what is written: the Grilling Record, and `CONTEXT.md` with its terms, Relationships and Rules.
- `tdd/mocking.md` owns what a test fakes and how. `standards.md` section 3 owns what a test may assert and when a test is removed. `implement.md` and `coding-principles.md` point to them.
- `design.md` owns the design vocabulary. `codebase-design` adds depth, leverage, locality, seam and adapter on top of it.
- `tasks.md` owns the Test Coverage Matrix, which lists mechanics only; the Scenarios set the tests.

## Verifier round 3 to 7 fixes (Tickets K12 to K16)

The round 3 to 7 Verifiers passed every Scenario and listed consistency gaps. Each fix is one existing file; no component is new. K15 is the first fix in this feature to change a script: the `validate_tasks.py` warning for `Tests: none` now points to the Task's Scenarios, proven by a Scenario test in `tests/test_validate_tasks.py`. K13 follows the answer recorded in D-prevent-overengineering.38: a core module reaches an outside system through a `Protocol` its tests fake, and the library's test double applies to the periphery code that holds the client. K14 follows the answer recorded in D-prevent-overengineering.18: a test proves the behaviour one Scenario names, which may be periphery code when a Scenario names it.

| Ticket | Files | Criteria |
| --- | --- | --- |
| K12 Fix Verifier round 3 | `DEEPENING.md`, `codebase-design/SKILL.md`, `improve-codebase-architecture/SKILL.md`, `agents/spec-reviewer.md`, `agents/change-reviewer.md`, `finding-format.md`, `sub-agents.md`, `spec-driven/SKILL.md`, `tdd/mocking.md`, `grilling/SKILL.md`, `tdd/SKILL.md`, `CONTEXT.md`, `README.md`, `implement.md` | FIX-13 to FIX-24 |
| K13 Fix Verifier round 4 | `tdd/mocking.md`, `standards.md`, `implement.md`, `DEEPENING.md`, `spec-driven/references/tasks.md`, `CONTEXT.md` | FIX-25 to FIX-27 |
| K14 Fix Verifier round 5 | `tdd/mocking.md`, `standards.md`, `implement.md`, `memory.md` | TST-03 (rewritten), FIX-28, FIX-29 |
| K15 Fix Verifier round 6 | `spec-driven/references/tasks.md`, `scripts/validate_tasks.py` with `tests/test_validate_tasks.py`, `sub-agents.md`, `spec-driven/SKILL.md` | FIX-30, FIX-31, FIX-32 |
| K16 Fix Verifier round 7 | `spec-driven/references/tasks.md`, `scripts/validate_tasks.py` (docstring) | FIX-33, FIX-34 |
