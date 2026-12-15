# Audit of `skills/setup-spec-driven/issue-tracker-gitlab.md`

- **Words**: 223 · **Lines**: 23 (INVENTORY says 24; `wc -l` gives 23)
- **What the file is for**: the seed template that `setup-spec-driven` copies to `docs/agents/issue-tracker.md` on GitLab repos, giving the `glab` commands that "publish tickets" (spec-driven `references/tickets.md`) uses.
- **Files read completely besides this one**: `skills/setup-spec-driven/SKILL.md`, `skills/setup-spec-driven/issue-tracker-github.md`, `skills/setup-spec-driven/issue-tracker-local.md`, `skills/spec-driven/references/tickets.md`

## Summary

The file is short and not wordy, but its command list does not match what its only reader does. The one reader is the publishing section of `tickets.md`. That section needs four things: create an issue, view an issue (to check drift), search for an issue by title (after a timeout), and edit an issue's title and description in place (on drift). This file gives only the first two. Its list command filters by label, but the workflow's issues carry no labels. It has no command for editing an issue, and none for a blocking link, although `tickets.md` L190 says the "exact commands" are here. In return it carries commands no skill uses (comment, close, merge requests, opening an editor), and two "When a skill says …" sections whose trigger phrases no skill uses. About 118 words (53%) serve no reader, and shortening saves about 11 more.

The `glab` flag claims (`--description -` opens an editor, `glab issue close` takes no comment) could not be checked: `glab` is not installed on this machine.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |

None that saves 15 words or more. The longest passages (L12, L13, L17-L23) are reported under section 4 instead, so their words are not counted twice.

2 smaller passages would save about 11 words together: L11 "Multiple labels can be comma-separated or by repeating the flag." becomes "Separate multiple labels with commas." (saves ~5), and L15 "Infer the repo from `git remote -v`; `glab` does this automatically when run inside a clone." becomes "`glab` infers the repo from `git remote -v` inside a clone." (saves ~6).

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L5-L13 (the whole command list) | "**Apply / remove labels**: `glab issue update <number> --label "..."`" (the only `update` usage given) | `skills/spec-driven/references/tickets.md` L190, L195, L136 | "`docs/agents/issue-tracker.md` has the exact commands" · "a native relationship where there is one" · "edit that issue in place; never close it and open a new one" | `tickets.md` says the exact commands are in the file generated from this seed. But the seed gives no command for editing an issue's title or description, which a drift update needs, and none for a native blocking link. An agent following `tickets.md` has to improvise the `glab` calls it was told it would find here. | `tickets.md`'s need. Add one line here: `glab issue update <number> --title "..." --description "..."`. Then either say that GitLab blocking edges go in the `## Blocked by` section, or give the link command. | medium |
| L9 | "**List issues**: `glab issue list -F json` with appropriate `--label` filters." | `skills/spec-driven/references/tickets.md` L138, L160 | "first look on the tracker for an issue with that Ticket's title" · "Apply a label only when the user names one." | The workflow lists issues for only one reason: to find an issue by its title after a create call ended without an answer. Its issues normally carry no labels, so a "label filter" search cannot find them. The instruction points the agent at the wrong filter. | `tickets.md`. Change L9 to a title search: `glab issue list --search "<title>" -F json`. | low (strictly a mismatch, not two rules that cannot both be followed) |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L7 | "`glab issue create --title "..." --description "..."`" | `skills/spec-driven/references/tickets.md` L195 | identical | This file, as the generated `docs/agents/issue-tracker.md`. `tickets.md` L190 already says the exact commands live there, and the agent has that file open when it publishes. The command column of the `tickets.md` table could go. Nothing should be removed from this file. |

The repeats inside this file (L23 repeats L8; L19 restates L7; L13's "`note`/`--message` in place of `comment`/`--body`" repeats L10) are all in passages reported under section 4.

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |
| L13 | 38 | "**Merge requests**: GitLab calls PRs "merge requests". Use `glab mr create`, `glab mr view`, `glab mr note`, etc.…" | The file is about issues. No skill opens a PR or MR (`implement.md` L380 forbids it without a go-ahead). The only PR reader in the repo, `agents/change-reviewer.md` L15/L32, hardcodes `gh pr view` and never reads `docs/agents/issue-tracker.md`, so it would not see this mapping. Confidence: high that nothing reads it now. If GitLab review support is wanted, it belongs in `change-reviewer.md`. |
| L12 | 29 | "**Close**: `glab issue close <number>`. `glab issue close` does not accept a closing comment, so post the explanation first…" | No skill closes tracker issues. `tickets.md` L140 says "Do not close, relabel or edit any other issue", and L136 says never to close an issue and open a new one. It is useful only if the user asks for an ad-hoc close. Confidence: medium. |
| L10 | 15 | "**Comment on an issue**: `glab issue note <number> --message "..."`. GitLab calls comments "notes"." | No skill comments on tracker issues (searched for "comment on", "issue note" and "issue comment" across `skills/` and `agents/`). Only L12, also unused, depends on it. Confidence: medium (same caveat as L12). |
| L17-L23 | 29 | "## When a skill says "publish to the issue tracker" … Create a GitLab issue. … ## When a skill says "fetch the relevant ticket"" | No file in `skills/` or `agents/` uses either phrase; only the three seed templates contain them. The workflow's trigger is "publish tickets" (`tickets.md` L97), and nothing "fetches a ticket". The content also repeats L7 and L8 word for word. Confidence: high. |
| L7 (last sentence) | 7 | "Pass `--description -` to open an editor." | An agent cannot drive an interactive editor. The issue body comes from the `tickets.md` template through a heredoc, which the same line already covers. Confidence: high. |

## Totals

- Words now: 223
- Words saved by shortening: ~11
- Words that are covered elsewhere and could go from this file: 0
- Words that serve no purpose: 118 (L10 and L12, 44 words, at medium confidence)
- Estimated words left: ~94. Fixing the gap in section 2 would add back about 20 (an edit-in-place command, a title-search list command, and one line on blocking edges).
