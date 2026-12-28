---
name: spec-review
description: Human-triggered Spec Review of a spec-driven feature plan (spec, design, tasks) before Execution Approval. Runs the independent spec-reviewer agent. Use only when the user types /spec-review.
disable-model-invocation: true
argument-hint: "[feature]"
---

Spec Review of a spec-driven feature plan. `SD` = `{{SPEC_DRIVEN_DIR}}`. `<arguments>` = whatever the user typed after the command (may be empty).

1. From the repository root, run `python3 SD/scripts/prep_review.py spec <arguments>`.
   - Exit 1 (`STOP: ...`): show the message to the user verbatim and stop.
   - Exit 0: the output is the **Review context**.
2. Start a sub-agent of the type `spec-reviewer` with the Review context, verbatim, as its whole prompt. Add nothing: no summary, no opinion about the plan.
   - The list of agent types may not show `spec-reviewer`: start it anyway. Only when that call fails, stop and tell the user that the Spec Review cannot run until that agent is installed. Never start another agent type in its place, and never write a reviewer prompt of your own.
3. When it returns: if its reply starts with `STOP:`, show it to the user and stop.

Next: open `SD/pieces/review-1-dispositions.md` with the reviewer's report.
