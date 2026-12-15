# Audit of `skills/domain-modeling/SKILL.md`

- **Words**: 897 · **Lines**: 83
- **What the file is for**: Says what a grilling session writes and how: keep `CONTEXT.md` current as terms settle, and write the session's Grilling Record and its `summary.md` row as the session goes.
- **Files read completely besides this one**: `skills/domain-modeling/CONTEXT-FORMAT.md`, `skills/domain-modeling/GRILLING-RECORD-FORMAT.md`, `skills/domain-modeling/agents/openai.yaml`, `skills/grilling/SKILL.md`, `skills/grill-with-docs/SKILL.md`, `skills/setup-spec-driven/domain.md`, `skills/spec-driven/references/decisions.md`, `skills/improve-codebase-architecture/SKILL.md`. Read in part (the passages that name this skill): `skills/spec-driven/references/specify.md` L1-L160, `skills/spec-driven/references/design.md` L28-L36 and L104-L116, `skills/spec-driven/references/review.md` L50-L70.

## Summary

About half the file repeats text that has a better home. The "In short" list (L75-L81) summarizes `GRILLING-RECORD-FORMAT.md`, which every caller also loads, and drops one of its steps ("bring Context up to date"). The two directory trees (L12-L37) are nearly identical to `setup-spec-driven/domain.md` and `CONTEXT-FORMAT.md`. The most important problem: L47 says `grilling` decides what is asked, and then L49-L63 give four rules about what to ask. One of them (L55, sharpen every vague term) conflicts with `grilling` L34 (challenge vagueness only where it matters). Two smaller conflicts: the file gives two different times for creating `summary.md` (L41, L80), and L73 implies Design starts its own record. The file could drop to about 310 words.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L73 | 74 | 39 | "Every grilling session writes one Grilling Record, whatever started it … no shorter kind of decision file exists." | Every grilling session (Specify, `/grill-with-docs`, an architecture review) writes one Grilling Record that holds every decision it makes; Design and reviews add to the feature's existing record. A conversation that puts no decision to the user writes no record. |
| L67 | 50 | 24 | "When a term is resolved, update `CONTEXT.md` right there. When the grill settles a relationship … Don't batch these up" | Write each term, relationship and rule (an invariant or a lifecycle) into `CONTEXT.md` the moment the grill settles it, in the format of [CONTEXT-FORMAT.md](./CONTEXT-FORMAT.md). |
| L43 | 50 | 30 | "This skill owns three formats: the glossary … How to find and read the Decisions that already bind the code you touch is not defined here" | Formats: the glossary in [CONTEXT-FORMAT.md](./CONTEXT-FORMAT.md); the Grilling Record and `summary.md` in [GRILLING-RECORD-FORMAT.md](./GRILLING-RECORD-FORMAT.md). Before the first question, run the read rule in `../spec-driven/references/decisions.md` and treat the Decisions it finds as given. |
| L63 | 35 | 18 | "When the user states how something works, check whether the code agrees. If you find a contradiction, surface it: …" | When the user states how something works, check the code; if the code disagrees, ask which is right. |
| L51 | 33 | 17 | "When the user uses a term that conflicts with the existing language in `CONTEXT.md`, call it out immediately. …" | When the user's term conflicts with `CONTEXT.md`, say so at once and ask which meaning they intend. |

One smaller passage (L55, 28 words to about 15: "Propose one precise canonical term for a vague or overloaded one ('account': Customer or User?).") would save about 13 words.

