# Iteration 8 (run K)

Commit `7cd5a6d`. This is the state of the skills at the end of the loop.

## Changes

| # | Change | File | Answers |
|---|---|---|---|
| 18 | "Use the template in section 5, not an older spec's layout." | `specify-2-write.md` | run J: copied traceability table |
| 19 | "A fix Task that adds a Scenario comes first, so the gates of the Tasks after it find that Scenario proven." | `triggers/tickets.md` | run J: fix Task order |

## Run K: the full flow, 16 turns

- **Grill:** four questions in text plus scope, word for word; shared-understanding check.
- **Spec:** written from the template, with no traceability table (**change 18 held**).
- **Design** with the Core question; **Tasks**; all with stops.
- **Spec Review:** 1 Minor (the test fixture would reach into the module's private dicts), 1 Cosmetic. Plan edits committed after the Dispositions.
- **Verifier:** 2 failed items. The first: a test that carried SRCH-01.S1 had **no assertion at all**; an edit had dropped its two asserts. The second: the 34 old Scenarios, as one item.
- **Fix round:** the Task that restores the assertions came first, then the two retirements with `retire_scenarios.py --unproven`. Re-verification (`**Round**: re-verification of K3`) passed.

I re-ran the gates on the result: 46 tests and every validator pass, `--all` reports 0 errors. Cost $0.71 with sub-agents.

## What it showed

- Change 18 held. Change 19 was not put to the test: no fix Task added a new Scenario in this run.
- The Verifier caught a test with no assertions, which no other gate catches: a test that asserts nothing passes, and `validate_scenarios.py` only checks that it carries the Scenario's text.

## Where the loop ends

Five consecutive runs (G, H, I, J, K) went from the request to a passing Verifier:

| Run | Iteration | Turns | Scenarios | Tests | Cost |
|---|---|---|---|---|---|
| G | 5 | 15 | 8 | 44 | $0.45 |
| H | 5 | 15 | 10 | 46 | $0.67 |
| I | 6 | 15 | 10 | 46 | $1.23 |
| J | 7 | 17 | 13 | 49 | $1.07 |
| K | 8 | 16 | 10 | 46 | $0.71 |

Across them, every one of the first trial's 13 mistakes was either absent or caught: by a gate, the Spec Reviewer, the Verifier, or the author stopping to ask. The mistakes GLM still makes as author (a Scenario with a wrong Then, an unreachable Given, a lost assertion, a weakening fix) are caught by the independent agents, which is the job they have.

## What remains open

1. **Print mode.** opencode's `opencode run` cancels a question and tells the model to continue. The skills now stop anyway (runs G to K), but any scripted use is where the workflow is weakest.
2. **Cost varies,** $0.45 to $1.23, mostly in the Execute turn.
3. **The 34 old Scenarios** of `personal_assistant` were retired in every run, in the clones only; the real project still has them.
4. **Change 19** is untested.
5. **A test with no assertion** is caught only by the Verifier's reading; a check in `validate_scenarios.py` would catch it earlier.
6. The Main path is at the 20,000-word limit, so every new rule costs a cut elsewhere.
