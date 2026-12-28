# Demo Validation

**Verifier**: independent sub-agent (author ≠ verifier)

**Verdict**: PASS

## Scenario-Anchored Check

| Scenario | Spec-defined outcome (Then) | `file:line` + assertion | Result |
| -------- | --------------------------- | ----------------------- | ------ |
| DEMO-01.S1 | first line is "id,name" | `tests/test_demo.py:6` - `assertEqual(lines[0], "id,name")` | ✅ PASS |

## Discrimination Sensor

**Sensor result**: 3/3 killed - PASS
