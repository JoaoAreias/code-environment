# Execute 1: Start

The user asked to build a planned feature.

## 1. Read the block

You ran `python3 {{SPEC_DRIVEN_DIR}}/scripts/phase_start.py execute <feature>`. On a `STOP:` line, show it to the user and stop.

## 2. Check Execution Approval

Nothing is built until the user has explicitly said to execute, after a Spec Review whose Findings all have Dispositions. The block's `Spec Review:` line says where the review stands:

- **`none yet`**: tell the user that `/spec-review` comes first and that it is theirs to run. Stop. Never read another message, such as `accept all`, as a waiver of the review or as the go-ahead.
- **`pending: ...`**: list the Findings still without a Disposition, by ID. Stop.
- **`every Finding has a Disposition`**: build only when the user's own message said to execute. Agreeing to the plan, or accepting a Finding, is not that go-ahead; when you do not have it, ask for it and stop.

For fix Tasks, the go-ahead comes after the Findings or failed items they fix are decided and their fix Ticket is in `tasks.md`.

The go-ahead covers local work and local commits only. A push, a deploy or any other remote or destructive action needs its own go-ahead.

## 3. Check the plan

When `.specs/features/<feature>/tasks.md` does not exist, write no code: tell the user that the Tasks phase comes first. Otherwise run `python3 {{SPEC_DRIVEN_DIR}}/scripts/validate_tasks.py <feature>`. A non-zero exit means show its errors to the user and stop; Execute does not repair the plan on its own.

Read `spec.md`, `design.md` when it exists, and `tasks.md`. Execute builds only the Tasks written in `tasks.md`, never a plan of its own made in chat.

## 4. Read the Decisions

Every `Binding Decision:` line and every legacy decision that sets a rule for the code binds the work; open the record when a title is not enough to follow it. Execute only reads Decisions. It never writes one, and never creates a per-feature `context.md`. When a Task cannot be built without contradicting an active Decision, stop and name the Decision ID to the user.

## 5. More than eight Tasks

When `tasks.md` holds more than eight unticked Tasks, open [batch workers](../triggers/batch-workers.md) before the first Task.

Next: [`execute-2-task.md`](execute-2-task.md), then `phase_start.py task <feature>` for the first unticked Task.
