# Audit of `skills/setup-spec-driven/domain.md`

- **Words**: 297 · **Lines**: 50
- **What the file is for**: the seed template that `setup-spec-driven` copies to `docs/agents/domain.md` in a target repo, telling agents which domain docs (`CONTEXT.md`, `CONTEXT-MAP.md`, `.specs/decisions/summary.md`) to read and how to use them.
- **Files read completely besides this one**: `skills/setup-spec-driven/SKILL.md`, `skills/spec-driven/references/decisions.md`, `skills/domain-modeling/SKILL.md`, `skills/domain-modeling/CONTEXT-FORMAT.md`

## Summary

Almost nothing here is said only here. Every rule restates what the skill that acts on it already says. The read rule is in `decisions.md`. The glossary reading and vocabulary rules are in `grilling`, `tdd`, `improve-codebase-architecture` and both reviewers. Both layout trees are in `domain-modeling`. The file says it tells "skills" how to consume domain docs (L3), but no skill or agent reads `docs/agents/domain.md`. Its only possible reader is an agent that follows the pointer in the CLAUDE.md block. There are two real conflicts. "Proceed silently" when a file is missing (L11) clashes with `decisions.md`, which says to warn when records exist but `summary.md` does not. The conflict example (L48-L50) implies carrying on, where `decisions.md` says stop. About 104 words could be cut by shortening. About 252 words (85%) repeat other files.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L13-L38 | 59 | 28 | "Single-context repo (most repos): … Multi-context repo (presence of `CONTEXT-MAP.md` at the root):" plus two directory trees | Layout: one root `CONTEXT.md`; or, when a root `CONTEXT-MAP.md` exists, one `CONTEXT.md` per context beside its code. Grilling Records always live in the root `.specs/decisions/`, indexed by `summary.md`. |
| L9 | 49 | 18 | "the index of this repo's Grilling Records. Follow the read rule in the spec-driven skill's `references/decisions.md`: it says which records to open…" | **`.specs/decisions/summary.md`**: the index of this repo's Grilling Records. Open records as the read rule in spec-driven's `references/decisions.md` says. |
| L42-L44 | 65 | 36 | "When your output names a domain concept (in a Ticket title, a refactor proposal, a hypothesis, a test name), use the term as defined…" | Name domain concepts (Ticket titles, refactor proposals, hypotheses, test names) with `CONTEXT.md`'s terms, never its `_Avoid_` synonyms. A concept missing from the glossary is either invented language (reconsider) or a real gap (note it for `domain-modeling`). |

One smaller passage, L11 (38 to 25 words: "If any of these files is missing, say nothing and do not suggest creating it; `domain-modeling` creates it when a term or Decision is settled."), would save 13 words.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L11 (with L9) | "If any of these files don't exist, **proceed silently**. Don't flag their absence" | `skills/spec-driven/references/decisions.md` L75 (and L71) | "When `.specs/decisions/` holds records but no `summary.md` at all, treat it the same way: warn, and decide from the headers." | L11 applies to every file in the list, `summary.md` included. A missing `summary.md` next to existing records would then be passed over silently, while `decisions.md` requires a warning. L9 sends the reader to `decisions.md` for "what to do when the index is broken", so the file contradicts itself as well. | `decisions.md`. Limit L11 to "missing files are not a problem", and let the read rule handle a missing index. | medium-high |
| L48-L50 | "surface it explicitly by its ID rather than silently overriding: > _Contradicts D-event-sourced-orders.2 …, but worth reopening because…_" | `skills/spec-driven/references/decisions.md` L57; `skills/improve-codebase-architecture/SKILL.md` L59 | "If your work has to contradict an active Decision, stop and surface the conflict by Decision ID." / "only surface it when the friction is real enough to warrant revisiting that Decision" | The example shows output that goes ahead and carries a note, where `decisions.md` says stop. It also says to surface every conflict, where `improve-codebase-architecture` surfaces only those with real friction. The example is copied from the architecture skill's proposal cards, where going ahead with a note is right. For work, `decisions.md` says stop. | `decisions.md` for work. `improve-codebase-architecture` keeps its own rule for proposals. | medium |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L7-L8 | "`CONTEXT.md` at the repo root, or … `CONTEXT-MAP.md` … Read each one relevant to the topic." | `skills/grilling/SKILL.md` L16; `skills/tdd/SKILL.md` L18; `skills/spec-driven/references/specify.md` L58; `skills/diagnosing-bugs/SKILL.md` L12; `skills/improve-codebase-architecture/SKILL.md` L27; `skills/domain-modeling/CONTEXT-FORMAT.md` L67-L73 | paraphrase | Each consuming skill already says it at the moment it reads; `CONTEXT-FORMAT.md` L67-L73 for the single/multi inference |
| L9 | "Follow the read rule in the spec-driven skill's `references/decisions.md`: it says which records to open…" | `skills/spec-driven/references/decisions.md` L38-L100 | summary | `skills/spec-driven/references/decisions.md` |
| L11 (second sentence) | "The `domain-modeling` skill (reached through spec-driven's Specify, …) creates them lazily when terms or Decisions actually get resolved." | `skills/domain-modeling/SKILL.md` L41; `skills/domain-modeling/CONTEXT-FORMAT.md` L71 | paraphrase | `skills/domain-modeling/SKILL.md` L41 |
| L13-L38 | the single-context and multi-context directory trees | `skills/domain-modeling/SKILL.md` L10-L39 | paraphrase (nearly identical trees) | `skills/domain-modeling/SKILL.md` |
| L42 | "use the term as defined in `CONTEXT.md`. Don't drift to synonyms the glossary explicitly avoids." | `skills/improve-codebase-architecture/SKILL.md` L57; `skills/tdd/SKILL.md` L18; `skills/grilling/SKILL.md` L16; `agents/spec-reviewer.md` L69; `agents/change-reviewer.md` L64; `skills/domain-modeling/CONTEXT-FORMAT.md` L37 | paraphrase | The consuming skills, where the name is chosen (already present); the reviewers enforce it |
| L44 | "If the concept you need isn't in the glossary yet, that's a signal… (note it for `domain-modeling`)." | `skills/improve-codebase-architecture/SKILL.md` L71 | paraphrase | `skills/improve-codebase-architecture/SKILL.md` L71 (the only place that acts on it) |
| L48-L50 | "If your output contradicts an active Decision, surface it explicitly by its ID rather than silently overriding" | `skills/spec-driven/references/decisions.md` L57; `skills/tdd/SKILL.md` L26; `skills/improve-codebase-architecture/SKILL.md` L59 (same example shape) | paraphrase | `skills/spec-driven/references/decisions.md` L57 |

## 4. Serves no purpose

None found. The nearest candidate is the whole file. Searching `skills/` and `agents/` for `docs/agents/domain.md` finds only `setup-spec-driven/SKILL.md` (L58, L85, L93), which writes the file and points to it from the CLAUDE.md/AGENTS.md block. No skill reads it, although L3 says it is for "skills". An agent that is not running a skill could still follow the CLAUDE.md pointer and read it, so a reader exists. That is why it is not listed here. Confidence that no skill reads it: high.

## Totals

- Words now: 297
- Words saved by shortening: 104
- Words that are covered elsewhere and could go from this file: 252
- Words that serve no purpose: 0
- Estimated words left: 45 (a short pointer: which domain docs exist, and that the skills' own read rules apply)
