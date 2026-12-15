# Audit of `skills/spec-driven/references/coding-principles.md`

- **Words**: 642 · **Lines**: 74
- **What the file is for**: behavioural rules for the implementer (doubts, simplicity, surgical edits, test integrity) read at Design and before each task, plus a "Writing Voice" section for every prose artifact the skill produces.
- **Files read completely besides this one**: `skills/spec-driven/SKILL.md`, `skills/spec-driven/references/implement.md`, `skills/spec-driven/references/standards.md`, `skills/spec-driven/references/validate.md`, `skills/spec-driven/references/design.md`, `skills/spec-driven/references/sub-agents.md`, `agents/change-reviewer.md`. Read in part: `skills/grilling/SKILL.md` (L20-L50), `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` (L55-L75), `skills/spec-driven/references/finding-format.md` (L1-L5, L80-L109), `skills/escrita-natural/SKILL.md` (grep hits, L29-L40), `skills/spec-driven/scripts/validate_state.py` (L55-L75).

## Summary

The file is short and mostly terse, so little is lost to wordiness; its problem is placement. The Writing Voice section (219 words, a third of the file) says it governs specs, Grilling Records and reports, but the load schedule in SKILL.md L131 brings this file in only at Design (Simplicity section only) and before each task, so Specify, the Grilling Record writer and the Verifier never read it. Two of its rules also clash with the formats that own those artifacts (Decision wording, validation report opening). Most of the coding rules restate `implement.md` step 4 and `standards.md` section 3 (Test Integrity alone is 168 words). About 330 words could go, leaving ~309.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L40-L43 | 54 | 27 | "NEVER weaken a test that proves a Scenario to make it pass … NEVER rewrite a task's Scenario-proving tests afterward" | "- NEVER weaken, delete, skip or rewrite a Scenario-proving test to make the suite or the implementation pass; NEVER bypass any failing test with the framework's skip/disable/pending mechanism" |

Smaller passages: 4 (L66, L67, L68, L12-L13), saving ~41 words together. Example for L68 (38 → 25): "**Cut filler and mechanical hedging.** Drop "it is worth noting", "as you can see", "in order to"; hedge only what you are genuinely unsure of."

