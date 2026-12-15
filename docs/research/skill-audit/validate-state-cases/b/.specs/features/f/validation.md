# F Validation

**Verifier**: independent sub-agent (author ≠ verifier)

| Scenario | Spec-defined outcome (Then) | `file:line` + assertion | Result |
| -------- | --------------------------- | ----------------------- | ------ |
| PAY-01.S1 | 400 | `tests/test_a.py:42` - `assert r.status == 400` | ✅ PASS |

**Result**: 3/3 killed - PASS ✅ (FAIL only when a survivor breaks behavior an Acceptance Criterion states)

**Overall**: ✅ Ready
