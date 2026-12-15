# Audit of `skills/grill-with-docs/SKILL.md`

- **Words**: 455 · **Lines**: 33
- **What the file is for**: A user-invoked entry point that runs a `grilling` + `domain-modeling` session on a subject that is not a feature, leaving a Grilling Record (`Specs: none`) and an updated `CONTEXT.md`, and hands features to spec-driven's Specify.
- **Files read completely besides this one**: `skills/grilling/SKILL.md`, `skills/domain-modeling/SKILL.md`, `skills/domain-modeling/GRILLING-RECORD-FORMAT.md`, `skills/spec-driven/references/decisions.md`, `skills/spec-driven/references/specify.md`, `skills/setup-spec-driven/domain.md`, `skills/grill-with-docs/agents/openai.yaml` (also read: `skills/improve-codebase-architecture/SKILL.md` L60-L80, `README.md` L160-L180, `rg` hits in `skills/spec-driven/SKILL.md`)

## Summary

The file is short, but about 40% of it (185 of 455 words) restates what `grilling` and `domain-modeling` already say: the two bullets that summarise each skill (L19-L20), the "write it as domain-modeling says" paragraph (L24), and both points it calls "specific to this skill" (`Specs: none`, L26-L27), which `domain-modeling` L83 and `GRILLING-RECORD-FORMAT.md` L158 already state. It gives two different actions for the same trigger: at L13 it starts Specify, at L33 it only points the user to spec-driven. L9 says every session leaves a Grilling Record, but `domain-modeling` L73 says a session that only sharpens terms writes none. Shortening and removing duplicates would cut it to about 196 words.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L13 | 80 | 48 | "If the user wants a feature planned or built, this is the wrong entry point. spec-driven's Specify phase runs the same interview…" | If the user wants a feature planned or built, say in one sentence that spec-driven's Specify runs this same grill and writes the spec, and start Specify. Stay here only for a non-feature subject, or when the user wants it grilled before deciding whether it becomes a feature. |
| L9 | 57 | 35 | "A grilling session for something that is **not a feature**: a direction … The session leaves two things behind…" | For a subject that is not a feature: a direction ("should billing move to events?"), a trade-off, a naming question, a design idea not yet a request to build. It builds nothing and writes no spec. |
| L3 | 45 | 25 | "An interview, run by the grilling rules, to sharpen a plan, decision or design that is not a feature. It writes a Grilling Record…" | Grill a plan, decision or design that is not a feature, writing a Grilling Record under .specs/decisions/ and updating CONTEXT.md. For a feature, use spec-driven. |

No smaller passages (0 words).

Note on L9: the dropped sentence "The session leaves two things behind…" is also the contradiction in section 2; the outputs are stated again in L3 and in `domain-modeling`.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L13 vs L33 | L13: "Say so in one sentence and start spec-driven's Specify instead of grilling here." | `skills/grill-with-docs/SKILL.md` L33 (and `skills/improve-codebase-architecture/SKILL.md` L80) | L33: "If the user then wants what was decided built, point them to spec-driven". ICA L80: "load `spec-driven` by name and start its Specify phase from this record." | The same trigger (the user wants the thing built) gets two actions: start Specify yourself (L13, and the sibling command ICA L80) or only point the user to it (L33). A small model reads these as different behaviours. | "Start Specify" (L13, consistent with ICA L80 and `spec-driven/SKILL.md` L36 "a grill ends by handing its result to Specify"). | medium |
| L9 (also L3) | "The session leaves two things behind: a **Grilling Record** under `.specs/decisions/` and an up-to-date glossary in `CONTEXT.md`." with "a naming question" as an example subject | `skills/domain-modeling/SKILL.md` L73 | "A conversation that only sharpens glossary terms and puts no decision to the user writes no record." | A naming question, one of L9's own examples, can end with only glossary changes. L9 promises a record; `domain-modeling` forbids one in that case. | `domain-modeling` L73 (it owns what is written). Drop the sentence from L9. | medium |
| L13 (internal) | "Say so in one sentence and start spec-driven's Specify instead of grilling here. Carry on … when the user answers that they want it grilled before deciding" | `skills/grill-with-docs/SKILL.md` L13 | (same line) | The first sentence says to start Specify at once; the second assumes the user gets to answer first. It is unclear whether the agent waits for a reply before switching. | Say it, then wait one reply: start Specify unless the user asks for a grill first. | low |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L19-L20 (77 w) | "`grilling` gives the rules of the interview: what is asked and in what order, one question per turn…" / "`domain-modeling` gives what is written down and how… through the read rule" | `skills/grilling/SKILL.md` L6-L78 (whole skill); `skills/domain-modeling/SKILL.md` L43, L47 | summary | `grilling/SKILL.md` and `domain-modeling/SKILL.md`; L17's load instruction is enough here |
| L24 (46 w) | "Write the Grilling Record and keep `CONTEXT.md` current exactly as `domain-modeling` says, from the first answer to the record's row…" | `skills/domain-modeling/SKILL.md` L65-L82; `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` L106-L132 | summary | `domain-modeling` (keep at most a short pointer, merged into L17) |
| L26-L27 (29 w) | "The record's header reads `Specs: none`, because no spec links it." / "Its row in `summary.md` … reads `none` in the Specs cell." | `skills/domain-modeling/SKILL.md` L83; `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` L24, L158 | paraphrase | `GRILLING-RECORD-FORMAT.md` (the template the agent fills in when it writes the header and row) |
| L33 (19 w) | "Specify continues this same record, sets its Specs from `none` to the feature's name, and writes the spec from it." | `skills/spec-driven/references/specify.md` L71, L130-L136; `skills/domain-modeling/SKILL.md` L83 | summary | `specify.md` "Continuing a non-feature record" |
| L33 (10 w) | "It does not go on to design, plan or build." | `skills/grill-with-docs/SKILL.md` L9 ("It builds nothing and writes no spec"); `skills/grilling/SKILL.md` L78 | paraphrase | L9 of this file |
| L29 (4 w) | "Nothing else is written." | `skills/grill-with-docs/SKILL.md` L9 | paraphrase | L9 of this file |

The claim at L24, "Only two points are specific to this skill", is wrong: both points (L26-L27) are already in `domain-modeling`. `skills/improve-codebase-architecture/SKILL.md` L72 states the same `Specs: none` rule a third time.

## 4. Serves no purpose

None found. Every passage either routes features to spec-driven, loads the two skills, or states the session's output. The removable text is duplication (section 3), not purposeless.

Observation outside the four categories (low confidence): L20 sends the session to the read rule in `decisions.md`, which opens records by "the paths you are touching" or "your feature" (`decisions.md` L48-L49). A non-feature grill has neither, so which records count as binding the subject is unspecified.

## Totals

- Words now: 455
- Words saved by shortening: 74
- Words that are covered elsewhere and could go from this file: 185
- Words that serve no purpose: 0
- Estimated words left: 196
