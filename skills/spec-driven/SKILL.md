---
name: spec-driven
description: Feature planning and implementation in four phases (Specify, Design, Tasks, Execute), with human-run Spec and Change Reviews and explicit Execution Approval. Specify grills the user one question per turn into a Grilling Record and writes EARS criteria with Gherkin Scenarios as the test contract; Design runs for Full features; Tasks slices the work into day-sized Tickets of atomic Tasks; Execute builds test-first with one Conventional Commit per Task; an independent Verifier agent checks every Scenario. A script prints each phase's facts, and Python gates check every artifact. Use when (1) planning features, (2) implementing or fixing code with verification, (3) validating an implementation against a spec. Triggers on "specify feature", "design", "tasks", "publish tickets", "implement", "validate", "verify work", "pause work", "resume work". Do NOT use for pure architecture analysis or standalone technical design documents.
---

# Spec-Driven Development

```
SPECIFY → DESIGN → TASKS → /spec-review → Execution Approval → EXECUTE → Verifier → /code-review
the grill  Full      Tickets   the user      the user's go-ahead   test-first  an agent   the user
```

Every change an agent builds, a one-line bug fix included, goes through this flow: a spec, a `tasks.md`, a Spec Review the user runs, Execution Approval, Execute and the Verifier. No other skill builds production code. A diagnosis, a prototype or a grill ends by handing its result to Specify. Never build straight from a tracker issue, a chat request or a teammate's document.

## The two scopes

The user sets the scope at the end of the Specify grill, and only the user changes it.

- **Small**: a change stated in one sentence, touching about three files. Design runs only when the change holds an architectural choice.
- **Full**: anything larger. Design runs.

Both scopes get the same spec template and gate, a `tasks.md` with Tickets, a Spec Review and Execution Approval. A plan that says Medium, Large or Complex is read as Full.

## Start every phase with the phase-start command

```sh
python3 {{SPEC_DRIVEN_DIR}}/scripts/phase_start.py <specify|design|tasks|execute> [feature] [--paths PATH ...]
```

For `specify`, pass the paths the feature will touch. The block it prints holds the phase's facts: graphify and the refreshed graph, the rule files, the glossary's Relationships and Rules, the Decisions that bind the work, the legacy decision sources, and the Piece to open. Open that Piece and follow it; each Piece names the one after it. A line that starts with `STOP:` is shown to the user, and the phase stops there.

## Rules that hold in every phase

**The Need rule.** Nothing goes beyond what was asked. Anything added to a plan or a Change (a requirement, a Scenario, a type, a parameter, a module, an abstraction, a guard, a process step, a review Finding that adds something) names the need it serves. A need is something the user stated, or something an existing acceptance criterion, Repo Standard or active Decision already requires. A need you only suspect is put to the user as a question, never added as a default. Type annotations never count as additions.

**Disagree honestly.** When a simpler approach exists, say so. When the user's approach seems wrong, say so and why. Do not agree to please.

**Execution Approval.** Nothing is built until the user explicitly says to execute, after a `/spec-review` whose Findings all have Dispositions. Agreeing to a spec, a design or a task list is provisional: it means "continue planning". Accepting a Finding is not a go-ahead either, and neither is a tool or harness message that says to continue without the user: then end your turn with the question. Execution Approval authorizes local work and local commits only: `git push`, a deploy, a production database change or any other remote or destructive action needs its own explicit go-ahead.

**Only the user runs a review.** Never run `/spec-review` or `/code-review` yourself, and never start the `spec-reviewer` or `change-reviewer` agent on your own.

**Decisions live in Grilling Records** under `.specs/decisions/`, written by the phase that makes them. Never write an ADR, an `AD-NNN` entry or a per-feature `context.md`; those are legacy decision sources, read and never written. When you need the Decisions that bind some paths and have no phase-start block, open [the read rule](triggers/decisions.md).

**Scripts decide.** A non-zero exit of a gate script means stop and fix before going on. The gates are the test runner and the scripts, not your own judgment of the work.

**The graph cache stays.** `graphify-out/` is the code graph the searches and reviewers read. Never delete it, move it or clean it, even when it is gitignored. Refresh it with `graphify update .` and nothing else.

**Plans written elsewhere are never edited.** When the input is a teammate's PRD, RFC or design document, or another tool's spec folder, open [foreign plans](triggers/foreign-plan.md).

**Tickets are published only on "publish tickets"**, after a Spec Review whose Findings all have Dispositions; publishing and Execution Approval never authorize each other. When the user says it, open [tickets](triggers/tickets.md).

**Pausing and resuming.** When the user pauses or resumes work, open [pause and resume](triggers/pause-resume.md).

## How to write

Specs, Grilling Records, reports, commit messages and summaries read like a decided engineer wrote them:

- Lead with the verdict or the one thing that matters.
- State a Decision definitively: "we will", not "we might". If it still hedges, it is not decided.
- Cut filler ("it is worth noting", "in order to") and reflexive "may" or "might" on claims you are sure of. Keep hedging for real uncertainty.
- One idea per sentence, short sentences, the plain verb ("evaluated", not "performed an evaluation of").
- Do not announce the phase or narrate the process; produce the artifact.
- Do not use the em dash as a default connector; a comma, a colon or two sentences read cleaner.
- In Portuguese, keep sentences short and avoid long chains of subordinate clauses.

None of this simplifies the content, only the prose that carries it.

Next: run the phase-start command for the phase the user asked for; the block names the Piece to open.
