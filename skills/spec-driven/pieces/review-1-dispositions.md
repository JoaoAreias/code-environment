# Review 1: After a Reviewer Returns

A reviewer has written its report: the Spec Reviewer on a plan, or the Change Reviewer on a built Change. Only the user starts a review. Never run `/spec-review` or `/code-review` yourself, never start a reviewer agent on your own, and never run a review again because the plan changed.

## 1. Show the report

Show the report's path, its opening summary sections and the table of Findings from the reviewer's reply. Do not paste the rest, and add no opinion of your own.

## 2. Ask for Dispositions

Accept shorthand: `accept all`, or `accept F1 F2, reject F3: we never store card data, grill F4`. IDs may drop the run prefix. Every Finding ends as `accept` or `reject: <reason>`.

When the user says a summary section is wrong, the reviewer misread the plan or the Change, so others can misread it too. Append that as a Finding under Communication with the next free ID, quoting the wrong sentence, what the user says is true, and the place that allows the wrong reading, marked as raised by the user. It gets a Disposition like any other.

## 3. Grill each Finding marked `grill`

One Finding per turn, by the `grilling` rules, until the user accepts or rejects it:

- Start from the Finding's evidence and its **Would change my mind** line. Re-run the queries, read the cited code, and report what you found. You probably wrote what is under review, so lead with evidence, not with the reasons for the original choice.
- **Contest** a Finding only with evidence the reviewer could have read itself: a `file:line`, a command's output. A disagreement you cannot back that way is not offered.
- **Escalate** what only the user knows: a business rule, an agreement with another team, how production is used. Mark it `ESCALATE: <what only the user knows>` and ask it as a question without arguing either side.

## 4. Record and apply, in this order

1. **The Dispositions.** In the report, edit only the `**Disposition**` lines, and add one `**Grill notes**:` line under a grilled Finding: `contest` with the evidence cited, or `escalation` with what the user answered. Never edit the reviewer's text.
2. **The Decisions.** Go through the Findings in the Grilling Records, as below.
3. **The commit.** Commit the report with the records and the `summary.md` rows that changed, and nothing else: `docs(review): record dispositions for SR2` (or `CR1`). A `--no-spec` Change Review is the exception: its report lies inside `.git/` and is not committed.

## 5. Dispositions and Decisions

The record format `domain-modeling` owns says how a Decision is rewritten in place with a `Changed` line; this is what each Finding does to the records:

- **An accepted Finding that changes an existing Decision.** Rewrite that Decision in the record that holds it, which may belong to another feature, and add `- **Changed**: <YYYY-MM-DD> by <feature> (<review> <Finding ID>): <what changed>`. The user's `accept` is the go-ahead for the Decisions the Finding names; a `Decided by: agent` Decision the user now chose becomes `Decided by: user`. Rewrite no Decision the Finding did not put in question. Example: `D-csv-export.3` chose a new Price type; after `accept SR1-F2` it chooses `Money` and ends with `- **Changed**: 2026-11-14 by csv-export (spec-review-1 SR1-F2): reuses Money`.
- **An accepted Finding that says a question was never asked.** Ask the user that question now, one per turn. Never answer it yourself and record it as `Decided by: user`.
- **An accepted Finding that adds a rule no Decision covers.** Write a new Decision under the record's `## Review` section (after `## Design`, before `## Consequences`), with the record's next free ID, citing the Finding.
- **A rejected Finding whose reason is a rule for the future.** When the user's reason would hold for any later plan ("this repository requires the real graphify in its tests"), write that rule as a new Decision under `## Review`, citing the Finding. The reviewers read it next time and do not raise the same Finding again.
- **Any other Finding leaves only its Disposition**: a rejection whose reason holds only for this plan, or an acceptance that fixes the plan or the code without changing a choice.
- **A grilled Finding** is appended to the record's Session path under its own subsection, such as `### Spec Review SR1 grill (<date>)`: the question, the options, the recommendation, the answer and the Decision IDs it touched.
- **Legacy decision sources** are never written to. An accepted Finding that changes a choice living only there becomes a new Decision under `## Review` that names the legacy entry it changes.
- **The index.** When the record's Summary, Areas, Binds or Specs changed, correct its header and its `summary.md` row. Add the report to the record's Related section.

## 6. The next step

- **A Spec Review.** Apply the accepted Findings to `spec.md`, `design.md` or `tasks.md`, and run `validate_spec.py` and `validate_tasks.py` again. A Scenario you add here follows the Scenario step's rules: read the code first, and its Given is a state the interface builds. Commit those edits on their own (`docs(spec): apply SR1 findings`), then wait for Execution Approval.
- **A Spec Review of a foreign plan.** The report and its Dispositions stay under `.specs/reviews/<plan slug>/`. Never edit the plan; list the accepted Findings for its author.
- **A Change Review.** The accepted Findings become fix Tasks in one fix Ticket for this review, as [tickets](../triggers/tickets.md) says. A fix that changes behavior changes the spec and its Scenarios first. Then wait for Execution Approval.
- **A `--no-spec` Change Review.** List the accepted Findings as a fix plan in chat; the user decides how to go on.

**Execution Approval.** Nothing is built until the user explicitly says to execute, after a Spec Review whose Findings all have Dispositions; for fixes, after the Findings they fix have Dispositions and the fix Ticket is in `tasks.md`. Accepting a Finding is not that go-ahead. When the user names the feature critical while giving it, say so in your reply: the Verifier then injects five faults instead of three. Publishing Tickets needs its own "publish tickets" and the same decided Spec Review.

## 7. A reviewer that touched more than its report

A reviewer writes only its report. When it returns, run `git status --porcelain`. When anything else changed, tell the user which paths and the commit to restore them from (the snapshot commit `prep_review.py` made for a Spec Review, `HEAD` for a Change Review), and restore nothing without their go-ahead.

Next: end the turn.
