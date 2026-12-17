# Changes to Earlier Specs

Open this when a feature changes or retires a criterion or Scenario that an earlier feature's spec owns.

A Scenario changes only in the spec that owns it. This feature's spec declares the change in a `## Changes to Earlier Specs` section, the change is reviewed with the rest of the plan, and the earlier spec stays as it is until Execute. Write the section only when the grill settled such a change.

## The section

One row per changed or retired criterion or Scenario of the other feature:

| Column | What it holds |
| --- | --- |
| ID | The earlier feature and the ID of its criterion or Scenario. IDs are local to a feature, so the feature is always named. |
| New text or `retired` | The complete new text (the EARS sentence of a criterion, the Given/When/Then of a Scenario), or the word `retired`. |
| Reason | Why this feature changes the earlier promise. |

```markdown
| ID | New text or `retired` | Reason |
| --- | --- | --- |
| `csv-export` CSV-02.S1 | Given an order of 3 rows / When it is exported / Then the file has a header and 3 rows | the header became required |
| `csv-export` CSV-03.S1 | `retired` | exports are no longer emailed |
```

- A criterion and its Scenarios stay consistent. When a Scenario's new text no longer fits its criterion, the criterion gets a row too.
- A criterion whose Scenarios are all retired keeps its text and gets no row.

## What a row may do

- **An earlier `test` Scenario** is rewritten in place: its row holds the new text, and its tests keep the Scenario's ID.
- **An earlier `inspect` Scenario** is retired, never rewritten in place: its proof was a reading nothing repeats, so new text would look proven without being checked. Its row says `retired`, and the new behavior is a Scenario among this feature's own criteria.
- **A retired Scenario** comes back only through a later feature's row that holds its text.
- **A legacy plan's** criteria and Scenarios are changed and retired exactly as a native spec's are.
- **A foreign plan** is never changed this way: it has no Scenarios of ours. Tell the user what in it no longer holds.

## In Tasks

Write one Task for each earlier spec the rows name. Its `**Where**` names the earlier `spec.md`, and its `**What**` and `**Done when**` name the three parts below.

## In Execute

The Task applies every row for its earlier spec in one commit:

1. **The rewrite.** Rewrite each criterion and Scenario the rows name in the earlier `spec.md`. A retired Scenario keeps its text, and its proof line becomes `**Proof**: retired`.
2. **The `Changed` line.** After each rewritten criterion or Scenario, add `**Changed**: <YYYY-MM-DD> by <this feature>: <reason>`.
3. **The tests.** A test that carries a rewritten Scenario's ID is updated to its new text and new outcome. A test that claims a retired Scenario is removed, with a commit-body line `Removed test: <file>::<name> - Scenario <ID> retired; asserted <what it checked>`.

Committed apart, the earlier spec and its tests would disagree and `validate_scenarios.py` would fail in between. The reviewed plan declared these test changes, so they need no further question. A change to another feature's spec or tests that no row declares goes to the user.

## Retiring many Scenarios

Never retire Scenarios by hand, one edit each. The Task that applies the rows runs `python3 {{SPEC_DRIVEN_DIR}}/scripts/retire_scenarios.py <owning feature> --by <this feature> --reason "<why>" --ids <ID,ID,...>`, or `--unproven` for every `test` Scenario of that feature that no test proves. It sets `**Proof**: retired`, keeps the text and adds the `**Changed**` line.
