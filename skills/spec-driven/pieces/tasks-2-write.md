# Tasks 2: Write the Task Plan

The Tickets and Tasks are settled.

## 1. Write `.specs/features/<feature>/tasks.md`

````markdown
# [Feature] Tasks

Build these Tasks with the `spec-driven` skill, activated by name; if it cannot be activated, stop and tell the user. Nothing is built before Execution Approval: a `/spec-review` ran, its Findings have Dispositions, and the user said to execute.

**Spec**: `.specs/features/[feature]/spec.md`
**Design**: `.specs/features/[feature]/design.md` (leave the line out when there is none)
**Grilling Record**: `.specs/decisions/[slug].md`

## Test Coverage Matrix

> Generated from the codebase and the spec. Guidelines found: [files, or "none"].

| Code Layer | Required Test Type | Proof type | Location Pattern | Run Command |
| --- | --- | --- | --- | --- |
| [layer] | [unit/integration/e2e/inspect/none] | [test/inspect/none] | [glob, or the Verifier's report for inspect] | [command] |

## Gate Check Commands

| Gate Level | When to Use | Command |
| --- | --- | --- |
| [Quick/Full/Build] | [when] | [command] |

## Tickets

### K1: [the deliverable, in the user's terms]
**Delivers**: [what works for the user once this Ticket is done, without file paths]
**Covers**: [CAT]-01, [CAT]-02 · [CAT]-01.S1, [CAT]-02.S1
**Blocked by**: none
**Tasks**: T1, T2

## Task Breakdown

#### T1: [Decline an expired card in PaymentService]

**What**: [one sentence: the exact deliverable]
**Where**: `src/payments/service.py` (test in `tests/test_payments.py`)
**Reuses**: `src/payments/card.py` `Card.is_expired`
**Requirement**: [CAT]-01

**Done when**:

- [ ] [The outcome [CAT]-01.S1 names] holds through the public interface
- [ ] Gate check passes: full, with `--only [CAT]-01.S1`

**Tests**: integration
**Scenarios**: [CAT]-01.S1
**Gate**: full

**Commit**: `feat(payments): decline an expired card`
````

- Tasks are listed in the order they run, and a Ticket's `Blocked by` is the only dependency notation.
- `**Scenarios**` names every Scenario the Task proves or delivers, `test` and `inspect` alike. A Task with `Tests: none` writes `**Scenarios**: none`.
- Each `Done when` line is a binary check. The last one names the Task's gate.
- Write the Ticket markup exactly as shown: `validate_tasks.py` finds Tickets by their `### K<n>:` headings under `## Tickets`.
- Never write a `**Tracker**` line; publishing writes it.

## 2. Run the script

Run `python3 {{SPEC_DRIVEN_DIR}}/scripts/validate_tasks.py <feature>`. It fails a missing section, a Task without its `Tests` or `Gate` field, a Task with tests and no `Scenarios`, a Scenario no Task names, a Task in no Ticket or in two, and a `Blocked by` that names a later Ticket. It warns when a `Where` names more than one code file. A non-zero exit means fix the plan and run it again. Read every warning and fix what it shows.

## 3. Present the plan

Show the user the path of `tasks.md`, each Ticket with its `Delivers` line, and the number of Tasks. Say that the Test Coverage Matrix and the Gate Check Commands were generated from the codebase and are theirs to correct. Their agreement is provisional and never starts Execute.

The plan now needs a Spec Review. `/spec-review` is the user's to run: never run it yourself and never start a reviewer agent. Tickets are not published here either; publishing happens only when the user says "publish tickets".

Next: end the turn.
