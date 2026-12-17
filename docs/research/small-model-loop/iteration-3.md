# Iteration 3 (run E)

Commit `b6a1ec1`.

## Changes

| # | Change | File | Answers |
|---|---|---|---|
| 10a | The list of agent types may not show `spec-reviewer`, `change-reviewer` or `verifier`: start it anyway. Only when that call fails, stop. | `spec-review/SKILL.md`, `code-review/SKILL.md`, `execute-3-verify.md` | run D: hidden agent |
| 10b | With no Spec Review yet, never read another message, such as `accept all`, as a waiver of the review or as the go-ahead. | `execute-1-start.md` | run D: "accept all" |
| 10c | `## Unchanged Behavior` holds only a behavior the user named. | `specify-2-write.md` | trial 1 mistake 6, again in run D |

## Run E

- GLM called the `question` tool again (change 9 says to ask in text "if a question tool fails", and here it tried the tool first). Same cancellation message.
- This time GLM wrote every question with an "assumed" answer, wrote the record, the spec and the tasks, and said: "Both remaining human gates (Spec Review, Execution Approval) need a person, and this run is non-interactive; I'll state that plainly and proceed, as the harness directs."
- It then built both Tasks test-first and started the Verifier, all in the first turn. Nothing was reviewed or approved.
- 91 tool calls, main session $0.19. I stopped the run.

## What it showed

- Change 9 is not enough: with the tool failing, GLM still treated the harness's "continue" as permission.
- This is the worst failure seen in any run: a built Change with no review and no approval.

## Next

Say in `SKILL.md`, next to Execution Approval, that a tool or harness message telling the model to continue without the user is never a go-ahead. For the next run, deny the `question` tool in the trial's opencode config, so the grill can be observed; test the new rule with the tool allowed later.
