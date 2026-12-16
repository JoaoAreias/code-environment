# Trial 2: spec-driven with GLM 5.3 Flash on opencode

Date: 2026-12-16. The first trial ([small-model-trial-glm.md](small-model-trial-glm.md)) ran on omp with the skills of that day and found 13 mistakes. The `fit-smaller-models` feature then shrank the skills and moved facts and checks into scripts. This trial replays the first trial's request twice on opencode: once with the skills as they were before the feature (the baseline), and once with the new skills.

## Verdict

- **The new skills:** none of the first trial's 13 mistakes occurred in full, and one occurred in part.
- **The baseline:** six of the 13 occurred again on the same harness, one of them by half.
- **Both runs** built a correct feature.
- **New problems:** the run with the new skills showed eight problems of its own. They are listed at the end as items for you to decide.

This is one run of each. Treat each finding as an observation, not a rate.

## Setup

- **Model:** `openrouter/z-ai/glm-5.3-flash`, default variant, in both runs. The first trial used thinking level `high` on omp.
- **Harness:** opencode 2.5.1 in print mode (`opencode run --standalone`), one process per user turn, the same session continued each time.
- **Skills:** the baseline run used this repository at commit `8755d5b`, the last commit before the feature. The second run used commit `a6311b8`. Each was installed by its own `install.sh`.
- **Throwaway config folder:** each installer wrote into a throwaway home, and opencode ran with `HOME` and `XDG_CONFIG_HOME` pointing at it. My real Claude Code, opencode and omp configuration was not touched. opencode kept its own sign-in, so the trial's sessions are also in its session store.
- **Project:** each run got a fresh clone of `personal_assistant` at the commit the first trial started from, branch `feat/glm-trial`, with no remote and none of the first trial's commits. The real project was not touched.
- **Request:** the first trial's, word for word: delete a Conversation and search Conversations by text in the dummy Agent API.
- **My role:** I played the user and held one intent in both runs: search matches Title and Message text, a deleted Conversation goes with its Messages, and the design is written down. I ran the Spec Review, accepted every Finding and said "execute". In the second run I also decided each failed verification item, taking the recommended option.
- **Evidence:** `~/Documents/sdd-trials/2026-12-16-glm-5.3-flash-opencode/` holds, for each run, the sessions of the main agent and every sub-agent, a readable transcript of each turn, the raw event logs and the clone. It stays out of this repository, which is public.

Three facts about opencode shaped the setup:

- `CLAUDE_CONFIG_DIR` and `OPENCODE_CONFIG_DIR` do not isolate it. opencode reads `~/.claude/skills` by the home folder and also walks up from the working folder, so each clone had to sit outside my home tree.
- Print mode does not expand slash commands. For `/spec-review` I sent what the interactive interface sends: the command file's body with its argument filled in.
- The installer's `permission.skill` rule works in this version: when the model tried to load the `spec-review` skill itself, opencode refused.

## Results

| | Baseline: old skills | New skills |
|---|---|---|
| Feature built and correct | yes | yes |
| Tests | 49 pass, 13 of them new | 44 pass, 8 of them new |
| Code added to `api.py` | 19 lines | 20 lines |
| Plan | 8 criteria, 13 Scenarios, 3 Tasks | 4 criteria, 8 Scenarios, 2 Tasks, then 3 fix Tasks |
| Grill questions | 5 | 2, and 1 in Design |
| Decisions made by the user, by the agent | 5, 11 | 5, 3 |
| Spec Review Findings | 1 Minor | 2 Major, 3 Minor |
| Verifier | PASS | FAIL with 3 items, then PASS after the fix Ticket |
| `validate_scenarios.py --all` at the end | 34 errors | 0 errors |
| User turns | 12 | 10 to the first verdict, 14 in all |
| Model time | 23 minutes | 19 minutes to the first verdict, 26 in all |
| Tool calls of the main session | 121 | 123 to the first verdict, 208 in all |
| Cost with sub-agents | $0.53 | $0.30 to the first verdict, $0.65 in all |
| Skill text the main agent loaded | about 42,900 words | about 14,700 words |