Note: L51, L55 and L63 are rules about what to ask. If they move to `grilling` (see contradiction 1), the savings move with them.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L47 vs L49-L63 | "`grilling` decides what is asked. This skill decides what is written and how." then "call it out immediately … propose a precise canonical term … use a concrete scenario … Which is right?" | `skills/grilling/SKILL.md` L22 | "This skill decides what is asked. Record each term … as `domain-modeling` says; it decides what is written and how." | Both files say that asking belongs to `grilling`, but four subsections here (Challenge, Sharpen, Test boundaries, Cross-reference) tell the agent what to ask and how to word it. The file contradicts its own split of ownership, and the two skills now hold separate, partly conflicting rules for asking (next row). | `grilling` owns asking. Move the questioning rules there, or drop them, and keep this file to writing. | high |
| L55 | "When the user uses vague or overloaded terms, propose a precise canonical term." | `skills/grilling/SKILL.md` L34 | "Challenge a vague answer only where the vagueness bears on one of these three kinds. … Do not ask about it" | This file says to challenge every vague term. `grilling` says to challenge vagueness only where it bears on the purpose, a hard-to-reverse decision or an idea for improvement, and to settle every other case as a default. You cannot follow both for a vague term that does not matter. | `grilling` L34. Limit L55 to terms that bear on the purpose (or drop it). | medium |
| L51 | "call it out immediately" | `skills/grilling/SKILL.md` L48 | "Every turn of yours contains exactly one question, and it is the last thing in the turn." | If "immediately" means in the same turn, the agent asks a second question ("Which is it?") in a turn that already has its question, or puts the question somewhere other than at the end. | `grilling` L48: raise the conflict as that turn's one question. | low |
| L41 vs L80 (same file) | L41: "create it, with its `summary.md`, when the first Grilling Record is written." L80: "add the record's row to … `summary.md` … When that creates `summary.md`, also add its legacy lines." | `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` L163 | "When you create `summary.md` (with the first record), check the repository for legacy decision sources" | The record is created at the first answer, as a draft (L77), so L41 creates `summary.md` then. L80 says `summary.md` may be created only when the row is added at shared understanding. The two lines give different times for the same step, which also changes when the legacy lines get written. | L41 and GRILLING-RECORD-FORMAT L163: create `summary.md` with the first record. Delete the "When that creates" sentence from L80. | medium |
| L73 (with L77) | "Every grilling session writes one Grilling Record, whatever started it: spec-driven's Specify or Design" | `skills/spec-driven/references/design.md` L108; `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` L13, L74 | "Every choice Design makes goes into the feature's Grilling Record, the same file Specify wrote." | Read literally, L73 plus L77 ("At the first answer, create `.specs/decisions/<slug>.md`") has Design's grill create a new record. Design and the format file say Design appends a `## Design` section to Specify's record. | `design.md` L108. Reword L73 as in the verbose table. | medium |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L75-L81 (169 w) | "Follow GRILLING-RECORD-FORMAT.md exactly. In short: … At the first answer, create … After every answer, append … When a Decision changes later" | `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` L11-L12, L106-L113, L119-L129, L159 | summary (this file says "In short"). It also drops a step: L80 leaves out "bring Context up to date" (GRF L113), and its "in Date order" leaves out the File tiebreak (GRF L159). | `GRILLING-RECORD-FORMAT.md` "When the record is written" and "Changing a Decision later". Every caller (grill-with-docs L17, specify.md L66, design.md L32) already loads it. Keep one pointer line here. |
| L12-L37 (95 w) | "Most repos have a single context: … If a `CONTEXT-MAP.md` exists at the root, the repo has multiple contexts." plus two trees | `skills/setup-spec-driven/domain.md` L13-L38 (nearly identical trees); `skills/domain-modeling/CONTEXT-FORMAT.md` L45-L73 | identical (trees) / paraphrase (single vs multi context) | `CONTEXT-FORMAT.md` "Single vs multi-context repos". Keep L39 (records live in the one root `.specs/decisions/`; `Areas` names the paths), because no other file in this skill says it. |
| L59 (83 w) | "use a concrete scenario to test a concept's boundary only when that boundary bears on the purpose … Settle any other boundary yourself" | `skills/grilling/SKILL.md` L34 (ask only what bears on the purpose or a hard-to-reverse decision; settle the rest as one-line defaults at the shared-understanding check) | paraphrase | `skills/grilling/SKILL.md` L34. It decides what is asked, and the "concrete scenario" technique fits there in one clause. |
| L69 (39 w) | "`CONTEXT.md` holds the domain model: the terms, then the Relationships between them, then the Rules. It should be totally devoid of implementation details." | `skills/domain-modeling/CONTEXT-FORMAT.md` L41, L43 | paraphrase | `CONTEXT-FORMAT.md` Rules. The reader opens it at the moment of writing (L67 points there). |
| L41 (38 w) | "Create files lazily: only when you have something to write. If no `CONTEXT.md` exists, create one when the first term is resolved." | `skills/domain-modeling/CONTEXT-FORMAT.md` L71; `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` L7, L163 | paraphrase | The format files, each for its own file. Resolve the `summary.md` timing first (contradiction 4). |
| L83 (24 w) | "A session that is not about a feature writes `Specs: none`. If it later turns into a feature, spec-driven's Specify continues the same record." | `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` L158; `skills/spec-driven/references/specify.md` L72, L127-L134; `skills/grill-with-docs/SKILL.md` L26, L33; `skills/improve-codebase-architecture/SKILL.md` L72, L79 | paraphrase | `GRILLING-RECORD-FORMAT.md` L158 for the `Specs` value. `specify.md` "Continuing a non-feature record" for the continuation. |
| L47 (13 w) | "`grilling` decides what is asked. This skill decides what is written and how." | `skills/grilling/SKILL.md` L22; `skills/grill-with-docs/SKILL.md` L19-L20; `skills/spec-driven/references/specify.md` L9-L10 | summary | `skills/grilling/SKILL.md` L22, which already states the split both ways. |

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |
| L8 (parenthetical) | 30 | "(Merely *reading* `CONTEXT.md` for vocabulary is not this skill: that's a one-line habit any skill can do. … not just consuming it.)" | It tells the agent when not to load the skill, but the agent only reads it once the skill is already loaded. The frontmatter description (L3) already does the job of choosing when to load it. The text gives no instruction about what to write. |

## Totals

- Words now: 897
- Words saved by shortening: 127
- Words that are covered elsewhere and could go from this file: 461 (replacing them needs about 35 words of pointers)
- Words that serve no purpose: 30
- Estimated words left: ~314 (897 − 127 − 461 − 30 + ~35 for pointers)
