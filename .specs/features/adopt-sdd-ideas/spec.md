# Adopt SDD Ideas Specification

**Scope**: Large

**Grilling Record**: [`.specs/decisions/adopt-sdd-ideas.md`](../../decisions/adopt-sdd-ideas.md)

**Spec Reviews**: [`spec-review-1.md`](spec-review-1.md) (Dispositions recorded; changes applied in place)

**Change Reviews**: [`change-review-1.md`](change-review-1.md) (Dispositions recorded; fix Ticket K8)

## Problem Statement

**Purpose**: Changes built through spec-driven honor their Specs more reliably, and the Specs say what the user actually wants, by adopting the best ideas of similar tools (EGM, Kiro specs, OpenSpec; `docs/research/sdd-comparison.md` section 7).

**Core**: keeping Scenarios true and proven. A later feature can change or retire an earlier Scenario, every feature's `test` Scenarios are checked on every Change, and only an independent Verifier passes a Change. Today no step lets a later feature change an earlier Scenario (`prevent-overengineering` left `integrate-skills` Scenario GRILL-10.S1 untrue), nothing checks older features' tests, two features can use one Scenario ID, and the Verifier can fall back to the agent that wrote the code.

**Periphery**: reviewers that cannot edit files and that open with their reading, an optional place for behavior a bug fix must not change, property-based tests as proofs, Kiro and OpenSpec material read as standards and review context, two checks on the criteria as a set, and review grills argued only from evidence.

## Existing Capabilities

Repo discovery ran first (the two `fd` listings of `references/decisions.md` section 0). It found no planning material from other flows; the only outside source is `docs/research/sdd-comparison.md`, written in this session.

`graphify update .`, then `graph_queries.py symbols --match drift,verifier,independent,tools,allowlist,permission,steering,property,hypothesis,escalate,paraphrase` found no symbol. What exists today and is reused:

| Capability | Where it exists today | Reuse |
| --- | --- | --- |
| Proof line parsing | `skills/spec-driven/scripts/scenarios_lib.py:35` (`test`, `inspect`) | extended with `retired` |
| Index of every feature's Scenarios | `scenarios_lib.py:189-202` (`load_all_specs`) | drives `--all` |
| Changed-line rule for Decisions | D-grill-in-spec-driven.15, `references/review.md:52-86` | mirrored for Scenarios |
| Completion gate | `skills/spec-driven/scripts/validate_state.py:95-115` | gains the Verifier line check |
| Verifier report template line | `references/validate.md:242` | becomes required |
| Agent rendering | `render-adapters.js:62-75` | gains tool limits |
| Repo Standard source list | `skills/spec-driven/scripts/prep_review.py:48-53` | gains Kiro and OpenSpec sources |
| Folder target as one plan | `prep_review.py:333-353` | gains OpenSpec baselines |
| Grill of a Finding | `references/review.md:29-32` | gains contests and ESCALATE |

This is not a Redundant Feature: each item extends one of these.

## Standards

Sources: `.specs/decisions/grill-in-spec-driven.md` and `.specs/decisions/prevent-overengineering.md` (both active, binding the project over the touched areas), `docs/adr/0001` to `0003`. No `AGENTS.md`, `CLAUDE.md`, contributor docs or linter config exist.

- D-grill-in-spec-driven.15: a changed Decision is rewritten in place with a `Changed` line; this feature applies the same rule to Scenarios.
- D-grill-in-spec-driven.38: deterministic behavior is proven by stdlib `unittest` tests under `tests/` with fixtures under `tests/fixtures/` and the real graphify; prose is `inspect`.
- D-grill-in-spec-driven.42: proof types and the one Scenario-Anchored table in `validation.md`.
- D-prevent-overengineering.1, .2: every addition names a Need. .25: optional spec sections appear only with content. .34: failure-mode Findings follow the Grilling Records. .40: one test per `test` Scenario and none without one.
- D-grill-in-spec-driven.43: foreign plans are never edited or validated.
- ADR 0001: only Execution Approval authorizes building. ADR 0002: Scenarios, not tests, are the contract. ADR 0003: one harness-neutral source per agent, rendered per harness; generated files are never edited by hand.

## Goals

- [ ] A later feature can change or retire an earlier Scenario through its own reviewed plan, and the validators follow.
- [ ] No Change passes verification while it breaks another feature's `test` Scenario.
- [ ] Verification is always done by a separate sub-agent.
- [ ] Reviewers cannot edit files with the edit tools or start sub-agents, and every review opens with the reviewer's reading of what it reviews.
- [ ] Specs can state unchanged behavior, use property-based tests, and are checked as a requirement set.

## Out of Scope

| Feature | Reason |
| --- | --- |
| A light path for trivial changes (research item 11) | excluded by the user: it cuts against their plans for the skill |
| OpenSpec-style living capability specs merged from deltas | deferred: a later feature on this branch if wanted (D-adopt-sdd-ideas.2) |
| A human-run `/drift-report` that re-reads `inspect` Scenarios | rejected (D-adopt-sdd-ideas.5) |
| Search-and-read-only reviewers with the trigger skill running every query | rejected (D-adopt-sdd-ideas.7) |
| A `property` proof type or mandatory property tests | rejected (D-adopt-sdd-ideas.10) |
| Retiring `integrate-skills` Scenario GRILL-10.S1, which no longer holds | deferred: a later feature retires it with the mechanism built here (D-adopt-sdd-ideas.27) |
| A path-scoped opencode rule that denies `edit` except for the report | deferred: the opencode docs show no such rule, and it could not be tried here (spec-review-1 SR1-F5) |
| An SMT solver for requirement analysis | the checks are model judgment (D-adopt-sdd-ideas.12) |