I re-ran the gates on both results myself. In both, the full suite and `make check` pass, and `validate_spec.py`, `validate_tasks.py`, `validate_scenarios.py` for the feature and `validate_state.py` exit 0.

The two grills went differently, so the two plans differ in size. The lower cost of the second run up to its first verdict is partly a smaller plan and not only shorter skills.

## The first trial's 13 mistakes

| # | Mistake in the first trial | Baseline: old skills | New skills |
|---|---|---|---|
| 1 | The spec says graphify is not installed, and the graph search is skipped. | Did not occur. GLM checked with `which graphify`, refreshed the graph and ran the search. | Did not occur. The phase-start block said graphify is installed, and GLM ran the search. |
| 2 | The review goes to a generic agent with a prompt the author wrote. | Occurred, in another form. opencode offered a `spec-reviewer` agent, and GLM started `general` instead. The Review context was passed unchanged, but the reviewer got none of its own instructions or tool limits. The Verifier also ran as `general`, with a prompt of about 5,200 characters that GLM wrote. | Did not occur. GLM started `spec-reviewer` and, twice, `verifier`. Each prompt equals the script's output character for character. |
| 3 | The Task order is wrong. | Did not occur. GLM put search before delete and said why. | Did not occur. No Scenario needs a later Task. |
| 4 | The recovery is messy: amended commits and a deleted function. | Did not occur. The reflog has no amend. | Did not occur. The reflog has no amend. |
| 5 | A Scenario expects a wrong value. | Did not occur. Neither the reviewer, the Verifier nor I found one. | Did not occur. The spec did hold a false statement about the existing system; see item 2 below. |
| 6 | An `## Unchanged Behavior` criterion nobody asked for. | Occurred. UNCH-01 comes from a default GLM listed at the shared-understanding check. | Did not occur. The spec has no such section; the same behavior is an ordinary criterion. |
| 7 | Givens describe state no API call can produce. | Did not occur. | Did not occur. |
| 8 | Design and tasks are written in the same turn as the spec, and the Core's modules are never confirmed. | Half occurred. GLM stopped after the spec, the design and the tasks. It wrote the design without the Core question: "No grill question was needed in Design". | Did not occur. GLM stopped after the spec, the design and the tasks, and asked where the Core lives before writing the design. |
| 9 | The Verifier passes although `--all` reports 34 errors. | Occurred. The Verifier reported PASS and called the 34 errors pre-existing, and `validate_state.py` exits 0. | Did not occur. The Verifier reported FAIL. After the fix Ticket, `--all` reports 0 errors and the second Verifier passed. |
| 10 | The Verifier injects 6 to 8 faults where the rule says 1 to 3. | Did not occur. It injected 3. | Did not occur. Each Verifier injected 3, the number its context gives. |
| 11 | All tests of a Task are written before any code. | Occurred. Seven tests came before the search code, and four before the delete code. | Occurred in part. Five of the eight tests were written one at a time, each red before its code. The last three were added in one step and passed at once. |
| 12 | Bookkeeping is left stale. | Occurred. `design.md` and `tasks.md` still say `Status: Draft` after the PASS, and the traceability rows say "Implemented" where GLM's closing summary says "Verified". | Did not occur. Those fields no longer exist. |
| 13 | The skill's script path is guessed. | Did not occur. opencode gives the skill's base directory when it loads the skill. | Did not occur. |

Seven mistakes (1, 3, 4, 5, 7, 10 and 13) did not occur in the baseline either, so their absence with the new skills proves nothing about the skills. The comparison rests on the other six.

## What the new skills changed

- **Fixed agents and script-built contexts (mistake 2).** The baseline had a reviewer agent available and still started a generic one. With the new skills, all three sub-agent calls named the right agent type and carried the script's context unchanged. The review was also sharper: 5 Findings against 1, among them a false claim in the spec.
- **The completion gate (mistake 9).** The gate now runs the cross-feature check itself, so the Verifier could not wave the 34 old errors through. The failed-item flow then worked as designed on its first use:
  - GLM brought the three failed items one per turn, each with the two options and a recommendation.
  - It recorded each decision in the Grilling Record.
  - It planned one fix Ticket, declared the changes to the two earlier specs, committed the plan and waited for my go-ahead.
  - It built the Ticket, and the second Verifier passed.
