# Audit of `skills/spec-review/SKILL.md`

- **Words**: 125 · **Lines**: 14
- **What the file is for**: the human-only `/spec-review` command: run `prep_review.py spec`, hand its Review context unchanged to the `spec-reviewer` agent, then continue in `review.md`.
- **Files read completely besides this one**: `skills/spec-review/agents/openai.yaml`, `skills/code-review/SKILL.md`, `skills/spec-driven/references/review.md`, `agents/spec-reviewer.md`, `render-adapters.js`; read in the relevant parts: `skills/spec-driven/scripts/prep_review.py` (docstring, `pick_feature`, `foreign_plan`, `feature_target`, `foreign_target`, `prep_spec`, `main`), `skills/spec-driven/references/finding-format.md` (L85-L109), and every file that names `/spec-review` (`rg -n "spec-review"` over `skills/`, `agents/`, `README.md`).

## Summary

The file is already short: there is nothing to cut beyond about 4 words, nothing is duplicated, and nothing lacks a purpose. Its problems are gaps that show up as conflicts with the files around it. (1) Step 3 does not handle a reviewer reply of `STOP: ...`. `agents/spec-reviewer.md` tells the reviewer to send that reply in three cases, and the sibling `code-review` skill handles it, so as written the main session goes on to `review.md` and tries to show a report that does not exist. (2) The `argument-hint` `[feature]` and the "spec-driven feature plan" wording leave out the foreign-plan path that `prep_review.py`, `decisions.md` and `spec-driven/SKILL.md` all advertise. A smaller gap, outside the four categories: the script can also exit 2 (usage error, for example two words after the command), and the file only covers exits 0 and 1.

## 1. Too verbose

No passage saves 15 words or more.

1 smaller passage would save 4 words together: L10 "From the repository root," is not needed, because `prep_review.py` resolves the root itself (`git rev-parse --show-toplevel`, `main`, L512-L517). Confidence: medium. The phrase is harmless and may help in a harness whose working directory is outside the repo.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L14 | "When it returns, follow `SD/references/review.md` from \"After a reviewer returns\"." | `agents/spec-reviewer.md` L12, L15, L23; `skills/spec-driven/references/review.md` L27; `skills/code-review/SKILL.md` L15 | spec-reviewer L12: "If it is missing, or it starts with `STOP:`, reply with that one line and stop." L23: "reply `STOP: fd is not installed; the read rule needs it` and stop." review.md L27: "**Show** the report path, the summary sections…" code-review L15: "if its reply starts with `STOP:`, show it and stop." | The reviewer is told to reply with a bare `STOP:` line and write no report when `fd` or graphify is missing or the context is bad. This file then sends the main session into review.md step 1, which shows a report and asks for Dispositions. There is no report to show. The sibling command handles exactly this case and this one does not. | Add the code-review rule here: "If its reply starts with `STOP:`, show it and stop. Otherwise follow…" (about 10 words). | high |
| L5, L3, L8 | `argument-hint: "[feature]"`; "Spec Review of a spec-driven feature plan." | `skills/spec-driven/scripts/prep_review.py` L13, L22-L25; `skills/spec-driven/SKILL.md` L114; `skills/spec-driven/references/decisions.md` L118; `README.md` L205 | prep_review L13: "prep_review.py spec   [feature \| path]". SKILL.md L114: "To review one without building, the human runs `/spec-review <path>`". | The command's own hint and description say it takes a feature and reviews a spec-driven plan. Three other files and the script say it also takes the path of a foreign plan, which is not spec-driven. L10 passes `<arguments>` straight through, so a path still works. But the hint shown to the human, and the description a model reads, give a narrower contract than the one the script has. | The script: change the hint to `"[feature \| plan path]"` and drop "spec-driven feature" from L3/L8 (for example "Spec Review of a plan"). | medium |

## 3. Already covered elsewhere

None found. `skills/code-review/SKILL.md` L8-L15 has the same structure, almost word for word ("show the message to the user verbatim and stop", "Add nothing: no summary, no opinion about the…"). But it is a different command, with another mode, another agent and other arguments. `render-adapters.js` L11-L15 requires each command to be self-contained, so this is not the same instruction stated twice. `review.md` L5 only names the trigger and the agent. It does not restate the procedure.

## 4. Serves no purpose

None found. The frontmatter is read by Claude Code (`disable-model-invocation`, `argument-hint`) and by `render-adapters.js` (L89-L98: `disable-model-invocation` decides whether the file becomes an opencode command, and `description` becomes that command's description). L8 defines `SD` and `<arguments>`, which L10 and L14 use. `agents/openai.yaml` is outside the audited file.

## Totals

- Words now: 125
- Words saved by shortening: 4
- Words that are covered elsewhere and could go from this file: 0
- Words that serve no purpose: 0
- Estimated words left: 121. The two fixes above would add back about 15 words.