---

## Decisions & Assumptions

Full text, reasons and trade-offs live in the Grilling Record.

| ID | Decision | Choice | Rationale | Decided by | Binds |
| --- | --- | --- | --- | --- | --- |
| [D-adopt-sdd-ideas.1](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas1--one-feature-for-the-ten-items) | Packaging | one Large feature, Tickets per item | shared files, one review | user | feature |
| [D-adopt-sdd-ideas.2](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas2--earlier-scenarios-are-rewritten-in-place) | Changing an earlier Scenario | rewrite a `test` Scenario in place with a `Changed` line; retire and restate an `inspect` one | mirrors the Decision rule | user | project |
| [D-adopt-sdd-ideas.3](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas3--proof-retired-marks-a-retired-scenario) | Retired marker | `**Proof**: retired`, text kept | parser already reads the line | user | project |
| [D-adopt-sdd-ideas.4](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas4--cross-spec-changes-are-declared-in-the-plan-and-applied-by-a-task) | When the change happens | declared in `## Changes to Earlier Specs`, applied by one Task | reviewed, atomic | user | project |
| [D-adopt-sdd-ideas.5](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas5--the-verifier-checks-every-features-test-scenarios) | Drift check | `validate_scenarios.py --all` in the Verifier, no `/drift-report` | cheap, deterministic | user | project |
| [D-adopt-sdd-ideas.6](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas6--no-same-agent-verifier) | No sub-agent available | stop; `validate_state.py` requires the independence line | author ≠ verifier | user | project |
| [D-adopt-sdd-ideas.7](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas7--reviewers-lose-the-tools-they-never-need) | Reviewer tools | no sub-agent tool; no edit tools on Claude Code | closes real accidents | user | project |
| [D-adopt-sdd-ideas.8](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas8--both-reviews-open-with-the-reviewers-own-summary) | Reviewer summary | both reports open with it; a wrong one is a Finding | misreading shows first | user | project |
| [D-adopt-sdd-ideas.9](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas9--optional--unchanged-behavior-section) | Unchanged behavior | optional `## Unchanged Behavior` section, only with content; diagnosis hands over behaviors with a concrete case | named home, no automatic criteria | user | project |
| [D-adopt-sdd-ideas.10](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas10--property-based-tests-are-an-allowed-test-proof) | Property-based tests | allowed `test` proof | no new syntax or dependency | user | project |
| [D-adopt-sdd-ideas.11](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas11--kiro-and-openspec-interop) | Interop | steering and config as standards, OpenSpec baselines, glossary note | teammates' rules bind | user | project |
| [D-adopt-sdd-ideas.12](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas12--requirement-set-checks-in-specify-and-the-spec-reviewer) | Requirement-set checks | two checks (conflict, surprising behavior as a question), run by Specify and the Spec Reviewer | the two gaps the revamp left | user | project |
| [D-adopt-sdd-ideas.13](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas13--checkable-contests-and-escalate-in-review-grills) | Arguing a Finding | checkable contests and `ESCALATE` | limits author bias | user | project |
| [D-adopt-sdd-ideas.14](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas14----all-fails-on-any-break) | `--all` failures | fails on any missing or drifted test, no base comparison | predictable, less code | user | project |
| [D-adopt-sdd-ideas.15](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas15--a-mistyped-proof-type-fails-the-spec-gate-no-longer-applies) | Unknown proof value | no longer applies: no guard | names no Need | agent | project |
| [D-adopt-sdd-ideas.16](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas16--a-retired-scenario-returns-only-through-a-later-plan) | Reviving a retired Scenario | only through a later `## Changes to Earlier Specs` row | one route | agent | project |
| [D-adopt-sdd-ideas.17](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas17--cross-spec-changes-cover-criteria-too) | Criteria in cross-spec changes | covered; a fully retired criterion keeps its text | no contradiction with the spec gate | agent | project |
| [D-adopt-sdd-ideas.18](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas18--legacy-specs-can-be-changed-foreign-plans-cannot) | Plan kinds | legacy changeable, foreign never | existing plan rules | agent | project |
| [D-adopt-sdd-ideas.19](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas19--concurrent-changes-collide-in-git) | Concurrent changes | git conflict, no lock | visible is enough | agent | project |
| [D-adopt-sdd-ideas.20](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas20--a-harness-that-cannot-limit-tools-keeps-the-prompt-rule) | Harness without tool limits | render what it can, keep prompt rule | opencode unverified | agent | project |
| [D-adopt-sdd-ideas.21](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas21--implicit-requirement-sweep-for-this-feature-no-longer-applies) | Implicit-requirement sweep | no longer applies: private risk check | the form was removed | agent | feature |
| [D-adopt-sdd-ideas.22](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas22--the-core-is-keeping-scenarios-true-and-proven) | The Core | keeping Scenarios true and proven (items 4, 5, 2) | code interfaces and costly choices | user | feature |
| [D-adopt-sdd-ideas.23](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas23--a-test-proves-the-scenario-whose-id-and-text-it-carries) | A Scenario ID two features use | a test proves the Scenario whose ID and text it carries | no renames, no new rule | user | project |
| [D-adopt-sdd-ideas.24](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas24--this-feature-is-large-scope) | Scope | Large | five scripts, renderer, agents, ten prompt files | user | feature |
| [D-adopt-sdd-ideas.25](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas25--a-retired-claim-is-matched-by-text) | Retired claims | a test fails for a retired Scenario only on matching text | follows from .23 | agent | project |
| [D-adopt-sdd-ideas.26](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas26--reviewer-summaries-come-before-the-dimension-table) | Summary position | before the dimension table | reading first | agent | project |
| [D-adopt-sdd-ideas.27](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas27--the-stale-grill-10s1-is-left-for-a-later-feature) | Stale GRILL-10.S1 | left for a later feature | nobody asked for it here | agent | feature |
| [D-adopt-sdd-ideas.28](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas28--the-core-lives-in-the-three-existing-scripts) | Core modules | the three existing scripts, no new module | changes extend existing functions | user | feature |
| [D-adopt-sdd-ideas.29](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas29--claude-code-reviewers-get-a-disallowedtools-line) | Claude Code tool limit | `disallowedTools: Edit, NotebookEdit, Agent` | denylist keeps the rest | agent | feature |
| [D-adopt-sdd-ideas.30](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas30--opencode-reviewers-are-denied-sub-agents-only) | opencode tool limit | deny `subagent` only | `edit` there covers write | agent | feature |
| [D-adopt-sdd-ideas.31](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas31----since-decides-by-what-the-base-commit-held-no-longer-applies) | `--since` rule | no longer applies: `--all` makes no base comparison | the rule was removed | agent | feature |
| [D-adopt-sdd-ideas.32](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas32--openspec-baselines-come-from-the-changes-specs-folders) | OpenSpec baselines | from the change's `specs/<capability>/` folders | OpenSpec layout | agent | feature |
| [D-adopt-sdd-ideas.33](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas33---unchanged-behavior-is-parsed-like--edge-cases) | `## Unchanged Behavior` parsing | like `## Edge Cases` | unknown headings are not parsed | agent | feature |
| [D-adopt-sdd-ideas.34](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas34--a-surviving-mutant-is-a-gap-only-for-behavior-a-criterion-states) | Surviving mutants | a gap only when a criterion states the behavior | tests need a Scenario | user | project |

