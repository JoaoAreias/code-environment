# Audit of `skills/code-review/SKILL.md`

- **Words**: 213 · **Lines**: 16
- **What the file is for**: The human-only `/code-review` trigger: check that SonarQube MCP is there, run `prep_review.py change`, pass its Review context verbatim to the `change-reviewer` agent, then hand over to `review.md` "After a reviewer returns".
- **Files read completely besides this one**: `agents/change-reviewer.md`, `skills/spec-driven/references/review.md`, `skills/spec-driven/scripts/prep_review.py`, `skills/spec-review/SKILL.md`. Also read: `render-adapters.js` L1-L120 (how this file becomes an opencode command), `skills/spec-driven/references/finding-format.md` L60-L100, and every passage that names `/code-review` in `skills/spec-driven/SKILL.md`, `references/implement.md`, `references/validate.md`, `references/tasks.md`, `references/tickets.md`, `references/lessons.md`, `README.md` and `CONTEXT.md` (found with `rg -n "code-review"`). I did not read those larger files end to end; every passage I found that names this command agrees with it (the human runs it, the agent never does).

## Summary

The file is already lean: a 213-word dispatcher with no passage that can lose 15 words without dropping an instruction, and nothing without a purpose. Its main problem sits on the hand-off. Line 15 sends every run, `--no-spec` included, into `review.md` "After a reviewer returns", whose step 6 commits the report. `prep_review.py` writes a `--no-spec` report inside `.git/`, so that commit cannot happen. The SonarQube precondition (L10) is also stated in `agents/change-reviewer.md` L13, with a different stop message. The description promises "after the Verifier passed" and "against its Spec" while the argument hint offers `--unverified` and `--no-spec`. Two gaps sit outside the four categories, listed at the end. The file could lose about 13 words.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |

None found. No passage saves 15 words or more.

1 smaller passage would save ~13 words: L10 (49 words) could read `1. **SonarQube check.** If no tool name contains `sonar` (such as `search_sonar_issues_in_projects`; it may be listed as deferred), tell the user "SonarQube MCP is not configured or not connected; fix it, then re-run /code-review", and stop.` (36 words).

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L15 | "Otherwise follow `SD/references/review.md` from \"After a reviewer returns\"." | `skills/spec-driven/references/review.md` L39, against `skills/spec-driven/scripts/prep_review.py` L455-L458 | review.md: "**Commit** the report together with the Grilling Records and the `summary.md` rows that step 5 changed". prep_review.py: `rdir = os.path.join(must_git(root, "rev-parse", "--absolute-git-dir"), "spec-driven", "reviews", branch)` | With `--no-spec`, the script writes the report under `.git/spec-driven/reviews/<branch>/`. Git cannot track a file inside `.git/`. So step 6 of the procedure L15 sends every run to cannot be done. review.md L48 does handle `--no-spec`, but only for step 8. | The script: keeping no-spec reports out of history looks deliberate. review.md step 6 (or this file's L15) should say that a `--no-spec` run records Dispositions in the report and skips the commit. | medium (confirmed by reading the code; I did not run a `--no-spec` review) |
| L3 vs L5 (this file) | "Change Review of committed work against its spec-driven Spec, after the Verifier passed." | same file L5 | `argument-hint: "[feature] [--base REF] [--no-spec] [--unverified] [--sonar-project KEY]"` | The description gives two conditions: a Spec exists and the Verifier passed. The flags lift both: `--no-spec` (no Spec) and `--unverified` (no PASS `validation.md`; prep_review.py L437-L441). opencode shows this description as the command's description (render-adapters.js L96-L98). | The argument hint, which matches the script. The description could say "normally after the Verifier passed". | low (the description reads as the usual case, not as a rule) |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L10 | "Look for SonarQube MCP tools among the tools available to you: names containing `sonar`, such as `search_sonar_issues_in_projects`. … If there are none, … stop." | `agents/change-reviewer.md` L13 ("If no SonarQube MCP tools are available to you (tool names containing `sonar`, such as `search_sonar_issues_in_projects`), reply `STOP: SonarQube MCP is not available`") | paraphrase (with a different stop message) | This file, L10. It runs before `prep_review.py`, which refreshes graphify and writes `.git/info/exclude` and the report folder, so it fails fast. The agent's copy is a backstop for a dispatch that skips this skill, and its description already forbids such a dispatch. Its first sentence could go; its rule "Use read tools only; never change an issue's or hotspot's status" stays. Confidence medium: in Claude Code the agent inherits the session's MCP tools (render-adapters.js L31 disallows only Edit, NotebookEdit and Agent). I did not check opencode or omp. |
| L8, L11-L12, L14 | "`SD` = `{{SPEC_DRIVEN_DIR}}`. `<arguments>` = whatever the user typed…"; "Exit 1 (`STOP: ...`): show the message to the user verbatim and stop."; "Delegate to the `change-reviewer` subagent with the Review context, verbatim, as its whole prompt. Add nothing" | `skills/spec-review/SKILL.md` L8, L11-L13; `prep_review.py` L7-L9 (docstring: "a \"Review context\" block that the trigger pastes, verbatim, into the reviewer's prompt") | identical (spec-review) / summary (script docstring) | Both command files keep their own copy. `render-adapters.js` L13-L15 requires a command body to be self-contained, so neither copy can be replaced by a pointer. Nothing goes from this file. |

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |

None found.

## Outside the four categories (for the owner)

- **Exit code 2 is not handled.** L12-L13 cover exit 1 and exit 0 only. `prep_review.py` L31 documents "2 usage error", which argparse raises, for example on an unknown flag or a mistyped `--sonar-project`. The file gives no instruction for that case. A small model might go on and delegate an empty context. Adding "Any other exit: show the output and stop" would close the gap. Confidence high.
- **Name collision with Claude Code's built-in `/code-review`.** This session lists a built-in `code-review` skill with a different purpose ("Review the current diff … for correctness bugs … at the effort level given"). This file installs to `~/.claude/skills/code-review`. I could not confirm which one runs when the user types `/code-review`. If the built-in wins, this Change Review is unreachable in Claude Code. The owner should check. Confidence: the collision is certain, its effect is unknown.

## Totals

- Words now: 213
- Words saved by shortening: ~13
- Words that are covered elsewhere and could go from this file: 0
- Words that serve no purpose: 0
- Estimated words left: ~200
