# Spec Review 1 · demo

**Verdict**: Ready with changes

## Findings

### SR1-F1 · The export criterion names no file format
- **Severity**: Major
- **Problem**: the criterion says "exports the rows" and names no format.
- **Disposition**: accept

### SR1-F2 · The empty-table case has no Scenario
- **Severity**: Minor
- **Problem**: nothing says what an export of an empty table holds.
- **Disposition**: reject: an empty table is never exported
