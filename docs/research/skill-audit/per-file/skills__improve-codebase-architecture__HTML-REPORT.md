# Audit of `skills/improve-codebase-architecture/HTML-REPORT.md`

- **Words**: 999 · **Lines**: 124
- **What the file is for**: the rendering spec (scaffold, card fields, diagram patterns, style and tone) for the HTML report that `improve-codebase-architecture` step 2 writes to present deepening candidates to the user.
- **Files read completely besides this one**: `skills/improve-codebase-architecture/SKILL.md` (the only file that names this one), `skills/improve-codebase-architecture/agents/openai.yaml`, `skills/codebase-design/SKILL.md` (named by this file), `skills/codebase-design/DEEPENING.md` (source of the dependency categories the badge row uses). Passages read: `skills/setup-spec-driven/domain.md` L40-L50, `skills/spec-driven/references/design.md` L70-L104, `skills/tdd/SKILL.md` L53.

## Summary

The candidate card is specified twice: here (L44-L54) and in SKILL.md L45-L53, and the two specs disagree on a field's name and form ("Benefits", explained, vs "Wins", bullets of at most 6 words). This file also adds a dependency tag that SKILL.md never asks the agent to work out. The vocabulary rule (use the `/codebase-design` terms) appears five times in this file and again in codebase-design and SKILL.md. The file bans "wrapper" for module, but its own example bullets use it (L53, L122). SKILL.md's "collapse animations" clashes with this file's "static" rule. Rewording, mostly by keeping one example where the file gives several, saves about 138 words. About 107 more are repeats. Estimated size after cleanup: about 743 words.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L115-L122 | 88 | 33 | "**Phrasings that fit the style:** … "Pricing leaks across the seam." … Don't write *"easier to maintain"* or *"cleaner code"*, because those terms aren't in the glossary" | **Example phrasing:** "Order intake module is shallow: interface nearly matches the implementation." **Wins bullets** name the gain in glossary terms (*"locality: bugs concentrate in one module"*), never *"easier to maintain"* or *"cleaner code"*. |
| L64 | 55 | 37 | "Use a Mermaid `flowchart` or `graph` when the point is "X calls Y calls Z, and look at the mess." Wrap it … so it doesn't feel parachuted in." | Use a Mermaid `flowchart` for call chains ("X calls Y calls Z") and a sequence diagram for round-trip counts. Wrap it in a Tailwind card; use classDef to colour leakage edges red and the deep module dark. |
| L3 | 55 | 38 | "The architectural review is rendered as a single self-contained HTML file … Mix the two: don't lean on Mermaid for everything, it'll start to look generic." | The review is one self-contained HTML file in the OS temp directory; Tailwind and Mermaid come from CDNs. Use Mermaid for graph-shaped diagrams and hand-built divs or inline SVG for editorial visuals (mass diagrams, cross-sections). Mix the two. |
| L81 | 49 | 33 | "Modules as `<div>`s with borders and labels. … since Mermaid won't render that with the right weight." | Modules are bordered, labelled `<div>`s; arrows are inline SVG `<line>` or `<path>` elements positioned absolutely over a relative container. Use it to draw a deep module as one thick-bordered box with greyed-out internals. |
| L124 (first three sentences) | 27 | 11 | "No hedging, no throat-clearing, no "it's worth noting that…". If a sentence could be a bullet, make it a bullet. If a bullet could be cut, cut it." | No hedging or throat-clearing. Prefer bullets; cut any bullet you can. |
| L89 | 34 | 18 | "Two rectangles per module: one for interface surface area, one for implementation. Before: interface rectangle is nearly as tall as the implementation rectangle (shallow)…" | Two rectangles per module, interface and implementation. Before: nearly equal heights (shallow). After: short interface, tall implementation (deep). |

