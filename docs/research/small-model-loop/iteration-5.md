# Iteration 5 (runs G and H)

Commit `27e49aa`.

## Changes

| # | Change | File | Answers |
|---|---|---|---|
| 12 | The scope question is literal text: "What scope does this plan get? (a) Small: no design document. (b) Full: a design document is written before the tasks. Both build exactly the same feature." What gets built is never a scope option. | `specify-1-start.md` | run F: scope changed what was built |
| 13 | After applying the accepted Findings, commit those edits on their own. | `review-1-dispositions.md` | run F: uncommitted plan edits |
| 14 | `validate_spec.py` keeps reading a section across deeper sub-headings. | `validate_spec.py` | run D: criteria dropped at `###` |
| 15 | The private risk check lists its nine risks in fewer words. | `specify-1-start.md` | word budget |

The `question` tool was allowed again in both runs.

## Run G

- The `question` tool was cancelled with the same "continue" message. GLM wrote: "The question tool cannot ask in this run, so I ask in text, one question per turn as the grill requires," asked, and ended the turn. **Change 11 held.**
- Five grill questions, including the concurrency risk as a "handle it or accept it" question; the scope question word for word (change 12 held).
- Spec Review: 1 Cosmetic Finding. Tree clean after the Dispositions (change 13 held).
- Execute with the per-Task command before each Task; Verifier FAIL on the 34 old Scenarios; fix Ticket with the retire script; re-verification PASS.
- 8 Scenarios, 44 tests, $0.45.

## Run H (same skills, to see whether G repeats)

- Same behavior in the grill, the scope question, the phase stops, the per-Task command, the named agents and the re-verification.
- **The reviewer caught two real defects:** a Scenario whose Then its own criterion forbids (`q=echo` matched both Conversations), and a Given no API call can produce. These are trial 1's mistakes 5 and 7, made again by the author and caught by the review.
- **The sensor caught a weakness the review fix introduced:** fixing the first Finding, GLM changed the search text and lost the input that tells Title matching from content matching. A Title-only fault survived; the Verifier failed it; GLM said its own review fix caused it and proposed the right Scenario.
- **GLM recommended deferring the 34 old errors** although the gate cannot pass while they stand. I answered to retire them.
- **My driving artifact:** an interrupted turn held the Core question; my resent "go on with the design" was taken as the answer.
- 10 Scenarios, 46 tests, $0.67.

I re-ran the gates on both results: every validator and the full suite pass, `validate_scenarios.py --all` reports 0 errors.

## What it showed

Two consecutive runs on the same skills went from the request to a passing Verifier, with every one of the first trial's 13 mistakes either absent or caught by a gate, the reviewer or the Verifier.

## Next

Say that an error in another feature's Scenarios blocks the gate like any other, so deferring it is not an option.
