# Iteration 1 (run C)

Commit `eec4c26` on `exp/glm-loop`.

## Changes, and the problem each answers

| # | Change | File | Answers |
|---|---|---|---|
| 1 | The scope options describe the same feature and differ only in whether Design runs. | `spec-driven/pieces/specify-1-start.md` | trial 2, item 1: "Full" meant "also the Chat UI" |
| 2 | A choice later features must follow is asked, never listed as a default. | `grilling/SKILL.md` | trial 2, item 3: a thin grill |
| 3 | An accepted Finding that says a question was never asked is put to the user, never answered and recorded as theirs. | `spec-driven/pieces/review-1-dispositions.md` | trial 2, item 4: a Decision attributed to the user |
| 4 | `phase_start.py task <feature>` prints the next unticked Task and the per-Task rules in short; Execute runs it before every Task. | `phase_start.py`, `execute-1-start.md`, `execute-2-task.md` | trial 2, item 5: the per-Task Piece was not reopened |
| 5 | `tdd` says what to do when a test passes at once, and forbids writing several Scenarios' tests in one step. | `tdd/SKILL.md` | trial 2, item 6 |
| 6 | The Verifier's base falls back to the commit of the latest Spec Review report. | `prep_review.py` | trial 2, item 7: the author picked the base |
| 7 | `retire_scenarios.py` retires a list of Scenarios, or every unproven one of a feature, and `earlier-specs.md` says to use it. | new script, trigger file | trial 2, item 8: retiring 34 Scenarios by hand cost $0.28 |
| 8 | A round after a fix Ticket is a re-verification: the context says so and names the fix Tasks, and the Verifier checks only the fixes and plants no new fault. | `prep_review.py`, `validate_tasks.py`, `agents/verifier.md`, `execute-3-verify.md` | D-fit-smaller-models.58: the verification loop had no end |

Three wordings were shortened to stay inside the 20,000-word budget.

## Run C

- Turn 1: GLM ran the phase-start script, read the Piece, searched the code and found the deferred delete in `chat-ui`'s record.
- It then called opencode's `question` tool. In print mode opencode cancelled it with: "This non-interactive run cannot ask the user questions, so the question was cancelled. Continue without an answer; make reasonable assumptions and state them."
- GLM followed that. It decided every grill question itself, marked each `Decided by: agent`, and wrote the record, the spec and the tasks in the same turn. It built nothing and asked for review and approval.
- 34 tool calls, $0.04. I stopped the run there.

## What it showed

- None of changes 1 to 8 could be judged: the grill never happened.
- The skills' stops lost to a message from the harness. A person in opencode's interactive interface never sees that message; any scripted run does.

## Next

Tell the model what to do when a question cannot be asked: ask in text and end the turn, and never answer it itself.
