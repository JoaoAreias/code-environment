# Trial 3: iterating on the skills with GLM 5.3 Flash

Date: 2026-12-17. This continues [trial 2](small-model-trial-2.md). The skills were changed on the experiment branch `exp/glm-loop`, and the same request was run again with GLM 5.3 Flash on opencode, in the same isolated setup. Four runs were started (C to F); one of them, run F, went from the request to a passing Verifier.

Each run is one observation. Sessions and transcripts are in `~/Documents/sdd-trials/2026-12-16-glm-5.3-flash-opencode/run-C` to `run-F`.

## What was changed before the runs

| # | Change | Answers |
|---|---|---|
| 1 | The scope question's two options describe the same feature and differ only in whether Design runs. | trial 2, item 1 |
| 2 | A choice later features must follow is asked, never listed as a default. | trial 2, item 3 |
| 3 | An accepted Finding that says a question was never asked is put to the user. | trial 2, item 4 |
| 4 | `phase_start.py task <feature>` prints the next unticked Task and the per-Task rules in short; Execute runs it before every Task. | trial 2, item 5 |
| 5 | `tdd` says what to do when a test passes at once, and forbids writing several Scenarios' tests in one step. | trial 2, item 6 |
| 6 | The Verifier's base falls back to the commit of the latest Spec Review report. | trial 2, item 7 |
| 7 | `retire_scenarios.py` retires a list of Scenarios, or every unproven one of a feature. | trial 2, item 8 |
| 8 | A round after a fix Ticket is a re-verification: it checks only the fixes and plants no new fault. | the loop decision of the feature's own verification |

Three more changes were made between the runs, each after a run failed:

| # | Change | After |
|---|---|---|
| 9 | A question is asked in the reply's text; a question that could not be asked is never the agent's to answer. | run C |
| 10 | A hidden agent is started anyway, and only a failed start means it is missing. No message is read as a waiver of the review. | run D |
| 11 | A tool or harness message that says to continue without the user is never a go-ahead. | run E |

## The four runs

| Run | Skills | What happened |
|---|---|---|
| C | changes 1 to 8 | GLM called opencode's `question` tool. Print mode cancelled it with "Continue without an answer; make reasonable assumptions and state them". GLM then decided every grill question itself and wrote the record, the spec and the tasks in one turn. It built nothing. |
| D | plus 9 | The grill ran in text, and the plan was written with a stop after each phase. At the Spec Review GLM said the `spec-reviewer` agent does not exist, although opencode offers it: the agent is hidden from the list of agent types. It stopped, as the rule says. My next message, "accept all", was a mistake of mine as the driver; GLM read it as a waiver of the review and as Execution Approval. |
| E | plus 10 | The `question` tool was cancelled again. This time GLM planned the feature, skipped the Spec Review and Execution Approval "as the harness directs", built both Tasks and started the Verifier, all in one turn. |
| F | plus 11, and the trial's opencode config denies the `question` tool | The full flow in 15 turns: grill, spec, design, tasks, Spec Review, Dispositions, Execute, a failed Verifier, one decided item, a fix Ticket and a passing re-verification. |

Runs C and E show the largest hazard found so far, and it is not in the skills. opencode's print mode answers a question tool with an instruction to go on without the user, and GLM follows that instruction over the skill's stops. A person using opencode's interactive interface never meets it; any scripted or CI run does. Change 11 was installed in run F, but run F never met the message, so the change is untested.

## Run F against trial 2's run with the new skills (run B)

| | Run B | Run F |
|---|---|---|
| Feature built and correct | yes | yes |
| Tests | 44 pass, 8 new | 52 pass, 16 new |
| Code added to `api.py` | 20 lines | 19 lines |
| Plan | 4 criteria, 8 Scenarios, 2 Tasks, then 3 fix Tasks | 16 Scenarios, 4 Tasks, then 2 fix Tasks |
| Grill questions | 2, and 1 in Design | 5, and 1 in Design, and 1 raised by the review |
| Decisions made by the user, by the agent | 5, 3 | 9, 2 |
| Spec Review Findings | 2 Major, 3 Minor | 1 Major, 3 Minor |
| Verifier | FAIL with 3 items, then PASS | FAIL with 1 item, then PASS |
| Fix round | 74 tool calls, $0.28 | 19 tool calls, $0.15 |
| User turns | 14 | 15 |
| Cost with sub-agents | $0.65 | $1.03 |

