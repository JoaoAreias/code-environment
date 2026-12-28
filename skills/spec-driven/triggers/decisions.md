# The Read Rule for Decisions

Open this when you need the Decisions that bind some paths and have no phase-start block or review context that lists them, or when the block names a Grilling Record it could not read.

A **Decision** is a choice made while planning. It lives in a **Grilling Record** under `.specs/decisions/`, indexed by `.specs/decisions/summary.md`.

## 1. Read `summary.md` and open the records that apply

`summary.md` has one row per finished record:

```
| File | Date | Summary | Status | Binds | Areas | Specs |
```

Open exactly the records whose Status is `active` and that meet one of these:

1. **They bind the project where you work**: Binds is `project`, and Areas is `*` or overlaps the paths you touch. An Area overlaps a path when one contains the other: `src/billing/` overlaps `src/billing/invoice.py`.
2. **They belong to your feature**: Specs names it. Work with no feature, such as a bug diagnosis, skips this test.

Do not open the others. A record that binds only its own feature and names another feature is not yours, even when its Areas overlap your paths.

A `draft` record is a grill still running: it has no row and its Decisions are not settled, so nobody reads it as binding. A session that resumes its own draft is the one exception.

Example: `summary.md` lists `billing-rules.md` (project, Areas `src/billing/`, active), `money.md` (project, Areas `*`, active) and `dark-mode.md` (feature, Areas `src/ui/`, Specs `dark-mode`). The folder also holds `billing-ledger.md`, a draft. Work on `src/billing/invoice.py` for feature `invoice-pdf` opens `billing-rules.md` and `money.md` only.

## 2. What the opened Decisions mean

A Decision in an opened record that binds the project is a Repo Standard: follow it. It shows its current choice; a `Changed` line under it says when and why it was rewritten. If your work has to contradict an active Decision, stop and name it by its ID. Never work around it silently.

## 3. When the index is broken

Each record's header (its `Status`, `Binds`, `Areas` and `Specs` lines) is the source of truth; `summary.md` is an index kept by hand. List the folder with `fd -t f -e md . .specs/decisions` and compare it with the table. The index is broken when a row cannot be parsed, a row names a missing file, or a record whose header says `active` has no row. A folder with records and no `summary.md` is broken too.

Then warn the user, one line per problem ("`summary.md` names `gone.md`, which does not exist"; "`billing-rules.md` is active but has no row"), apply the filter of section 1 to the headers instead, and carry on. Only a session that writes records repairs `summary.md`; a reviewer or the Verifier only reports the problem.

## 4. Legacy decision sources

Decisions recorded before Grilling Records existed stay where they are: read, never migrated, never written to again. Check each that exists, with or without `summary.md`:

| Source | Where | What to read |
| --- | --- | --- |
| Root ADRs | `docs/adr/` at the repository root | the files that touch your area |
| Per-context ADRs | a context's `docs/adr/` | the files of every context your paths fall under |
| Old decision log | `.specs/STATE.md`, section `## Decisions` | the `AD-NNN` entries that touch your area |
| Feature context | `.specs/features/<feature>/context.md` | the whole file |

`CONTEXT-MAP.md` lists the contexts when it exists. Without it, find every per-context folder with `fd -t d -p 'docs/adr$' -E .git -E node_modules -E .venv -E venv`, and read those that sit above your paths: `src/billing/docs/adr/` governs `src/billing/total.py`.

A legacy decision that sets a rule for the code is a Repo Standard too. Name a conflict with it by file name or `AD-NNN`.
