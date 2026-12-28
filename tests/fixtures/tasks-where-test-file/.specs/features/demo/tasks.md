# Demo Tasks

**Spec**: `.specs/features/demo/spec.md`

## Test Coverage Matrix

| Code Layer | Required Test Type | Proof type | Location Pattern | Run Command |
| --- | --- | --- | --- | --- |
| Skill prose | inspect | inspect | `validation.md` | build gate only |

## Gate Check Commands

| Gate Level | When to Use | Command |
| --- | --- | --- |
| Build | after every Task | `true` |

## Tickets

### K1: The rule is stated
**Delivers**: the demo skill states its export rule
**Covers**: DEMO-01 · DEMO-01.S1
**Blocked by**: none
**Tasks**: T1, T2

## Task Breakdown

#### T1: State the export rule

**What**: add the rule to step 3.
**Where**: `src/a.py` (test in `tests/test_a.py`)
**Requirement**: DEMO-01

**Tests**: inspect
**Scenarios**: DEMO-01.S1
**Gate**: build

#### T2: Mention the rule in the README

**What**: one line pointing at step 3.
**Where**: `README.md`
**Requirement**: none (documentation)

**Tests**: none (documentation)
**Scenarios**: none - this task writes no tests
**Gate**: build
