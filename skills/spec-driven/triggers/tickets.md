# Tickets

Open this when a plan needs more than one Ticket, when fix Tasks are added, or when the user says "publish tickets". The `## Tickets` section of `tasks.md` is the source of truth; a tracker issue is a published copy of a Ticket.

## 1. Slicing

- **About one day each.** Split a Ticket that looks like several days; merge one that is a few minutes of work into a neighbor.
- **Vertical.** Each Ticket cuts a narrow but complete path through every layer it needs. "All the database changes" or "write the tests" is not a Ticket.
- **Demoable.** When a Ticket is done, someone can see or verify what it delivers without a later Ticket.
- **Prefactoring first.** Reshaping the code so the change becomes easy is its own earliest Ticket, and the Tickets that need it are blocked by it.
- **Backward edges.** `Blocked by` names `none` or Tickets listed earlier, so the listing order is a valid order to build and to publish in.
- Use the glossary's terms in titles and `Delivers` lines; `Delivers` is the behavior a user sees, not a list of layers.

**A wide refactor** is one mechanical change whose call sites fan across the codebase, so no vertical slice lands green. Sequence it as expand-contract Tickets: one Ticket adds the new form beside the old; migrate Tickets, each blocked by it, move the call sites over in batches; a last Ticket, blocked by every migrate Ticket, deletes the old form. Every Task still passes its gate, because the old form exists until the end.

## 2. Fix Tickets

Work found after the plan was built never goes into a finished Ticket. Each round of fixes the user decided (after a failed verification, or after a Change Review whose Findings they accepted) adds one new Ticket:

```markdown
### K4: Fix CR1
**Delivers**: fixes for CR1-F1 (null total) and CR1-F2 (wrong rounding)
**Covers**: CSV-02.S1, CSV-04.S2
**Blocked by**: K2
**Tasks**: T9, T10
```

- Append it at the end of `## Tickets` with the next free `K` number. Other Tickets keep their numbers, Tasks and Tracker IDs.
- `Blocked by` names the Tickets it repairs; `Covers` names the Scenarios it repairs.
- Each fix Task is appended to the Task Breakdown in the usual shape, with a `**Fixes**` field naming what it fixes (`CR1-F1`, or the failed item), and is listed in the fix Ticket. A fix Task that adds a Scenario comes first, so the gates of the Tasks after it find that Scenario proven.

## 3. Publishing

Publishing writes outside the repository, where the team sees it, so it follows four rules.

**Only on "publish tickets".** Publish only when the user says so, never on your own, never as part of another phase, and never offered at a phase's end. Publishing and Execution Approval are independent: neither authorizes the other.

**Rule 1: a decided Spec Review first.** Look in `.specs/features/<feature>/`. With no `spec-review-<n>.md`, refuse: create nothing, and say that the user runs `/spec-review` first and decides its Findings. When the latest report has a Finding whose `**Disposition**` line is missing, empty or pending, refuse and list each one by ID ("SR1-F3 is still pending"). Never publish part of the Tickets, and never record a Disposition for the user.

**Before the first issue.** Read `docs/agents/issue-tracker.md` for the tracker and its commands; when it is missing, ask the user to run `/setup-spec-driven`, and do not guess. Run `python3 {{SPEC_DRIVEN_DIR}}/scripts/validate_tasks.py <feature>` and publish nothing from a plan that fails it. A Ticket with a `**Tracker**` line is published; tell the user which Tickets you are about to create.

**Rule 2: blockers first, the ID written back at once.** For each unpublished Ticket, in listing order, one at a time: create its issue, then immediately write `**Tracker**: <issue ID>` under its `**Tasks**` line and save `tasks.md`, then move on. When the run ends, commit `tasks.md` (and a local tracker's files) locally, for example `docs(tasks): record tracker IDs for <feature>`. Do not push.

**Rule 3: never twice.** A Ticket with a Tracker ID is skipped, however often the user says "publish tickets". When a published Ticket's text has changed since its issue was made, list the drift to the user, and edit that issue in place only on their go-ahead. When a create call ended without a clear answer, look for an issue with the Ticket's title before creating again. Touch no issue this workflow did not create.

**Rule 4: stop at the first failure.** Create nothing more, keep the IDs already written, and report which Tickets were published with their IDs and which failed with the tracker's error. The next "publish tickets" resumes at the first unpublished Ticket.

**What an issue says.** The title is the Ticket's ID and title (`K2: Export orders as CSV`). The body describes behavior, not files, and carries no label that invites an agent to pick it up unless the user names one:

```markdown
## What it delivers

<the Ticket's Delivers line>

## Spec

Ticket K<n> of feature `<feature>`: [spec.md](<path or link>)

This Ticket is built through the spec-driven workflow from the linked Spec. It is here so the team can follow the work; it is not a standalone work order.

## Covers

- <criterion or Scenario ID>: <one line>

## Blocked by

- <the issue ID of each blocking Ticket, or "None (can start immediately)">
```

| Tracker | Create | Tracker ID | Blocking edges |
| --- | --- | --- | --- |
| GitHub | `gh issue create --title ... --body ...` | `#41` | a native relationship where there is one, else `## Blocked by` |
| GitLab | `glab issue create --title ... --description ...` | `#41` | the same |
| Local Markdown | one file per Ticket, `.scratch/<feature>/issues/<NN>-<slug>.md`, numbered from `01`, starting with `# <NN>: <title>`, `Status: open` and `Blocked by:` lines | the file's path | the `Blocked by:` line |
| Other | the workflow in `docs/agents/issue-tracker.md` | what the tracker returns | its native link, else `## Blocked by` |

The spec is never copied into the tracker; the issue links to it.