3 smaller passages (L19-L20 CSS comment, L38 "No introduction paragraph. Straight into the candidates.", L56) would save ~15 words together.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L53, L122 vs L113 (own file) | L113: "**Never substitute:** … layer, wrapper (for module, when you mean module)." L53: "Delete 4 shallow wrappers". L122: "implementation absorbs the wrappers" | same file, L53 and L122 (also L85 "6 thin layers") | L113 bans "wrapper"/"layer" for a module | The example Wins bullets use "wrappers" to mean shallow modules, which is the usage L113 forbids. A model that copies the examples breaks the rule. | Decide whether the ban stays. If it does, fix the examples ("Delete 4 shallow modules"). If not, drop "layer, wrapper" from L113. | high |
| L53 | "**Wins**: bullets, ≤6 words each." | `skills/improve-codebase-architecture/SKILL.md` L51 | "**Benefits**: explained in terms of locality and leverage, and how tests would improve" | Same card field with two names, in two forms (≤6-word bullets vs an explanation). SKILL.md also requires the bullets to say how tests improve, which this file does not. | This file (the rendering spec). SKILL.md should only point here. | medium |
| L47 | "a tag for the dependency category (`in-process`, `local-substitutable`, `ports & adapters`, `mock`)" | `skills/improve-codebase-architecture/SKILL.md` L45-L53 | "For each candidate, render a card with: - **Files** … - **Recommendation strength**" | SKILL.md's card list has no dependency category, and its process never tells the agent to classify dependencies (DEEPENING.md L7 has that step). The two card specs differ, so a model that follows SKILL.md drops the tag. | One card spec, here. If the tag stays, step 1 of SKILL.md should say to classify dependencies per `codebase-design/DEEPENING.md`. | medium |
| L101 | "The report is otherwise static: no app code, no interactivity beyond Mermaid's own rendering." | `skills/improve-codebase-architecture/SKILL.md` L43 | "hand-built divs/SVG when you want something more editorial (mass diagrams, cross-sections, collapse animations)" | SKILL.md invites animations, but this file says the report is static. CSS animation without script is possible, so this is a tension, not a strict conflict. | This file. SKILL.md L43 should drop "collapse animations" (the static "Call-graph collapse" at L91-L93 covers it). | medium |
| L54 | "It names the Decision by ID (e.g. `D-billing-rules.3`)" | `skills/improve-codebase-architecture/SKILL.md` L59 | "A legacy decision the read rule found is treated the same way and is named by its file name or entry ID." | A legacy decision has no `D-` ID. This file gives only the ID form, so a callout for a legacy decision has no defined name. | SKILL.md's rule; this file should say "by Decision ID, or file name for a legacy decision". | low |
| L62 | "### Mermaid graph (the workhorse for dependencies / call flow)" | `skills/improve-codebase-architecture/SKILL.md` L52 | "**Before / After diagram**: side-by-side, custom-drawn" | SKILL.md asks for custom-drawn diagrams, while this file makes Mermaid the default. SKILL.md L43 also allows Mermaid, so the conflict is weak. | This file; drop "custom-drawn" from SKILL.md. | low |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L109-L113 | "the architectural nouns and verbs come straight from the `/codebase-design` skill … **Never substitute:** service, unit (for module) · API, signature (for interface) · boundary" | `skills/codebase-design/SKILL.md` L12, L14, L16, L22; `skills/improve-codebase-architecture/SKILL.md` L13, L57 | paraphrase | `skills/codebase-design/SKILL.md` L12-L22 (the glossary with its _Avoid_ lists). Keep here only what is new ("layer, wrapper"), if it stays. ~73 words could go. |
| L124 (last sentence), L42, L122 | "If a term isn't in the `/codebase-design` glossary, reach for one that is before inventing a new one." | same file, L109-L111 (rule stated at L42, L109, L111, L122, L124) | paraphrase | One line in this file's Tone section; drop the L124 sentence (~19 words). |
| L60 | "Mix them. Don't make every diagram look the same. Variety is part of the point." | same file, L3 | paraphrase | L3 (or L60, but only one of them); ~15 words could go. |
| L44-L54 | "Each candidate is one `<article>`: - **Title** … - **Decision callout**" | `skills/improve-codebase-architecture/SKILL.md` L45-L53 | paraphrase | This file. SKILL.md should keep only "render one card per candidate as HTML-REPORT.md says". |
| L52 | "**Removes**: one line. What the deepening removes, stated concretely: modules, lines, concepts or cases to handle" | `skills/improve-codebase-architecture/SKILL.md` L50 | identical | This file. |
| L54 | "one line in an amber-tinted box, shown when the candidate contradicts an active Decision … why it is worth reopening." | `skills/improve-codebase-architecture/SKILL.md` L59; `skills/setup-spec-driven/domain.md` L46-L50 | paraphrase | When to surface a conflict: SKILL.md L59. How it looks: this file. SKILL.md's example callout text duplicates this one. |
| L105 | "One larger card. Candidate name, one sentence on why, anchor link to its card." | `skills/improve-codebase-architecture/SKILL.md` L55 | paraphrase | This file. |
| L3 | "rendered as a single self-contained HTML file in the OS temp directory. Tailwind and Mermaid both come from CDNs." | `skills/improve-codebase-architecture/SKILL.md` L41, L43; same file L101, L13-L16 | paraphrase | Where the file goes: SKILL.md L41 (it has the exact path). CDN-only scripts: L101 here. Not counted in totals, because the L3 rewrite in section 1 keeps these words. |

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |
| L97 | 9 | "Serif optional for headings (`font-serif` works well with stone/slate)." | Says the agent may do something, then leaves the choice open. It gives no instruction, and the report is read once and then discarded. Medium confidence. |
| L16 | 2 | `securityLevel: "loose"` | "loose" lets Mermaid diagrams use HTML labels and click callbacks. L101 rules out interactivity, so the default ("strict") would serve. This is a needless relaxation, not just extra words. This rests on my knowledge of Mermaid, not on anything in the repo. Low confidence. |

## Totals

- Words now: 999
- Words saved by shortening: 138
- Words that are covered elsewhere and could go from this file: 107
- Words that serve no purpose: 11
- Estimated words left: 743