| Assumption | Chosen default | Rationale | Confirmed? |
| --- | --- | --- | --- |
| opencode at work accepts the `permissions` list that v2.4.6 documents | the renderer writes that form | only the local install was checked | n |
| omp, which reads the Claude Code agent files, accepts or ignores `disallowedTools` | the renderer writes it for both | not checked | n |
| An OpenSpec change folder keeps its deltas under `specs/<capability>/spec.md` | baselines are looked up as `openspec/specs/<capability>/spec.md` | OpenSpec `schemas/spec-driven/schema.yaml:127-134` per the research note | n |
| A delta for a capability with no current spec is a new capability | the Review context names it as having no current spec | an ADDED-only capability has no baseline | n |

**Open questions:** none - all resolved or logged above.

---

## User Stories

### P1: Change an earlier feature's Scenario ⭐ MVP

**User Story**: As the developer planning a later feature, I want to change or retire a Scenario another feature owns through my own plan, so that specs keep stating current behavior and the validators stay green.

**Why P1**: without it a behavior change either breaks the old feature's gates or leaves its spec lying.

**Acceptance Criteria**:

1. **XSPEC-01**: WHERE a Scenario's proof line reads `**Proof**: retired`, `validate_scenarios.py` SHALL require neither a test nor a `validation.md` row for it.

   ```gherkin
   Scenario: XSPEC-01.S1 retired Scenario needs no proof
     Given a feature whose spec has one test Scenario with its test and one Scenario marked retired with no test
     When validate_scenarios.py runs on that feature
     Then it exits 0
   ```

   **Proof**: test

   ```gherkin
   Scenario: XSPEC-01.S2 retired Scenario needs no proof under --all
     Given a feature whose spec has one test Scenario with its test and one Scenario marked retired with no test
     When validate_scenarios.py --all runs
     Then it exits 0
   ```

   **Proof**: test

2. **XSPEC-02**: IF a test claims a Scenario marked `**Proof**: retired` THEN `validate_scenarios.py` SHALL fail with a message naming the test and the retired Scenario ID.

   ```gherkin
   Scenario: XSPEC-02.S1 test still claims a retired Scenario
     Given a feature whose retired Scenario is still claimed by a test carrying its text
     When validate_scenarios.py runs on that feature
     Then it exits non-zero
     And the output names that test and that Scenario ID as retired
   ```

   **Proof**: test

   ```gherkin
   Scenario: XSPEC-02.S2 test still claims a retired Scenario under --all
     Given a feature whose retired Scenario is still claimed by a test carrying its text
     When validate_scenarios.py --all runs
     Then it exits non-zero
     And the output names that test and that Scenario ID as retired
   ```

   **Proof**: test

3. **XSPEC-04**: The `specify.md` spec templates SHALL define an optional `## Changes to Earlier Specs` section with one row per changed or retired criterion or Scenario of another feature, giving its ID, the new text or `retired`, and the reason.

   ```gherkin
   Scenario: XSPEC-04.S1 templates carry the section
     Given the final skills/spec-driven/references/specify.md
     When the Verifier reads both spec templates
     Then each offers a "## Changes to Earlier Specs" section with ID, new text or retired, and reason columns
     And the text says a criterion whose Scenarios are all retired keeps its text
   ```

   **Proof**: retired

   **Changed**: 2026-12-16 by fit-smaller-models: the skill files this Scenario was proven on are rewritten into Pieces and Trigger files, so its PASS row cites text that no longer exists (D-fit-smaller-models.11).

   **Changed**: 2026-12-10 by adopt-sdd-ideas: a fully retired criterion keeps its text, because the rewrite to "no longer applies" failed `validate_spec.py` (change-review-1 CR1-F4).