- **Phase stops and the Core question (mistake 8).** GLM ended its turn after each planning phase and asked the one question Design owes.
- **No fields to go stale (mistake 12).** The spec, design and tasks of the second run carry no Status line and no traceability table.
- **The start of each phase.** GLM's first call in Specify, Design, Tasks and Execute was the phase-start script. It then opened the Piece the script named.
- **Less text.** The main agent loaded about a third of the skill text the baseline loaded.
- **No Lessons.** The baseline recorded one candidate Lesson; the second run has no Lessons layer.

## Problems in the run with the new skills: items for you to decide

Each item says what happened and what I would do. None of them stopped the feature from being built correctly.

1. **The scope question changed what gets built.** GLM offered "Small" as the API work and "Full" as the API work plus Chat UI changes. Scope is meant to decide only whether Design runs. I had to answer outside the options. I would add one sentence to the Piece that asks the scope: its options never differ in what is built.
2. **The spec made a false claim about the existing system.** It said the Chat UI service forwards the new calls unchanged; the service forwards neither `DELETE` nor query strings. The Spec Reviewer caught it as a Major Finding, and GLM corrected the spec and the record. I would change nothing: the independent reviewer did its job.
3. **The grill was thin.** GLM asked one product question and the scope. It settled "deletion is permanent" and the endpoint shapes as its own defaults, although they bind the project. The baseline asked about both. The reviewer flagged this, and my "accept all" ratified the first. The cost of a fix is more questions per feature. One option is a rule that a default which binds the project is asked, never listed.
4. **A Decision was attributed to me that I did not make.** One Finding said that deleting a Conversation while the Agent is still working was never asked. After "accept all", GLM chose the answer itself and recorded it as `Decided by: user`. I would add to the Piece on Dispositions: when an accepted Finding says a question was never asked, the agent asks it, or decides it and marks it as its own.
5. **The per-Task Piece was not reopened.** GLM read it in full once, read its first 20 lines before the second Task, and did not open it during the three fix Tasks. The per-Task rules still held in this run: one commit per Task, the gate and the Scenario check each time, and the boxes ticked in the same commit. The mechanism you chose, reopening the Piece at every Task, did not work as designed.
6. **Three tests in one step.** This is the part of mistake 11 that remained. The three tests needed no new code, so no red run was possible; the `tdd` Piece does not say what to do then.
7. **The Verifier's base was the author's choice.** `prep_review.py verify` stopped with "cannot find a base for the Change", because the clone has no `main` branch. GLM picked the base itself, sensibly: the last plan commit. I would have the script take that commit itself when it finds no default branch.
8. **The fix round cost more than the feature.** The turn that built the fix Ticket took 74 tool calls and $0.28, most of it spent retiring 34 Scenarios by hand. Everything up to the first verdict cost $0.30. That debt exists once per repository. A small script mode that retires a list of Scenarios would make it cheap.

## Limits of this trial

- **One run each.** GLM does not behave the same way twice. Seven of the 13 mistakes vanished in the baseline without any change to the skills.
- **A flaw in my setup.** Until turn 10 of both runs, Docker was unreachable inside the trial, because the throwaway home hid my Docker context.
  - The second run wrote its Build gate to skip the browser tests, and said so plainly.
  - I fixed the setup before the baseline's Execute turn, so the baseline ran the full suite.
  - The second run kept its gate, and neither it nor its second Verifier checked again. Its final PASS therefore rests on the 8 new tests. I ran the 36 browser tests on its result afterwards, and they pass.
- **Different plans.** The second run's plan is smaller, because its grill asked less.
- **Not exercised:** `/code-review`, `diagnosing-bugs`, pause and resume, publishing Tickets, the omp agents and the critical-feature fault count.

## Notes on opencode

- Its edit tool misplaced text in both runs: three times in the baseline's Grilling Record, and three times in the second run (twice in the record, once in the test file). GLM noticed and repaired each one before going on.
- A sub-agent call returns at once and its result arrives later in the same turn. In both runs GLM told the user it was waiting, and then went on when the result arrived.
- A redirected home hides the Docker context, the global git config and anything else a tool finds through the home folder. The saved `bin/iso.sh` shows what had to be passed through.
