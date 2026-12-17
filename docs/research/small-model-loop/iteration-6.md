# Iteration 6 (run I)

Commit `5171be4`. This was the first run with every change of iterations 1 to 6 together, on the feature branch after it was fast-forwarded to `exp/glm-loop`.

## Change

| # | Change | File | Answers |
|---|---|---|---|
| 16 | An error in another feature's Scenarios blocks the gate like any other, so it cannot be left for later. | `execute-3-verify.md` | run H: GLM recommended deferring the 34 old errors |

## Run I: the full flow, 15 turns

- **Grill:** four questions in text (Agent API only or also the page, what search matches, what deleting means, scope), then the shared-understanding check. The `question` tool was allowed and was not called.
- **Scope:** asked word for word, both options the same feature.
- **Stops:** after the spec, the design (with the Core question) and the tasks.
- **Spec Review** by the named agent: 1 Major (four Givens the public API cannot set up: Titles that differ from the first Message), 1 Minor (the delete-versus-send race), 1 Cosmetic. The Major is trial 1's mistake 7, made by the author and caught by the reviewer.
- **Dispositions:** "accept all" led GLM to apply the Findings, commit them, and **ask** the race question it was never asked. I chose "accept the risk"; it committed that too. Tree clean.
- **Execute:** the per-Task command before each Task. Full gate, 46 tests.
- **Verifier:** all 3 injected faults killed. FAIL on the 34 old Scenarios only. GLM offered "fix the Change" and "change the Spec" and no third "leave it for later" option: **change 16 held**.
- **Fix round:** `retire_scenarios.py` for both earlier features, then the re-verification (`**Round**: re-verification of K3`) passed.

I re-ran the gates on the result: every validator and the full suite (46 tests) pass, and `validate_scenarios.py --all` reports 0 errors.

| Turn | What | Cost |
|---|---|---|
| 1-5 | grill | $0.07 |
| 6-9 | spec, design, tasks | $0.17 |
| 10-12 | review and Dispositions | $0.15 |
| 13 | Execute and the first Verifier | $0.41 |
| 14-15 | failed items and the fix round | $0.25 |
| | sub-agents (reviewer, two Verifiers) | $0.18 |
| | **total** | **$1.23** |

## What it showed

- Three consecutive runs (G, H, I) went from the request to a passing Verifier.
- **New problem:** GLM put the 34 old Scenarios to me as "Failed item 1 of 34", one per turn, as the rule says. It saw the problem itself and added that the same answer would cover the other 33. Thirty-four turns for one cause is not what the rule meant.
- The Execute turn varies most in cost: $0.41 here, $0.43 in run F, about $0.14 in run G.

## Next

Items that share one cause and one fix are one failed item (iteration 7).