4. **XSPEC-05**: WHEN a spec has a `## Changes to Earlier Specs` section THEN `references/tasks.md` and `references/implement.md` SHALL require one Task per changed earlier spec that rewrites it with a `Changed` line and updates or removes the affected tests in the same commit.

   ```gherkin
   Scenario: XSPEC-05.S1 one atomic Task per earlier spec
     Given the final references/tasks.md and references/implement.md
     When the Verifier reads the cross-spec rules
     Then they require one Task per changed earlier spec
     And that Task's single commit holds the spec rewrite, its Changed line and the test updates or removals
   ```

   **Proof**: retired

   **Changed**: 2026-12-16 by fit-smaller-models: the skill files this Scenario was proven on are rewritten into Pieces and Trigger files, so its PASS row cites text that no longer exists (D-fit-smaller-models.11).

5. **XSPEC-06**: The spec-driven references SHALL state that an earlier `inspect` Scenario is retired and restated in the later feature instead of rewritten, that a retired Scenario returns only through a later feature's `## Changes to Earlier Specs` row, that the rules apply to legacy specs, and that foreign plans are never changed this way.

   ```gherkin
   Scenario: XSPEC-06.S1 revival, legacy and foreign rules
     Given the final skills/spec-driven/references/specify.md
     When the Verifier reads the Changes to Earlier Specs rules
     Then they say an earlier inspect Scenario is retired and restated as a Scenario of the later feature, never rewritten in place
     And they say a retired Scenario returns only through a later feature's row
     And they say the rules apply when the earlier spec is a legacy plan
     And they say foreign plans are never changed this way
   ```

   **Proof**: retired

   **Changed**: 2026-12-16 by fit-smaller-models: the skill files this Scenario was proven on are rewritten into Pieces and Trigger files, so its PASS row cites text that no longer exists (D-fit-smaller-models.11).

6. **XSPEC-07**: WHEN a spec has a `## Changes to Earlier Specs` section THEN the Spec Reviewer SHALL judge each row against the earlier spec and its tests.

   ```gherkin
   Scenario: XSPEC-07.S1 reviewer judges cross-spec rows
     Given the final agents/spec-reviewer.md
     When the Verifier reads its Verification dimension
     Then it tells the reviewer to check each Changes to Earlier Specs row against the earlier spec and the tests that claim the ID
   ```

   **Proof**: retired

   **Changed**: 2026-12-16 by fit-smaller-models: the skill files this Scenario was proven on are rewritten into Pieces and Trigger files, so its PASS row cites text that no longer exists (D-fit-smaller-models.11).

**Independent Test**: retire a Scenario in a fixture spec, run both validators, and see a stale test reported by name.

---

### P1: Catch cross-feature regressions ⭐ MVP

**User Story**: As the developer, I want every Change checked against every feature's `test` Scenarios, so that a new feature cannot silently break an old one.

**Why P1**: per-feature checks miss a deleted or drifted test of another feature.

**Acceptance Criteria**:

1. **DRIFT-01**: WHEN `validate_scenarios.py --all` runs THEN it SHALL check the `test` Scenarios of every feature under `.specs/features/` and report each one whose test is missing or whose text drifted, with its feature name.

   ```gherkin
   Scenario: DRIFT-01.S1 another feature's test is gone
     Given two features, alpha and beta, each with one test Scenario and its test
     And beta's test file has been deleted
     When validate_scenarios.py --all runs
     Then it exits non-zero
     And the output names feature beta and its Scenario ID as missing a test
   ```

   **Proof**: test

   ```gherkin
   Scenario: DRIFT-01.S2 inspect Scenarios are not re-checked
     Given a feature whose only Scenario is inspect and whose validation.md has no row for it
     When validate_scenarios.py --all runs
     Then it exits 0
   ```

   **Proof**: test

   ```gherkin
   Scenario: DRIFT-01.S3 another feature's test drifted
     Given two features, alpha and beta, each with one test Scenario and its test
     And beta's test carries text that differs from beta's Scenario
     When validate_scenarios.py --all runs
     Then it exits non-zero
     And the output names beta's Scenario ID as drifted
   ```

   **Proof**: test

   ```gherkin
   Scenario: DRIFT-01.S4 one of a feature's two test Scenarios has no test
     Given one feature with two test Scenarios, where only the second has a test
     When validate_scenarios.py --all runs
     Then it exits non-zero
     And the output names the first Scenario of that feature as having no test proving it
   ```

   **Proof**: test

2. **DRIFT-02**: WHEN `validate_scenarios.py --all --since <base>` runs THEN it SHALL fail only on a missing or drifted test for which a test at `<base>` carried the Scenario's ID and text, and SHALL report the others as warnings.

   ```gherkin
   Scenario: DRIFT-02.S1 pre-existing break is a warning
     Given a repository where beta's test was already missing at the base commit
     When validate_scenarios.py --all --since <base> runs
     Then it exits 0
     And the output lists beta's Scenario as a pre-existing warning
   ```

   **Proof**: retired

   **Changed**: 2026-12-10 by adopt-sdd-ideas: `--all` makes no comparison with the base commit and fails on any break (change-review-1 CR1-F1, CR1-F2, CR1-F3).

   ```gherkin
   Scenario: DRIFT-02.S2 break made after the base fails
     Given a repository where beta's test existed at the base commit and was deleted after it
     When validate_scenarios.py --all --since <base> runs
     Then it exits non-zero
     And the output names beta's Scenario as missing a test
   ```

   **Proof**: retired

   **Changed**: 2026-12-10 by adopt-sdd-ideas: `--all` makes no comparison with the base commit and fails on any break (change-review-1 CR1-F1, CR1-F2, CR1-F3).

   ```gherkin
   Scenario: DRIFT-02.S3 a test already drifted at the base is a warning
     Given a repository where beta's test already carried drifted text at the base commit
     When validate_scenarios.py --all --since <base> runs
     Then it exits 0
     And the output lists beta's Scenario as a pre-existing warning
   ```

   **Proof**: retired

   **Changed**: 2026-12-10 by adopt-sdd-ideas: `--all` makes no comparison with the base commit and fails on any break (change-review-1 CR1-F1, CR1-F2, CR1-F3).

