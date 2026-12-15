# Audit of `skills/resolving-merge-conflicts/SKILL.md`

- **Words**: 133 · **Lines**: 14 (15 in INVENTORY.md, which counts the trailing newline)
- **What the file is for**: a five-step procedure for finishing an in-progress git merge or rebase that has conflicts.
- **Files read completely besides this one**: `skills/resolving-merge-conflicts/agents/openai.yaml` (11 words, display metadata only). No skill or agent file names this skill; only `README.md` does (L243, L251), and I read that section (L227-L252). I read the passages that share its rules: `skills/spec-driven/references/decisions.md` L55-L58, `skills/spec-driven/references/implement.md` L230-L322, `skills/spec-driven/references/tasks.md` L75, `skills/spec-driven/scripts/check_commit.py` L1-L60.

## Summary

The file is already short. No passage can lose 15 words without losing an instruction. Two small trims save about 14 words in total. The real problems are gaps where it meets the rest of the workflow. Step 3 (L10) tells the agent to pick a side of an incompatible conflict itself and never abort. It never says to ask the user, or to check active Decisions, even though `decisions.md` says only the user changes a Decision. Step 5 (L14) says "commit" but gives no message rule. With the optional `commit-msg` hook from `implement.md` installed, `check_commit.py` rejects git's default `Merge branch …` header. "Stage everything" (L14) can also pull unrelated untracked files into the merge commit. Estimated size after trimming: ~119 words.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |

No passage saves 15 words or more.

There are 2 smaller passages, which together save ~14 words:
- L8 (31 → 20 words): "For each conflict, read the commit messages, PRs and issues behind both sides to learn why each change was made."
- L14 (19 → 16 words): "If rebasing, run `git rebase --continue` until it finishes."

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L14 | "Stage everything and commit." | `skills/spec-driven/references/implement.md` L315-L319; `skills/spec-driven/scripts/check_commit.py` L36-L37 | "the same check can run on every commit by wiring it as a `commit-msg` hook, so a malformed message is rejected regardless of who … drives the commit" / `TYPES = ["feat", "fix", …]`, `HEADER_RE = …(?P<type>\w+)…: (?P<desc>.+)$` | A conflicted merge is finished with `git commit` (or `git merge --continue`), and that runs the `commit-msg` hook. git's default header `Merge branch 'x' into y` does not match `HEADER_RE`, so the hook rejects the commit that L14 requires. This file says nothing about the message. The conflict only appears when the optional hook is installed. | `check_commit.py` should accept git-generated `Merge …` headers, as commitlint does by default. Otherwise this file has to name a message format. | medium |
| L10 | "Where incompatible, pick the one matching the merge's stated goal and note the trade-off. … Always resolve; never `--abort`." | `skills/spec-driven/references/decisions.md` L57 | "If your work has to contradict an active Decision, stop and surface the conflict by Decision ID. Never work around it silently. Only the user changes a Decision." | When one side of an incompatible hunk carries out an active Decision, L10 has the agent choose on its own and keep going. `decisions.md` says to stop, and leaves the choice to the user. An agent can stop without aborting, so the two can both be followed. The direct clash is L10 handing the choice to the agent. | `decisions.md`. L10 should say: when the stated goal does not settle the choice, or one side follows an active Decision, ask the user and leave the merge in progress. | low |
| L10, L12 | "note the trade-off" / "Fix anything the merge broke." | `README.md` L251 | "They started as copies and have been changed to fit this workflow: Decisions go into Grilling Records, and every route to building code leads to spec-driven." | The README lists this skill among those that were adapted to the workflow, but the file has no link to Grilling Records or spec-driven. L10 does not say where the trade-off note goes. L12 has the agent fix broken code directly. This is a README claim, not a skill instruction. Fixing what a merge broke may reasonably fall outside "building code". | The README should leave this skill out of that sentence, unless the owner wants the trade-off recorded somewhere (for example the merge commit body). | low |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L12 | "Discover the project's **automated checks** and run them, typically typecheck, then tests, then format." | `skills/spec-driven/references/tasks.md` L75 ("Discover commands from the repo. Do NOT invent commands…") | paraphrase | This file. This skill runs on its own, outside spec-driven, and the reader needs the rule at L12. Nothing should be removed. |

Words that could go from this file: 0.

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |

None found. Every step serves no bugs (1), the agreed design (3), or honesty (7). The "note the trade-off" output has no named reader or destination (see contradiction 3), but it plausibly reaches the user in the final report, so I do not count it here.

## Other observations (outside the four categories)

- L14 "Stage everything" (`git add -A`) can stage untracked scratch or secret files that have nothing to do with the merge. That works against outcome 9 (touch only what is needed). Safer wording: "Stage the resolved files".
- L12's order "typecheck, then tests, then format" puts the formatter after the tests. A formatter that rewrites files after the tests have passed means the tests ran on different code from what gets committed. A better order is format, then typecheck, then tests. Confidence: medium. This is a judgment call, not a contradiction.

## Totals

- Words now: 133
- Words saved by shortening: ~14
- Words that are covered elsewhere and could go from this file: 0
- Words that serve no purpose: 0
- Estimated words left: ~119
