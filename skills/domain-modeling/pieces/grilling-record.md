# The Grilling Record

A Grilling Record is the complete account of one grilling session. A reader who was not there must see what was asked, what was offered, what was rejected and why. A record shorter than its session is wrong; the Spec Reviewer raises a Finding against a thin one.

## The file and its IDs

- `.specs/decisions/<slug>.md`, the slug being 2 to 4 lowercase hyphenated words (`csv-export`), normally the feature's name. A slug another session took gets a different one; leave that file alone.
- Every Decision has the ID `D-<slug>.k`, counting from 1 through the whole file: the grill's Decisions, then Design's, then the reviews'. IDs are never reused or renumbered.

## When it is written

1. **The first answer** creates the file: the header with `Status: draft`, the Context so far with the glossary pass, and the first question's block, with the Decision it settles (at least Choice, Binds and Decided by). A heading filled later holds `_(written when the grill closes)_`.
2. **Every later answer** is appended, with the Decision it settles and its `Glossary` line, before the next question is shown. A `Glossary` line that is not `no change` is written into `CONTEXT.md` in the same step.
3. **A draft** is an unfinished session. Any session that finds its own subject's draft (for a feature, one whose `Specs` names it) continues it, takes every answer there as given, and starts no second record.
4. **Shared understanding** finishes it: every Decision complete, Context current, Consequences and Related written, `Status: active`, a row in `summary.md`.

A record is `draft` or `active`, and is never deleted.

## The template

Every section is required in a finished record. `## Design` and `## Review` are added when those phases make Decisions.

````md
# <slug> · <what the session was about>

- **Date**: <YYYY-MM-DD> (add `to <YYYY-MM-DD>` when it ran over several days)
- **Started from**: <the skill or command, the harness, the branch>
- **Specs**: <the features whose spec links this record, or `none`>
- **Binds**: <`project` when any Decision binds the project, else `feature`>
- **Areas**: <the code paths the Decisions govern, or `*`>
- **Status**: <`draft` | `active`>

## Context

**Purpose**: <the purpose the grill settled, in one line>

<The problem in the user's terms. What the repository showed, one bullet per fact with `file:line`. Constraints and earlier Decisions by ID. Outside sources used, by path with commit or date, or "none".>

<The glossary pass: the table from the first message, or "no glossary".>

**Risks**

<The risk list, when the session ran a risk check: one line per risk with its case, `no case`, or `settled by D-<slug>.N`.>

## Session path

### Q1 · <the question as asked>
- **Options**: (a) <option>. (b) <option>.
- **Recommended**: (a). <the reasoning given>
- **Answer**: <the answer in the user's terms; never an option the user did not pick: what you chose yourself is a default, `Decided by: agent`>. → D-<slug>.1
- **Glossary**: <wrote "the term, relationship or rule, quoted" | no change>

### Shared-understanding check
- <the defaults listed, which the user corrected, and the confirmation>

## Decisions

### D-<slug>.1 · <short title>
- **Choice**: <what was chosen, stated as a fact>
- **Reason**: <why this option won>
- **Trade-off**: <what is given up>
- **Binds**: <project | feature> · **Decided by**: <user | agent>

## Consequences

- <what changes, and what is off-limits from now on>

## Related

- Spec, review reports, the `CONTEXT.md` entries added or changed, and the other records and legacy sources this one builds on or changes, or "none".
````

## Completeness

- **Every question, every option.** Rejected options stay listed. A question asked again after every option was rejected gets a second block, "(second round)".
- **"You decide" is an answer.** Its Decision is `Decided by: agent`, as is a default the user left standing after "decide the rest"; a default the user overrode is `Decided by: user`.
- **One choice per Decision**, with all five fields. A Trade-off is never blank: when nothing is given up, write "none" and say why.
- **Binds** is `project` when a future feature has to follow the Decision or knowingly change it.
- **Context** states the purpose and cites its evidence. Consequences and Related are never left empty. Write full sentences a newcomer can follow.

## Changing a Decision

This is the one rule on who changes a Decision. The agent may change a Decision marked `Decided by: agent`, in Design or while applying an accepted Finding: it rewrites the Decision in place, adds a `Changed` line, and names the change in its summary to the user. A Decision marked `Decided by: user` changes only when the user says so; accepting a Finding that names it is the user saying so.

- **Rewrite in place.** Rewrite the Choice, and the Reason and Trade-off where they changed, in the record that holds the Decision, even when it belongs to another feature, and end it with `- **Changed**: <YYYY-MM-DD> by <feature> (<source, such as Design or spec-review-1 SR1-F2>): <what changed>`. A second change adds a second line. The changing feature's record mentions it in its Session path and Related, and adds no Decision for it.
- **No replacement markers.** A Decision has no status, and no newer Decision overrides an older one. One that stops applying is rewritten to say so and why.
- **Legacy sources are never edited.** A departure from an ADR, an `AD-NNN` entry or a `context.md` line is a new Decision in the current record that names the entry it departs from.
- **The Session path is never rewritten.** A later grill appends its own subsection, such as `### Design (<date>)` or `### Spec Review SR1 grill (<date>)`.

## `summary.md`

The index every reader opens first; when a row and a record's header disagree, the row is corrected.

````md
# Decisions

One row per finished Grilling Record, sorted by Date, then File. Read this first, then open the `active` records that either bind the project with Areas overlapping the paths you touch (or Areas `*`) or name your feature in Specs. Each record's header is the source of truth; if a row looks wrong, read the headers in this folder instead.

| File | Date | Summary | Status | Binds | Areas | Specs |
| --- | --- | --- | --- | --- | --- | --- |
| [csv-export.md](csv-export.md) | 2026-04-17 | Orders are exported as a downloaded CSV file, never emailed. | active | feature | `src/export/` | `csv-export` |

## Legacy decision sources

- `docs/adr/` holds decisions recorded before Grilling Records existed. Check them as well; they are never written to again.
````

- One row per `active` record, inserted in Date-then-File order. Summary says what was decided; the last four columns repeat the header. Update the row when they change.
- When `summary.md` is created, add one legacy line for each source that exists (the root `docs/adr/`, each context's `docs/adr/`, a `## Decisions` section in `.specs/STATE.md`), or `none`.

Next: ask the next question and end the turn.