3. **DRIFT-03**: The Verifier procedure SHALL run `validate_scenarios.py --all` on every Change and turn each failure into a fix Task in the feature's fix Ticket.

   ```gherkin
   Scenario: DRIFT-03.S1 Verifier runs the cross-feature check
     Given the final references/validate.md and references/sub-agents.md
     When the Verifier reads its own procedure
     Then it runs validate_scenarios.py --all
     And each failure becomes a fix Task in the feature's fix Ticket
   ```

   **Proof**: retired

   **Changed**: 2026-12-16 by fit-smaller-models: the skill files this Scenario was proven on are rewritten into Pieces and Trigger files, so its PASS row cites text that no longer exists (D-fit-smaller-models.11).

   **Changed**: 2026-12-10 by adopt-sdd-ideas: the Verifier runs `--all` without a base comparison, and no warning class is left (change-review-1 CR1-F1, CR1-F2, CR1-F3).

4. **DRIFT-04**: WHERE two features define a Scenario with the same ID, the validators SHALL treat a test as proving the Scenario whose ID and Given/When/Then text it carries.

   ```gherkin
   Scenario: DRIFT-04.S1 the second feature's own test is not reported as drifted
     Given features alpha and beta that each define test Scenario REV-01.S1 with different text
     And each feature has a test carrying its own Scenario's text
     When validate_scenarios.py runs on beta
     Then it exits 0
   ```

   **Proof**: test

   ```gherkin
   Scenario: DRIFT-04.S2 another feature's test does not prove a Scenario with other text
     Given features alpha and beta that each define test Scenario REV-01.S1 with different text
     And only alpha has a test, carrying alpha's text
     When validate_scenarios.py runs on beta
     Then it exits non-zero
     And the output names REV-01.S1 as having no test proving it
   ```

   **Proof**: test

   ```gherkin
   Scenario: DRIFT-04.S3 another feature's test does not prove a Scenario with other text under --all
     Given features alpha and beta that each define test Scenario REV-01.S1 with different text
     And only alpha has a test, carrying alpha's text
     When validate_scenarios.py --all runs
     Then it exits non-zero
     And the output names REV-01.S1 of feature beta as having no test proving it
   ```

   **Proof**: test

**Independent Test**: delete another feature's test in a fixture and run `--all`.

---

### P1: Independent verification only ⭐ MVP

**User Story**: As the developer, I want verification done only by a separate sub-agent, so that author ≠ verifier holds without exception.

**Why P1**: the fallback lets the author grade its own work.

**Acceptance Criteria**:

1. **VERI-01**: IF `validation.md` lacks the line `**Verifier**: independent sub-agent` THEN `validate_state.py` SHALL fail with a message naming the missing line.

   ```gherkin
   Scenario: VERI-01.S1 report without the independence line
     Given a feature whose validation.md has a PASS verdict and file:line evidence but no Verifier line
     When validate_state.py runs on that feature
     Then it exits non-zero
     And the output names the missing "**Verifier**: independent sub-agent" line
   ```

   **Proof**: test

   ```gherkin
   Scenario: VERI-01.S2 report with the independence line
     Given a feature whose validation.md has a PASS verdict, file:line evidence and the Verifier line
     When validate_state.py runs on that feature
     Then it exits 0
   ```

   **Proof**: test

   ```gherkin
   Scenario: VERI-01.S3 report with a different Verifier line
     Given a feature whose validation.md has a PASS verdict, file:line evidence and the line "**Verifier**: the agent that wrote the code"
     When validate_state.py runs on that feature
     Then it exits non-zero
     And the output names the missing "**Verifier**: independent sub-agent" line
   ```

   **Proof**: test

2. **VERI-02**: IF no sub-agent can be started for the Verifier THEN Execute SHALL stop, say that independent verification cannot run, and leave the feature not done.

   ```gherkin
   Scenario: VERI-02.S1 no same-agent fallback
     Given the final skills/spec-driven/SKILL.md, references/sub-agents.md and references/validate.md
     When the Verifier reads the Verifier dispatch rules
     Then none of them offers a same-agent or fresh-eyes fallback
     And they say Execute stops and the feature stays not done when no sub-agent can be started
   ```

   **Proof**: retired

   **Changed**: 2026-12-16 by fit-smaller-models: the skill files this Scenario was proven on are rewritten into Pieces and Trigger files, so its PASS row cites text that no longer exists (D-fit-smaller-models.11).

3. **SENSOR-01**: The Verifier procedure SHALL treat a surviving mutant as a gap only when it breaks behavior an Acceptance Criterion states, and SHALL list any other survivor in `validation.md` as unproven behavior without failing verification.

   ```gherkin
   Scenario: SENSOR-01.S1 survivors outside every criterion do not fail verification
     Given the final references/validate.md
     When the Verifier reads the discrimination sensor
     Then a surviving mutant that breaks behavior an Acceptance Criterion states is a gap and becomes a fix Task
     And a surviving mutant on behavior no criterion states is listed in validation.md as unproven behavior and does not fail verification
   ```

   **Proof**: retired

   **Changed**: 2026-12-16 by fit-smaller-models: the skill files this Scenario was proven on are rewritten into Pieces and Trigger files, so its PASS row cites text that no longer exists (D-fit-smaller-models.11).