Note: L40-L43 sit inside the Test Integrity block that section 3 proposes to move out of this file; if it moves, this saving is already counted there.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L62 (and L3) | "## Writing Voice (specs, Grilling Records, reports, commits, summaries)" | `skills/spec-driven/SKILL.md` L131; `references/sub-agents.md` L94-L98 | "coding-principles.md - at Design (its Simplicity section, before the first design choice) and before each task" | The section claims to govern specs and Grilling Records, but Specify never loads this file (no reference in `specify.md`, `domain-modeling`), Design reads only the Simplicity section, and the Verifier's inputs (spec, diff, tests, `validate.md`) exclude it. The rule cannot be followed for most artifacts it names. | Move the writing rules to SKILL.md "Output Behavior" (always loaded), which already carries a 3-point summary at L213. | high |
| L66 | "Validation reports and chat summaries open with PASS/FAIL and the one thing that matters" | `references/validate.md` L243-L253, L365-L367 | "# [Feature] Validation … **Date** … ## Task Completion" … "## Summary **Overall**: ✅ Ready \| ⚠️ Issues \| ❌ Not Ready" | The validation report template opens with metadata and a task table; its overall verdict is the last section. Following the template breaks L66. (The chat summary in validate.md L227 does lead with PASS/FAIL.) | Decide one; the template is what the Verifier actually reads, so either add a verdict line to its top or drop "Validation reports" from L66. | medium |
| L67 | "A Decision in a Grilling Record states what you chose: "we will", not "we might"" | `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` L67 | "**Choice**: <what was chosen, stated as a fact: "exports use a comma delimiter">" | Two different prescribed phrasings for the same field: future-tense "we will" versus a present-tense fact. | GRILLING-RECORD-FORMAT.md (it owns the format). | medium |
| L44 | "A test without a Scenario that your change touches is claimed by a back-filled Scenario or dropped." | `references/standards.md` L113-L116; `references/implement.md` L95 | "be claimed by a Scenario back-filled into the Spec … or be rewritten or removed as an Unclaimed Test" | Here the only alternative to claiming is dropping; standards.md and implement.md also allow rewriting, and implement.md requires the user to confirm a back-filled Scenario, which L44 omits. (SKILL.md L31 agrees with this file, so the drift is three-way.) | standards.md section 3 as the single statement; the others point to it. | medium |
| L3 | "Behavioral bias, not checklist." | `references/validate.md` L130-L148 | "For each changed file, verify against coding-principles.md: \| Check \| Pass? \| … ❌ Any "No"? → Fix before marking complete." | validate.md turns this file into a pass/fail checklist; this file says it is not one. | validate.md (it is how the file is used); drop the slogan. | low |
| L72 | "Writing in Portuguese: keep sentences short" | `skills/escrita-natural/SKILL.md` L35 | "Blog / content / tech writing \| … Clean, medium-length sentences with real flair in word choice" | escrita-natural applies to any Portuguese prose (its description includes reports) and asks for medium-length sentences in tech writing; this file asks for short ones. escrita-natural L40 does say plain is right for technical text, so the clash is mild. | escrita-natural, which owns Portuguese style; L72 could point to it. | low |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L37-L45 | "Scenarios are the spec - implementation and tests conform to the Scenarios in `spec.md` … STOP and confirm with the user before changing it" | `references/implement.md` L90-L98, L108-L109; `references/standards.md` L111-L120; `SKILL.md` L31 | paraphrase (L39 is near identical to implement.md L108) | `implement.md` step 4 hard constraints, with the definitions in `standards.md` section 3 |
| L47-L51 | "Transform vague tasks into verifiable goals … Every changed line must trace directly to user's request" | `references/implement.md` L17-L21 (success criteria), L59-L67 (state plan), L324-L332 (scope heuristic) | paraphrase | `implement.md` |
| L26 | "Search before you add: reuse an existing equivalent before writing a new function, class or module" | `references/standards.md` L124-L138; `references/implement.md` L69-L71; `SKILL.md` L35 | summary (points to standards.md) | `implement.md` step 3.5 / `standards.md` section 4 |
| L55-L58 | "Ask: "Would senior engineer call this overcomplicated?" If yes → simplify before proceeding." | `references/implement.md` L161-L163; `references/validate.md` L140; this file L25 | identical | `implement.md` step 6.3 |
| L70 | "Do not announce the phase. Produce the artifact; do not narrate "I will now run Specify."" | `SKILL.md` L209 | identical | `SKILL.md` L209 (always loaded) |
| L3 | "Read at Design (the Simplicity section) and before every implementation." | `SKILL.md` L131; `references/design.md` L34; `references/implement.md` L17 | identical | the callers (`SKILL.md` L131) |
| L35 | "Don't remove pre-existing dead code unless asked" | this file L33 | paraphrase | this file L33 |
| L9 | "State assumptions explicitly." | `references/implement.md` L17-L19 | paraphrase | `implement.md` L19 |
| L21-L24 | "No features beyond what was asked … No error handling for impossible scenarios" | `SKILL.md` L41 (Critical Rule 13); `references/standards.md` L41 (Speculative Generality); `references/validate.md` L134-L136 | paraphrase | this file (design.md 1.5 and implement.md point here); validate.md should cite rather than restate. Not counted as removable. |
| L10-L11 | "A doubt that bears on the purpose or is hard to reverse? Stop, name it, and ask the user." | `skills/grilling/SKILL.md` L29-L33; `agents/change-reviewer.md` L54 (cites this file) | paraphrase (grilling states the planning-time version) | this file for Execute. Not counted as removable. |
| L66-L69 | "Lead with the verdict … Decisions are definitive … Cut filler and mechanical hedging." | `SKILL.md` L213 | summary | SKILL.md (see contradiction 1); counted under no removal here, since moving the section is a structural choice for the owner. |

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |
| L64 | 17 | "The artifacts this skill produces should read like a decided engineer wrote them, not like generated boilerplate." | Framing only; the bullets after it carry every instruction. |
| L3 | 4 | "Behavioral bias, not checklist." | A slogan with no action, and validate.md uses the file as a checklist anyway. |

## Totals

- Words now: 642
- Words saved by shortening: 68 (27 of them inside L37-L45, which also appears in section 3)
- Words that are covered elsewhere and could go from this file: 271
- Words that serve no purpose: 21
- Estimated words left: ~309 (642 − 271 − 21 − 41 shortening outside the moved block)
