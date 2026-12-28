# The Walkthrough

Open this when the user asks to be walked through the built feature, to try it by hand. It runs after the Verifier, in the main session, and only on the user's request.

## 1. One check per turn

List the behaviors a user can see, one per Scenario that names one, in the spec's order. Present one at a time, then end the turn:

```
Check <N>: <short name> (<Scenario ID>)

Expected: <what should happen, specific and observable, from the Scenario's Then>

Does this work? Describe what you see.
```

## 2. Read the answer

| The user says | Result |
| --- | --- |
| "yes", "pass", "works", "next" | pass |
| "skip", "can't test", "n/a" | skipped |
| anything else | an issue: write down their words as given |

Infer how bad an issue is from its words; never ask the user for a severity:

| The words include | Severity |
| --- | --- |
| crash, error, exception, fails, broken | Blocker |
| doesn't work, wrong, missing, can't | Major |
| slow, weird, off, minor, small | Minor |
| color, font, spacing, alignment, visual | Cosmetic |
| none of these | Major |

## 3. Record

When the last check is done, add a section to the end of `validation.md`, below the Verifier's text, which stays as it is:

```markdown
## Walkthrough (<YYYY-MM-DD>)

| # | Check | Scenario | Result | Details |
| --- | --- | --- | --- | --- |
| 1 | <name> | <ID> | pass | - |
| 2 | <name> | <ID> | issue | <the user's words> · Severity: <inferred> |
```

## 4. Issues

Fix nothing during the walkthrough. Each issue is a failed item, and the user decides it the same way as a failed verification item, one per turn: fix the Change, or change the Spec. An issue that no Scenario covers can only be the second: the spec gains a Scenario for it, or the user drops it. After the last decision, the fixes become one fix Ticket, and nothing is built before the user says to execute it.
