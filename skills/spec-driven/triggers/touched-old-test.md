# A Touched Pre-existing Test

Open this when a Task modifies or breaks a test that claims no Scenario: a test with no Scenario ID and Given/When/Then text in its docstring or the comment above it.

Such a test is a **Grandfathered Test** while no Change touches it, and it keeps its protection. Once a Task modifies or breaks it, `validate_scenarios.py --since` fails it as an **Unclaimed Test**, and the Task settles it in one of three ways before its gate.

## 1. It breaks the test rule: remove it

A test that only asserts a configuration value, only calls a mock, or asserts what a fake received when the behavior is not a message sent outside the system breaks the test rule. Remove it. It is not repaired, and it is not claimed by a back-filled Scenario. Write in the commit body:

```
Removed test: <file>::<name> - breaks the test rule; asserted <what it checked>
```

When the behavior it touched is part of a Scenario of this feature, the Task proves that Scenario with a new test that follows the rule.

## 2. It checks behavior the user wants kept: claim it

Propose a Scenario that states the behavior the test checks, with concrete values, under the acceptance criterion it belongs to. Ask the user to confirm it. Once confirmed, add it to `spec.md`, and give the test that Scenario's ID and text, copied word for word. Then the test is a Behavior Test like any other.

## 3. Otherwise: rewrite or remove it

When the user does not want the behavior pinned, rewrite the test so it claims an existing Scenario of this feature, or remove it. Write in the commit body:

```
Removed test: <file>::<name> - unclaimed; asserted <what it checked>
```

## Never keep a Legacy Path

Never keep old production code alive only so that such a test stays green. An old implementation beside its replacement, exercised only by a test, is a **Legacy Path**: delete the old code, and claim or drop the test as above.

A test that proves a Scenario is not handled here: the `tdd` skill says what may happen to it.
