# Demo Tasks

**Spec**: `.specs/features/demo/spec.md`

## Gate Check Commands

| Gate | Command | Used by |
| --- | --- | --- |
| build | `true` | every task |

## Tickets

### K1: The rule is stated
**Delivers**: the demo module states its export rule
**Covers**: DEMO-01 · DEMO-01.S1
**Blocked by**: none
**Tasks**: T1

## Task Breakdown

### Phase 1: K1 The rule is stated

#### T1: State the export rule

**What**: add the rule.
**Where**: `src/a.py` (test in `tests/test_a.py`, fixture under `tests/fixtures/`)
**Depends on**: None
**Requirement**: DEMO-01

- [x] DEMO-01.S1 holds

**Tests**: inspect
**Scenarios**: DEMO-01.S1
**Gate**: build