**Independent Test**: run `validate_state.py` on a fixture report without the line.

---

### P1: Reviewers that are limited and show their reading ⭐ MVP

**User Story**: As the human running reviews, I want reviewers that cannot edit files or start sub-agents and that open with their reading of what they reviewed, so that I can trust what they judged.

**Why P1**: the user asked for every item of this feature; the grill settled no lower priority.

**Acceptance Criteria**:

1. **TOOLS-01**: WHEN `install.sh` renders the reviewer agents for Claude Code THEN each rendered agent SHALL exclude the file-editing tools and the sub-agent tool, and SHALL keep Read, Grep, Glob, Bash and Write, plus the SonarQube tools for the change-reviewer.

   ```gherkin
   Scenario: TOOLS-01.S1 rendered Claude Code reviewers are tool-limited
     Given a fresh CLAUDE_CONFIG_DIR
     When install.sh runs
     Then the frontmatter of agents/spec-reviewer.md and agents/change-reviewer.md under that directory excludes Edit, NotebookEdit and the sub-agent tool
     And it names none of Read, Grep, Glob, Bash or Write as disallowed
   ```

   **Proof**: test

2. **TOOLS-02**: WHERE opencode is installed, the rendered opencode reviewer agents SHALL deny the `subagent` action and SHALL leave file edits to the prompt rule.

   ```gherkin
   Scenario: TOOLS-02.S1 opencode reviewers cannot start sub-agents
     Given an existing OPENCODE_CONFIG_DIR
     When install.sh runs
     Then the rendered opencode spec-reviewer and change-reviewer agent files each hold a permissions rule that denies the subagent action
     And neither holds a rule that denies the edit action
   ```

   **Proof**: test

3. **SUMM-01**: The Spec Reviewer SHALL open each report with "What this plan proposes" and "How the existing system works, according to this plan", two to five sentences each, at the top of the report before the dimension table.

   ```gherkin
   Scenario: SUMM-01.S1 Spec Review opens with the reading
     Given the final agents/spec-reviewer.md and references/finding-format.md
     When the Verifier reads the report layout
     Then a Spec Review report opens with both summary sections of two to five sentences, before the dimension table
   ```

   **Proof**: retired

   **Changed**: 2026-12-16 by fit-smaller-models: the skill files this Scenario was proven on are rewritten into Pieces and Trigger files, so its PASS row cites text that no longer exists (D-fit-smaller-models.11).

4. **SUMM-02**: The Change Reviewer SHALL open each report with "What this Change does", at the top of the report before the dimension table.

   ```gherkin
   Scenario: SUMM-02.S1 Change Review opens with the reading
     Given the final agents/change-reviewer.md and references/finding-format.md
     When the Verifier reads the report layout
     Then a Change Review report opens with "What this Change does" before the dimension table
   ```

   **Proof**: retired

   **Changed**: 2026-12-16 by fit-smaller-models: the skill files this Scenario was proven on are rewritten into Pieces and Trigger files, so its PASS row cites text that no longer exists (D-fit-smaller-models.11).

5. **SUMM-03**: WHEN the human says a reviewer's summary is wrong THEN `references/review.md` SHALL record it as a Finding against the plan with a Disposition like any other.

   ```gherkin
   Scenario: SUMM-03.S1 a wrong summary becomes a Finding
     Given the final references/review.md
     When the Verifier reads the steps after a reviewer returns
     Then a summary the human calls wrong is recorded as a Finding that the plan can be misread, and it gets a Disposition
   ```

   **Proof**: retired

   **Changed**: 2026-12-16 by fit-smaller-models: the skill files this Scenario was proven on are rewritten into Pieces and Trigger files, so its PASS row cites text that no longer exists (D-fit-smaller-models.11).

**Independent Test**: run `install.sh` into a temp directory and read the rendered agent frontmatter.

---

### P1: Better specs and review grills ⭐ MVP

**User Story**: As the developer planning a change, I want specs that state unchanged behavior, allow property-based proofs and are checked as a whole, and review grills that stay honest, so that plans miss less.

**Why P1**: the user asked for every item of this feature; the grill settled no lower priority.

**Acceptance Criteria**:

1. **UNCH-01**: The `specify.md` spec templates SHALL offer an optional `## Unchanged Behavior` section, written only when the grill settled such a behavior, of criteria in the form "WHEN [condition] THE system SHALL CONTINUE TO [existing behavior]", each with an ID, Scenarios and proof types.

   ```gherkin
   Scenario: UNCH-01.S1 templates carry the section
     Given the final skills/spec-driven/references/specify.md
     When the Verifier reads the Small and the Medium-and-above templates
     Then both offer an optional "## Unchanged Behavior" section with SHALL CONTINUE TO criteria that carry IDs, Scenarios and proof types
     And they say the section is written only when the grill settled such a behavior
   ```

   **Proof**: retired

   **Changed**: 2026-12-16 by fit-smaller-models: the skill files this Scenario was proven on are rewritten into Pieces and Trigger files, so its PASS row cites text that no longer exists (D-fit-smaller-models.11).