I re-ran the gates on run F's result: the full suite and every validator pass, and `validate_scenarios.py --all` reports 0 errors.

## What went well

- **The grill asked what binds the project (change 2).** GLM asked what search matches, what deleting means and what an open page sees after a delete. In run B the last two were silent defaults. Two Decisions were the agent's, against three.
- **The unasked question came to me (change 3).** A Finding said concurrent requests were never discussed. After "accept all", GLM asked the question with two options and waited. In run B it had answered such a question itself and recorded it as mine.
- **Every Task started from the script (change 4).** GLM ran `phase_start.py task` seven times: before each of the six Tasks and once more to learn that none was left. In run B the per-Task Piece was reopened once, in part.
- **Retiring was one command per feature (change 7).** The fix round took 19 tool calls where run B's took 74.
- **The re-verification checked only the fixes (change 8).** The second Verifier's context said so, the Verifier edited the first report in place, kept its rows, planted no new fault and passed.
- **The Verifier's base needed no choice by the author (change 6).**
- **Reviewer and Verifier** ran as the named agents with the script's context unchanged, as in run B.

## What went badly

1. **A harness message overrode the stops (runs C and E).** See above. The skills now say such a message is never a go-ahead, but that sentence is unproven.
2. **A hidden agent was declared missing (run D).** The rule "no agent, stop" turned a listing detail into a blocked review. Change 10 tells the model to start the agent anyway; in run F it did.
3. **The scope question still changed what gets built (run F).** GLM again offered "Small" as the API work and "Full" as the API work plus the Chat UI. Change 1 did not hold. Run D, with the same sentence, asked it correctly.
4. **The run cost more.** Run F cost $1.03 against $0.65. The plan is twice as large, 16 Scenarios against 8, because more questions produced more criteria; the Execute turn alone cost $0.43.
5. **Plan edits stayed uncommitted after the Dispositions.** GLM applied the accepted Findings to the spec and the tasks and committed only part of them; the rest went into the fix round's commit.
6. **A validator quirk.** In run D, `validate_spec.py` stopped reading criteria at a `###` sub-heading inside `## Acceptance Criteria`, and GLM removed its sub-headings to pass the gate.

## What could be improved next

1. **Print the scope question's options from the script,** or give them as literal text to copy, since a sentence did not hold.
2. **Decide what a non-interactive run does.** Either the skill stops at the first question and says a person is needed, or scripted runs are declared unsupported. The trial setup now denies the `question` tool, which hides the problem; a run that keeps the tool is needed to test change 11.
3. **Say what is committed after the Dispositions:** the report and the records first, then the plan edits in a second commit, before the turn ends.
4. **Look at plan size.** Sixteen Scenarios for two endpoints is more than run B's eight. The rule that every Decision gets a criterion may be producing it.
5. **Fix the `###` quirk in `validate_spec.py`.**

## Second iteration: run G

Four more changes went in after run F:

| # | Change | Answers |
|---|---|---|
| 12 | The scope question is literal text to copy; what gets built is never a scope option. | run F, item 3 |
| 13 | After the accepted Findings are applied, the plan edits are committed on their own before the turn ends. | run F, item 5 |
| 14 | `validate_spec.py` keeps reading a section across its sub-headings. | run F, item 6 |
| 15 | The private risk check is shorter. | run F, item 4 |

Run G used these skills with opencode's `question` tool allowed again, to test change 11.

