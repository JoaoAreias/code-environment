# Audit of `skills/setup-spec-driven/issue-tracker-github.md`

- **Words**: 159 · **Lines**: 23
- **What the file is for**: seed template that `setup-spec-driven` copies into `docs/agents/issue-tracker.md`, giving the `gh` commands that spec-driven's "publish tickets" step (`skills/spec-driven/references/tickets.md` §3) runs.
- **Files read completely besides this one**: `skills/setup-spec-driven/SKILL.md`, `skills/spec-driven/references/tickets.md`, `skills/setup-spec-driven/issue-tracker-gitlab.md`, `skills/setup-spec-driven/issue-tracker-local.md`; also checked `gh issue view|create|edit --help` (gh 2.105.0).

## Summary

The file is short, so it is not verbose. Its problem is fit: it was written for a different (upstream) workflow and does not match its only reader. Its two "When a skill says …" sections (L16-L22) answer phrases that no skill in the repository uses. The comment and close commands (L10, L12) have no reader. The file is also missing commands that `tickets.md` needs and says this file holds: the native blocked-by link (`gh issue create --blocked-by`) and editing an issue in place when a Ticket drifts. Its read command, `gh issue view <n> --comments` (L8, L22), prints only the comments when the output is piped, which is how an agent runs it. About 56 words could go, and about 30 words of correct commands should be added.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |

No passage saves 15 words or more. One smaller passage (L14, "Infer the repo from `git remote -v`; `gh` does this automatically when run inside a clone." → "`gh` infers the repo when run inside a clone.") would save about 8 words.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L8, L22 | "**Read an issue**: `gh issue view <number> --comments`, filtering comments by `jq` and also fetching labels." / "Run `gh issue view <number> --comments`." | `gh issue view --help` (gh 2.105.0) | "When output is piped or redirected, only the comments are printed." | An agent's shell is piped, so this command returns the comments without the title and body. The Drift check in `tickets.md` L136 needs the body ("compare its current text with its issue"). `jq` filtering also only works with `--json`, which L8 does not pass. L8 and L22 also give two different read commands for the same action. | Use the tool's real behaviour. One read command: `gh issue view <number> --json number,title,body,labels,comments`. | high |
| L5-L14 (the command list) | "## Conventions … **Create an issue** … **Close**: `gh issue close <number> --comment \"...\"`" | `skills/spec-driven/references/tickets.md` L190, L194, L136 | "`docs/agents/issue-tracker.md` has the exact commands"; "the tracker's native blocking or sub-issue relationship where it has one"; "edit that issue in place" | `tickets.md` relies on this file for the blocking edge and the in-place edit. This file has neither command, although `gh` has both (`gh issue create --blocked-by <n>`, `gh issue edit <n> --title … --body-file -`). An agent following this file falls back to the `## Blocked by` text section, or invents the commands. | `tickets.md` states the need. This file should add the two commands. | medium |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L7 | "`gh issue create --title \"...\" --body \"...\"`" | `skills/spec-driven/references/tickets.md` L194 | identical | This file, which becomes `docs/agents/issue-tracker.md` and is read when the issue is created. The "Create an issue" column of the `tickets.md` table could defer to it. Nothing to remove here. |

The repeats inside this file (L18 restates L7; L22 restates L8) are counted under section 4, because those whole sections have no reader.

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |
| L16-L22 | 29 | "## When a skill says \"publish to the issue tracker\" … ## When a skill says \"fetch the relevant ticket\"" | `rg` over `skills/` and `agents/` finds neither phrase anywhere except the three tracker templates. The only consumer, `tickets.md` §3, says "publish tickets" and reads the commands directly. No skill fetches a ticket. These sections are left over from an upstream skill set. |
| L10 | 11 | "**Comment on an issue**: `gh issue comment <number> --body \"...\"`" | No step of the workflow comments on an issue (searched for "comment", "gh issue"). Medium confidence: a user could ask for it ad hoc, but then the agent does not need a template. |
| L12 | 8 | "**Close**: `gh issue close <number> --comment \"...\"`" | The workflow never closes an issue. `tickets.md` L140 says "Do not close, relabel or edit any other issue", and L86 says a shipped Ticket stays closed in `tasks.md` and does not close a tracker issue. Medium confidence. |

L11 (labels) is kept: `tickets.md` L160 allows a label "only when the user names one".

## Totals

- Words now: 159
- Words saved by shortening: 8
- Words that are covered elsewhere and could go from this file: 0
- Words that serve no purpose: 48
- Estimated words left: 103 (before adding about 30 words for the missing `--blocked-by` and `gh issue edit` commands and the corrected read command)