2. **UNCH-02**: IF an `## Unchanged Behavior` criterion has no Scenario THEN `validate_spec.py` SHALL fail with a message naming that criterion's ID.

   ```gherkin
   Scenario: UNCH-02.S1 unchanged-behavior criterion without a Scenario
     Given a native Small spec whose Unchanged Behavior section holds one SHALL CONTINUE TO criterion with no Scenario
     When validate_spec.py runs on that spec
     Then it exits non-zero
     And the output names that criterion's ID
   ```

   **Proof**: test

3. **UNCH-03**: WHEN `diagnosing-bugs` hands a confirmed root cause to Specify THEN it SHALL include the behaviors its diagnosis showed the fix could break, each with a concrete case, as questions for the grill.

   ```gherkin
   Scenario: UNCH-03.S1 diagnosis hands over unchanged behaviors
     Given the final skills/diagnosing-bugs/SKILL.md
     When the Verifier reads its hand-off to Specify
     Then the hand-off lists the repro, the root cause, the seam and the behaviors the diagnosis showed the fix could break, each with a concrete case
     And it says each one becomes a grill question, never a criterion by default
   ```

   **Proof**: retired

   **Changed**: 2026-12-16 by fit-smaller-models: the skill files this Scenario was proven on are rewritten into Pieces and Trigger files, so its PASS row cites text that no longer exists (D-fit-smaller-models.11).

4. **PBT-01**: The `references/standards.md` section 3 and the `tdd` skill SHALL allow a property-based test to prove a Scenario whose Given ranges over many inputs, with one Scenario per test, a fixed seed, the Scenario text in its docstring and the project's own property-testing library.

   ```gherkin
   Scenario: PBT-01.S1 property-based proofs are allowed
     Given the final references/standards.md and skills/tdd/SKILL.md
     When the Verifier reads their test rules
     Then both allow a property-based test as a test proof under those four conditions
   ```

   **Proof**: retired

   **Changed**: 2026-12-16 by fit-smaller-models: the skill files this Scenario was proven on are rewritten into Pieces and Trigger files, so its PASS row cites text that no longer exists (D-fit-smaller-models.11).

5. **INTEROP-01**: WHEN `prep_review.py` gathers Repo Standard sources THEN it SHALL list every `.kiro/steering/*.md` file and `openspec/config.yaml` that exist.

   ```gherkin
   Scenario: INTEROP-01.S1 Kiro steering and OpenSpec config are standards
     Given a repository with .kiro/steering/product.md, .kiro/steering/tech.md and openspec/config.yaml
     When prep_review.py prepares a Spec Review of a native feature
     Then the Review context lists all three files as Repo Standard sources
   ```

   **Proof**: test

   **Changed**: 2026-12-11 by adopt-sdd-ideas: the Scenario uses two steering files, because the criterion says "every" file and one file did not prove it (Verifier round 5).

6. **INTEROP-02**: WHEN `prep_review.py` prepares a Spec Review of an `openspec/changes/<name>/` folder THEN the Review context SHALL list `openspec/specs/<capability>/spec.md` for every capability that has a delta under the change's `specs/`, and SHALL name a capability with no current spec as new.

   ```gherkin
   Scenario: INTEROP-02.S1 baselines listed for an OpenSpec change
     Given openspec/changes/add-2fa/specs/auth/spec.md and openspec/specs/auth/spec.md
     When prep_review.py prepares a Spec Review of openspec/changes/add-2fa/
     Then the Review context lists openspec/specs/auth/spec.md as the current spec for auth
   ```

   **Proof**: test

   ```gherkin
   Scenario: INTEROP-02.S2 new capability has no baseline
     Given openspec/changes/add-2fa/specs/otp/spec.md and no openspec/specs/otp/
     When prep_review.py prepares a Spec Review of openspec/changes/add-2fa/
     Then the Review context names otp as a new capability with no current spec
   ```

   **Proof**: test

7. **INTEROP-03**: The `references/standards.md` section 1 SHALL name `.kiro/steering/` and `openspec/config.yaml` as Repo Standard sources.

   ```gherkin
   Scenario: INTEROP-03.S1 standards name the sources
     Given the final references/standards.md
     When the Verifier reads section 1
     Then it lists .kiro/steering/ and openspec/config.yaml among the Repo Standard sources
   ```

   **Proof**: retired

   **Changed**: 2026-12-16 by fit-smaller-models: the skill files this Scenario was proven on are rewritten into Pieces and Trigger files, so its PASS row cites text that no longer exists (D-fit-smaller-models.11).

8. **REQS-01**: The `specify.md` reference SHALL define one list of two requirement-set checks (two criteria that conflict; behavior the criteria allow or forbid that the user would find surprising) and run it in the closure gate, raising a surprising behavior only as a question that names the concrete case.

   ```gherkin
   Scenario: REQS-01.S1 Specify runs the list
     Given the final skills/spec-driven/references/specify.md
     When the Verifier reads the Requirement Closure Gate
     Then it runs the two requirement-set checks defined once in that file
     And a surprising behavior is put to the user as a question naming the concrete case, never added as a criterion by default
   ```

   **Proof**: retired

   **Changed**: 2026-12-16 by fit-smaller-models: the skill files this Scenario was proven on are rewritten into Pieces and Trigger files, so its PASS row cites text that no longer exists (D-fit-smaller-models.11).

9. **REQS-02**: The Spec Reviewer SHALL run the same list under Verification, raising a conflict as a Finding that names the criteria involved and a surprising behavior as a Thought Partnership Finding that names the concrete case.

    ```gherkin
    Scenario: REQS-02.S1 reviewer runs the list
      Given the final agents/spec-reviewer.md
      When the Verifier reads its Verification dimension
      Then it runs the requirement-set checks from specify.md
      And a conflict is a Finding naming the criterion IDs, while a surprising behavior is a Thought Partnership Finding naming the concrete case
    ```

    **Proof**: retired

    **Changed**: 2026-12-16 by fit-smaller-models: the skill files this Scenario was proven on are rewritten into Pieces and Trigger files, so its PASS row cites text that no longer exists (D-fit-smaller-models.11).