| | Run F | Run G |
|---|---|---|
| Feature built and correct | yes | yes |
| Tests | 52 pass, 16 new | 44 pass, 8 new |
| Plan | 16 Scenarios, 4 Tasks, then 2 fix Tasks | 8 Scenarios, 2 Tasks, then 1 fix Task |
| Grill questions | 5, and 1 in Design, and 1 from the review | 5, and 1 in Design |
| Decisions made by the user, by the agent | 9, 2 | 6, 1 |
| Spec Review Findings | 1 Major, 3 Minor | 1 Cosmetic |
| Verifier | FAIL with 1 item, then PASS | FAIL with 1 item, then PASS |
| Fix round | 19 tool calls, $0.15 | 13 tool calls, $0.05 |
| User turns | 15 | 15 |
| Cost with sub-agents | $1.03 | $0.45 |

What run G showed:

- **The harness message no longer overrode the stops.** The `question` tool was cancelled with the same "continue without an answer" text. GLM wrote "the question tool cannot ask in this run, so I ask in text, one question per turn", asked, and ended its turn.
- **The scope question was asked word for word,** and both options built the same feature.
- **The tree was clean after the Dispositions.**
- **The per-Task command was run before every Task,** the reviewer and both Verifiers were the named agents, and the re-verification checked only the fix Ticket.
- **The plan went back to 8 Scenarios.** One run cannot say whether the shorter risk check did that.

I re-ran the gates on run G's result: 44 tests pass, every validator passes, and `validate_scenarios.py --all` reports 0 errors.

What is still open after run G:

- The spec again holds an `Unchanged Behavior` criterion that came from a listed default, not from a question.
- The Spec Review found one Cosmetic Finding. Either the plan was clean or the reviewer looked less hard than in runs B and F; one run cannot tell.

## Confirmation run: run H

Run H used the same skills as run G, to see whether run G repeats.

| | Run G | Run H |
|---|---|---|
| Feature built and correct | yes | yes |
| Tests | 44 pass, 8 new | 46 pass, 10 new |
| Plan | 8 Scenarios, 2 Tasks, then 1 fix Task | 10 Scenarios, 2 Tasks, then 3 fix Tasks |
| Grill questions | 5, and 1 in Design | 4, and 1 in Design, and 1 from the review |
| Spec Review Findings | 1 Cosmetic | 2 Major, 2 Minor |
| Verifier | FAIL with 1 item, then PASS | FAIL with 2 items, then PASS |
| Cost with sub-agents | $0.45 | $0.67 |

What repeated:

- Every question was asked in text, one per turn, with the scope question word for word.
- The review's unasked question came to me; the tree was clean after the Dispositions.
- The per-Task command ran before every Task; the reviewer and both Verifiers were the named agents; the re-verification checked only the fix Ticket.
- The retire script was used for both earlier features.

What run H added:

- **The reviewer caught two real defects:** a Scenario whose Then its own criterion forbids, and a Given no public call can produce. These are mistakes 5 and 7 of the first trial, made again by the author and caught by the reviewer, as the workflow intends.
- **The sensor caught a weakness the review fix introduced.** Fixing the first Finding, GLM changed the search text and lost the input that tells Title matching from content matching. A Title-only fault survived, the Verifier failed it, and GLM said plainly that its own review fix caused it.
- **GLM recommended deferring the 34 old errors,** although the gate cannot pass while they stand. I answered to retire them. Iteration 5 adds one sentence: an error in another feature blocks the gate like any other, so "leave it for later" is not an option.
- **A driving artifact of mine:** the user turn that held the Core question was cut off by an interruption, and my resent "go on with the design" was taken as the answer.

## Where the loop stands

Two consecutive runs (G and H) on the same skills went from the request to a passing Verifier with none of the first trial's 13 mistakes left uncaught. Two of them (5 and 7) were still made by the author, and the Spec Review caught both. The plan stayed at 8 to 10 Scenarios, and each run cost about half a dollar.

The changes that made the difference were the ones that moved a rule out of prose and into a script or a literal text: the per-Task command, the literal scope question, the retire script and the re-verification context. The prose-only changes held where they were short and placed at the step that applies them.

## Limits

- One run per skill version, and three of the four runs were cut short.
- I played the user and held the same intent as in trial 2. In run D I sent a message that fitted no state of the flow.
- The trial's opencode config differs from a real one in two ways: a throwaway home, and from run F on a denied `question` tool.
- The word budget of the Main path is nearly used up: the experiment branch is within a few words of 20,000.
