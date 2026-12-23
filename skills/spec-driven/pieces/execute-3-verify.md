# Execute 3: Verify

Every Task in `tasks.md` is ticked and committed. The Verifier checks the feature now, without asking the user first. You wrote the code, so you never verify it yourself.

## 1. Build the Verifier's context

Run `python3 {{SPEC_DRIVEN_DIR}}/scripts/prep_review.py verify <feature>`, with `--critical` only when the user named the feature critical while giving Execution Approval. Add `--base <ref>` when the feature's work does not start at the merge base with the main branch. The script prints the Verification context: the feature, its plan files and Grilling Records, the binding Decisions, the diff base, the commands, the report path, and `Faults to inject: 3` (or 5 with `--critical`). On a `STOP:` line, show it to the user and stop.

## 2. Start the `verifier` agent

Start a sub-agent of the type `verifier` and give it the Verification context, verbatim, as its whole prompt. Add nothing: no faults of your own, no hints, no summary of the work. When the harness lets you choose a model for a sub-agent, never give the Verifier the cheapest one.

The list of agent types may not show `verifier`: start it anyway. Only when that call fails, stop and tell the user that independent verification cannot run and the feature is not done. Never start another agent type in its place, never write a Verifier prompt of your own, and never write `validation.md` yourself.

## 3. When the Verifier returns

1. Run `git status --porcelain`. The Verifier writes only `.specs/features/<feature>/validation.md`. When anything else changed, tell the user which paths and the commit to restore them from, and restore nothing without their go-ahead.
2. Run `python3 {{SPEC_DRIVEN_DIR}}/scripts/validate_state.py <feature>`. It checks the report and runs the Scenario check for this feature and across every feature, whatever the report says.

The feature passes only when the report's verdict is PASS and `validate_state.py` exits 0. Anything else is a failed verification: go to step 5.

## 4. A pass

Commit the report on its own: `docs(spec): record Verifier PASS for <feature>`. Then tell the user, leading with the verdict: PASS, the path of `validation.md`, the report's **Test-rule hits** when it lists any, and one sentence saying that a Change Review is available when they want one, through `/code-review`.

`/code-review` is the user's to run. Never run it, never start the `change-reviewer` agent, and write no review Findings of your own. Do not push, open a pull request or publish Tickets; each needs its own go-ahead. Execute is finished.

## 5. A failed verification

The failed items are the entries under the report's `## Failed items`, plus each error `validate_state.py` printed that the report does not list. Nothing is fixed and nothing is planned yet: the code and the plan disagree, and which of them is wrong is the user's call.

1. **One item per turn.** Items with one cause and one fix (34 Scenarios a later feature superseded) are one item. Lead with the verdict, FAIL, and the report's **Test-rule hits** when it lists any. Then show the first failed item: what failed, its evidence, and the Scenario it concerns. Offer the two options:
   - **fix the Change**: the code or the tests are wrong, and the Scenario stands;
   - **change the Spec**: the Scenario is wrong, and it is rewritten or retired.

   An error in another feature's Scenarios blocks the gate like any other, so it cannot be left for later.

   Give your recommendation with its evidence, then end the turn and wait for the user's answer.
2. **Record each decision** in the feature's Grilling Record, in its Session path, under a subsection such as `### Verification round 1 (<YYYY-MM-DD>)`: the item, the two options, your recommendation, and the user's answer. Then put the next item, in the next turn.
3. **After the last decision**, and not before, plan the fixes as one fix Ticket for the round, as [tickets](../triggers/tickets.md) says. Each item gets a fix Task with a `**Fixes**` field naming it. For "change the Spec", the fix Task rewrites the Scenario in `spec.md`, or retires it with `**Proof**: retired` and its text kept, and brings its test in line. Run `validate_tasks.py <feature>` and commit the plan change on its own: `docs(tasks): add fix Ticket for verification round <r>`.
4. **Present the fix Ticket and end the turn.** It is built only when the user says to execute it. Then the fix Tasks run through `execute-2-task.md`, and this Piece runs again with a new Verifier. No fix round ever runs without the user. Leave the failed report in place, uncommitted: the next Verifier starts from it and checks only the fixes.

When the user asks to be walked through the built feature, open [the walkthrough](../triggers/walkthrough.md).

Next: end the turn.