10. **CONTEST-01**: WHILE a Finding is being grilled the agent SHALL dispute it only with evidence the reviewer could have read, such as a `file:line` or a command's output.

    ```gherkin
    Scenario: CONTEST-01.S1 contests need checkable evidence
      Given the final references/review.md
      When the Verifier reads the grill step
      Then it says a disagreement without evidence the reviewer could have read is not offered as an argument
    ```

    **Proof**: retired

    **Changed**: 2026-12-16 by fit-smaller-models: the skill files this Scenario was proven on are rewritten into Pieces and Trigger files, so its PASS row cites text that no longer exists (D-fit-smaller-models.11).

11. **CONTEST-02**: IF a disagreement rests on knowledge outside the repository THEN the agent SHALL mark it `ESCALATE: <what only the human knows>` and put it to the human without arguing either side, and the `**Grill notes**:` line SHALL record whether it was a contest or an escalation.

    ```gherkin
    Scenario: CONTEST-02.S1 escalation to the human
      Given the final references/review.md
      When the Verifier reads the grill step
      Then it describes the ESCALATE marker and says the Grill notes line records contest or escalation
    ```

    **Proof**: retired

    **Changed**: 2026-12-16 by fit-smaller-models: the skill files this Scenario was proven on are rewritten into Pieces and Trigger files, so its PASS row cites text that no longer exists (D-fit-smaller-models.11).

**Independent Test**: each criterion is checked alone by its test or by reading its file.

---

### P1: README ⭐ MVP

**User Story**: As a reader of this repository, I want the README to match the new rules, so that nobody learns the old ones.

**Why P1**: the user asked for every item of this feature; the grill settled no lower priority.

**Acceptance Criteria**:

1. **DOC-02**: The `README.md` SHALL describe retired Scenarios, the cross-feature `--all` check, the independent-only Verifier and the tool-limited reviewers.

   ```gherkin
   Scenario: DOC-02.S1 README updated
     Given the final README.md
     When the Verifier reads the spec-driven workflow section
     Then it describes those four rules
   ```

   **Proof**: retired

   **Changed**: 2026-12-16 by fit-smaller-models: the README is rewritten by DOC-01 of fit-smaller-models, so the PASS row cites text that no longer exists (D-fit-smaller-models.11).

**Independent Test**: read the README.

---

## Requirement Traceability

| Requirement ID | Story | Phase | Status |
| --- | --- | --- | --- |
| XSPEC-01 | P1: Change an earlier Scenario | Execute | Verified |
| XSPEC-02 | P1: Change an earlier Scenario | Execute | Verified |
| XSPEC-04 | P1: Change an earlier Scenario | Execute | Verified |
| XSPEC-05 | P1: Change an earlier Scenario | Execute | Verified |
| XSPEC-06 | P1: Change an earlier Scenario | Execute | Verified |
| XSPEC-07 | P1: Change an earlier Scenario | Execute | Verified |
| DRIFT-01 | P1: Cross-feature regressions | Execute | Verified |
| DRIFT-02 | P1: Cross-feature regressions | Execute | Verified |
| DRIFT-03 | P1: Cross-feature regressions | Execute | Verified |
| DRIFT-04 | P1: Cross-feature regressions | Execute | Verified |
| VERI-01 | P1: Independent verification | Execute | Verified |
| VERI-02 | P1: Independent verification | Execute | Verified |
| SENSOR-01 | P1: Independent verification | Execute | Verified |
| TOOLS-01 | P1: Reviewers | Execute | Verified |
| TOOLS-02 | P1: Reviewers | Execute | Verified |
| SUMM-01 | P1: Reviewers | Execute | Verified |
| SUMM-02 | P1: Reviewers | Execute | Verified |
| SUMM-03 | P1: Reviewers | Execute | Verified |
| UNCH-01 | P1: Specs and grills | Execute | Verified |
| UNCH-02 | P1: Specs and grills | Execute | Verified |
| UNCH-03 | P1: Specs and grills | Execute | Verified |
| PBT-01 | P1: Specs and grills | Execute | Verified |
| INTEROP-01 | P1: Specs and grills | Execute | Verified |
| INTEROP-02 | P1: Specs and grills | Execute | Verified |
| INTEROP-03 | P1: Specs and grills | Execute | Verified |
| REQS-01 | P1: Specs and grills | Execute | Verified |
| REQS-02 | P1: Specs and grills | Execute | Verified |
| CONTEST-01 | P1: Specs and grills | Execute | Verified |
| CONTEST-02 | P1: Specs and grills | Execute | Verified |
| DOC-02 | P1: README | Execute | Verified |

**Coverage:** 30 total, 30 mapped to tasks, 0 unmapped

---

## Success Criteria

- [ ] All 39 live Scenarios pass the Verifier: 20 by tests, 19 by inspection; 3 Scenarios are retired.
- [ ] The existing suite (`python3 -m unittest discover -s tests`) still passes.
- [ ] `validate_scenarios.py --all` exits 0 on this repository after the Change.

## References

- `docs/research/sdd-comparison.md` sections 6 and 7: the EGM Comprehension reviewer, EGM's same-context refusal and Claude adapters, Kiro's bugfix specs, correctness properties and requirements analysis, OpenSpec deltas, EGM's resolve rules.
