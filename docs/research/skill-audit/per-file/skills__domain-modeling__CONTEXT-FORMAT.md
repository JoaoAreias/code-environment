# Audit of `skills/domain-modeling/CONTEXT-FORMAT.md`

- **Words**: 479 · **Lines**: 73
- **What the file is for**: the format of the glossary `CONTEXT.md` (terms, Relationships, Rules) and of `CONTEXT-MAP.md`, used by `domain-modeling` when it writes the glossary during a grill.
- **Files read completely besides this one**: `skills/domain-modeling/SKILL.md` (the only file that names this one), `skills/setup-spec-driven/domain.md`; read in the relevant parts: `skills/grilling/SKILL.md` (L1-L60), `skills/setup-spec-driven/SKILL.md` (L40-L110), `agents/spec-reviewer.md` and `agents/change-reviewer.md` (glossary lines), `skills/spec-driven/scripts/prep_review.py` (CONTEXT lines), `skills/codebase-design/SKILL.md` (glossary entries).

## Summary

The file is already short and mostly does its job. The main problems: (1) L67-L71 repeats the single/multi-context detection and lazy creation that `domain-modeling/SKILL.md` L25 and L41 already state, and calls itself "the skill" although it is a format reference; (2) the `CONTEXT-MAP.md` example uses events and shared types as relationships, which sits against the file's own "no implementation details" rule (low confidence: that rule is written for `CONTEXT.md` entries); (3) the file has two different things called "Rules" (the glossary section at L29 and the writing guidelines at L35), an easy confusion for a smaller model. Also a gap, not a finding: no step in any file says who creates or updates `CONTEXT-MAP.md`. The file could lose about 165 words (to ~314).

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L51-L65 | 68 | 34 | "# Context Map … Ordering emits `OrderPlaced` events; Fulfillment consumes them to start picking" | Two contexts and one relationship are enough to show the shape: "## Contexts: - [Ordering](./src/ordering/CONTEXT.md): receives and tracks customer orders - [Billing](./src/billing/CONTEXT.md): generates invoices and processes payments ## Relationships - **Ordering → Billing**: Billing invoices each **Order** that Ordering accepts" (keeps the link-plus-role list and the directed relationship, and drops the event/type wording, see section 2) |
| L39 | 48 | 20 | "Only include terms specific to this project's context. General programming concepts (timeouts, error types, utility patterns) don't belong even if…" | "**Only project-specific terms.** Leave out general programming concepts (timeouts, error types, utility patterns), even when the project uses them heavily." (the "Before adding a term, ask…" sentence restates the first) |
| L41 | 45 | 26 | "Relationships and Rules follow the terms. `## Relationships` says how the terms relate: how many, and which belongs to which…" | "**Relationships and Rules come after the terms**, one line per entry. Relationships: how many, which belongs to which. Rules: invariants and lifecycles (a term's states, in order)." |

3 smaller passages would save 26 words together: L37 (21 → 10: "Pick one word per concept; list the others under `_Avoid_`."), L40 (23 → 12: "Group terms under subheadings when they form clusters; otherwise a flat list."), L38 (17 → 13: "Define what a term is, not what it does, in one or two sentences.").

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L62-L64 | "Ordering emits `OrderPlaced` events; Fulfillment consumes them…" / "Shared types for `CustomerId` and `Money`" | `skills/domain-modeling/CONTEXT-FORMAT.md` L43; `skills/domain-modeling/SKILL.md` L69 | "No implementation details in an entry… a foreign key or a status column is not." / "It should be totally devoid of implementation details." | The only map example describes context relationships through event names and shared code types, which are implementation details; the file and SKILL.md forbid them in the glossary. The rule is written for `CONTEXT.md` entries, not the map, so this is a tension that a model copying the example can carry into `CONTEXT.md`, not a strict conflict. | The no-implementation-details rule: rewrite the map example in domain terms. | low |

No contradiction found with the reviewers (`agents/spec-reviewer.md` L69-L70, `agents/change-reviewer.md` L64 read `_Avoid_` and Relationships/Rules the same way), with `grilling` L16/L22, or with `prep_review.py` (which only protects every `CONTEXT.md` and the root `CONTEXT-MAP.md`; it does not parse the format).

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L67-L71 | "The skill infers which structure applies: If `CONTEXT-MAP.md` exists, read it… create a root `CONTEXT.md` lazily when the first term is resolved" | `skills/domain-modeling/SKILL.md` L25, L41; `skills/setup-spec-driven/domain.md` L7-L11 | paraphrase | `skills/domain-modeling/SKILL.md` (File structure section) |
| L47 | "**Single context (most repos):** One `CONTEXT.md` at the repo root." | `skills/domain-modeling/SKILL.md` L12-L23; `skills/setup-spec-driven/domain.md` L15 | paraphrase | `skills/domain-modeling/SKILL.md` (File structure section) |
| L42 | "Write an entry only when the grill settles it." | `skills/domain-modeling/SKILL.md` L67; `skills/grilling/SKILL.md` L22 | paraphrase | `skills/domain-modeling/SKILL.md` L67 (keep L42's second sentence, "Never invent a relationship or a rule to fill a section", here) |
| L43 | "No implementation details in an entry. 'An Invoice belongs to exactly one Order' is the domain; a foreign key…" | `skills/domain-modeling/SKILL.md` L69 | paraphrase | this file, L43 (it has the example and is read while writing); cut the sentence from SKILL.md L69 |
| L41 (first sentence) | "Relationships and Rules follow the terms." | this file L10-L33 (template order); `skills/domain-modeling/SKILL.md` L69 | paraphrase | this file (the template shows the order; SKILL.md L69 can drop "the terms, then the Relationships…, then the Rules") |

Words that could go from this file: L67-L71 (39) + L47 (10) + L42 first sentence (9) = 58.

## 4. Serves no purpose

None found. The `CONTEXT-MAP.md` template is read by `grilling` L16, `tdd` L23, `spec-driven/references/decisions.md` L90 and both reviewers. Note, however, that no file tells anyone to create or update `CONTEXT-MAP.md` (setup-spec-driven offers the multi-context layout but writes only `docs/agents/domain.md`), so the map template has a reader but no writer step.

## Totals

- Words now: 479
- Words saved by shortening: 107
- Words that are covered elsewhere and could go from this file: 58
- Words that serve no purpose: 0
- Estimated words left: 314
