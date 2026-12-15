# Audit of `skills/setup-spec-driven/issue-tracker-local.md`

- **Words**: 171 · **Lines**: 21 (22 per INVENTORY, counting the final newline)
- **What the file is for**: the seed that `setup-spec-driven` copies to `docs/agents/issue-tracker.md` when a repo tracks issues as local Markdown files under `.scratch/`; spec-driven reads that copy before publishing Tickets.
- **Files read completely besides this one**: `skills/setup-spec-driven/SKILL.md`, `skills/setup-spec-driven/issue-tracker-github.md`, `skills/setup-spec-driven/issue-tracker-gitlab.md`, `skills/spec-driven/references/tickets.md`

## Summary

The file is short and not verbose: no passage saves 15 words. Its problems are elsewhere. The two action sections (L15, L19) are keyed to trigger phrases, "publish to the issue tracker" and "fetch the relevant ticket", that no skill in the repo uses. The publishing flow is triggered by "publish tickets" (tickets.md L95). The "fetch" section and the `## Comments` convention (L13) have no reader or writer in any skill. Most of the conventions (L8-L12) are restated in tickets.md L196-L208, which is more complete: it adds "in dependency order" and the header template. One home should be chosen. About 74 words could go (29 duplicated, 45 with no purpose), leaving about 97.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |

None found. No passage saves 15 words or more without losing an instruction. Smaller passages: 0 worth listing. The only shortening is removing duplicated or purposeless lines, which sections 3 and 4 count.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L15, L19 | "## When a skill says \"publish to the issue tracker\"" … "## When a skill says \"fetch the relevant ticket\"" | `skills/spec-driven/references/tickets.md` L95-L97 (also `skills/setup-spec-driven/SKILL.md` L38, L99) | "Publish only when the user explicitly says \"publish tickets\" (or words that plainly mean it)." | The two headings use different names for the same trigger. No file under `skills/` or `agents/` uses either phrase (`rg` finds them only in the three seed files). A small model reading the copied `docs/agents/issue-tracker.md` during "publish tickets" has to work out that "publish to the issue tracker" means the same thing. Nothing at all says "fetch the relevant ticket". The phrases look inherited from an upstream ticket flow that tickets.md L160 says this workflow replaced. | tickets.md: the trigger is "publish tickets". Rename the heading to "Publishing a Ticket" (and the same in the GitHub and GitLab seeds). | medium |
| L21 vs L9 (same file) | "The user will normally pass the path or the issue number directly." | same file, L8-L9 | "numbered from `01`" … "An issue's ID is its file path from the repo root" | Every feature numbers its issues from `01` (L8), so an issue number alone matches one file per feature. It does not identify an issue. L9 correctly makes the path the ID, and L21 then accepts a bare number. | L9: the ID is the path. Drop the "or the issue number" clause (or the whole section; see section 4). | medium |
| L7 | "One feature per directory: `.scratch/<feature-slug>/`" | `skills/setup-spec-driven/SKILL.md` L44; this file L10 | "issues live as files under `.scratch/<feature>/`" / "`.specs/features/<feature>/spec.md`" | The same directory is called `<feature>` in SKILL.md and `<feature-slug>` here (and in tickets.md L196), while the Spec folder is `<feature>`. Nothing says whether the `.scratch` folder name must equal the `.specs/features/` folder name. Probably they are meant to be the same value, so this is a naming difference, not two rules. | Use `<feature>`, the Spec folder name, in all three places, so the issue folder and the Spec folder match. | low |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L8 | "Issues are one file each at `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01`, never a single combined file" | `skills/spec-driven/references/tickets.md` L196 | identical (tickets.md also adds "in dependency order") | This file, which becomes `docs/agents/issue-tracker.md`. tickets.md L190 already says that file "has the exact commands", and the user may edit it. Move "in dependency order" here and cut tickets.md's Local row to a pointer. |
| L9 | "An issue's ID is its file path from the repo root" | `skills/spec-driven/references/tickets.md` L196 (Tracker ID column) | paraphrase | This file (same reason) |
| L11 | "An issue's state is recorded as a `Status:` line near the top of its file (`open` or `closed`)" | `skills/spec-driven/references/tickets.md` L199-L206 (header template with `Status: open`) | paraphrase | This file. Move the header template from tickets.md L199-L206 here too. |
| L12 | "A `Blocked by:` line near the top lists the IDs of the issues that block it" | `skills/spec-driven/references/tickets.md` L196, L205 | paraphrase (tickets.md also gives the "None (can start immediately)" value) | This file (same reason) |
| L10 | "The Spec is not copied here: it stays at `.specs/features/<feature>/spec.md`, and each issue file links to it" | `skills/spec-driven/references/tickets.md` L158, L208 | paraphrase | tickets.md. The rule applies to every tracker, and the GitHub and GitLab seeds do not repeat it, so it belongs in the tracker-neutral rules. |
| L17 | "Create a new file under `.scratch/<feature-slug>/issues/` (creating the directories if needed)." | same file L8; `skills/spec-driven/references/tickets.md` L196 | paraphrase | L8 of this file. Keep only "creating the directories if needed" by appending it to L8. |

Words that could go from this file: L10 (18) + L17 (11) = 29. L8, L9, L11 and L12 (64 words) stay here if this file is made their home. In that case the duplicate is removed from tickets.md instead.

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |
| L19-L21 | 28 | "## When a skill says \"fetch the relevant ticket\"" … "The user will normally pass the path or the issue number directly." | No skill says "fetch the relevant ticket" or takes a ticket from the user. Work starts from a Spec, and `tasks.md` is the source of truth (tickets.md L5). The one place that reads a published issue is the drift check (tickets.md L136). It finds the issue through the `**Tracker**` path and needs no instruction to read a file. Confidence medium-high. |
| L13 | 17 | "Comments and conversation history append to the bottom of the file under a `## Comments` heading" | No skill writes comments to a tracker issue. The drift check edits the issue in place (tickets.md L136), and no skill reads a `## Comments` section. The GitHub and GitLab seeds list comment commands, but no workflow step calls them either. Confidence medium-high. |

Related, not counted: the `closed` value in L11 has no writer. No skill ever sets an issue's `Status:` to `closed`. tickets.md L86 "A shipped Ticket stays closed" is about the Ticket, not the issue file.

## Totals

- Words now: 171
- Words saved by shortening: 0
- Words that are covered elsewhere and could go from this file: 29
- Words that serve no purpose: 45
- Estimated words left: 97
