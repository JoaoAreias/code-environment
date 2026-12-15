# Audit of `skills/codebase-design/DESIGN-IT-TWICE.md`

- **Words**: 402 · **Lines**: 44
- **What the file is for**: a pattern for exploring alternative interfaces for a chosen deepening candidate by spawning parallel sub-agents with different design constraints, then comparing their designs and recommending one.
- **Files read completely besides this one**: `skills/codebase-design/SKILL.md`, `skills/codebase-design/DEEPENING.md`, `skills/improve-codebase-architecture/SKILL.md`, `skills/grilling/SKILL.md` (and `skills/spec-driven/references/design.md` step 5, L100-L104, plus `skills/domain-modeling/SKILL.md` L70-L82, read in part)

## Summary

The file is short, and its main problems are about meaning, not length. The recommendation rule (L44, "strongest" design, plus a hybrid) conflicts with `grilling`'s "simplest option that meets the stated need", and this pattern runs inside the grilling loop of `improve-codebase-architecture` (L75 there). Agent 4's constraint (L28) pushes ports and adapters for every cross-seam dependency, which `design.md` step 5 and `DEEPENING.md` forbid outside two cases. Agent 1 (L25) uses "interface" in the narrow sense that `SKILL.md` rejects; in the glossary's sense it is the same constraint as Agent 2. A gap outside the four categories: nothing says the chosen and rejected designs go to the user as a grill question or into the Grilling Record. The file could lose about 130 words (~32%).

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L11-L17 | 83 | 51 | "Before spawning sub-agents, write a user-facing explanation of the problem space for the chosen candidate: … The user reads and thinks while the sub-agents work in parallel." | Before spawning sub-agents, show the user the chosen candidate's problem space: the constraints any new interface must satisfy; the dependencies it relies on and their categories ([DEEPENING.md](DEEPENING.md)); and a rough code sketch that makes the constraints concrete, not a proposal. Then go straight to step 2 without waiting for a reply. |
| L23, L30 | 65 | 39 | "Prompt each sub-agent with a separate technical brief (file paths, coupling details, … Include both [SKILL.md](SKILL.md) vocabulary and CONTEXT.md vocabulary in the brief so each sub-agent names things…" | Give each sub-agent its own technical brief, separate from the step 1 text: file paths, coupling details, the dependency category ([DEEPENING.md](DEEPENING.md)), what sits behind the seam, and the vocabulary of [SKILL.md](SKILL.md) and CONTEXT.md. Give each a different design constraint: |
| L42-L44 | 65 | 43 | "Present designs sequentially so the user can absorb each one, then compare them in prose. … Be opinionated: the user wants a strong read, not a menu." | Present the designs one at a time, then compare them in prose by **depth** (leverage at the interface), **locality** (where change concentrates) and **seam placement**. Then recommend the strongest design and say why; propose a hybrid if elements of different designs combine well. (The criterion "strongest" is itself questioned in section 2.) |
| L3 | 33 | 16 | "When the user wants to explore alternative interfaces for a chosen deepening candidate, use this parallel sub-agent pattern. Based on "Design It Twice" (Ousterhout): your first idea…" | When the user wants alternative interfaces for a chosen deepening candidate, run this parallel sub-agent pattern. (See section 3: even this sentence repeats the trigger in `SKILL.md` L114.) |

Smaller passages: 2 (L34 the interface's parts restate the `SKILL.md` L16 definition; L37 is the third pointer to `DEEPENING.md` for the dependency category), saving ~8 words together.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L44 | "give your own recommendation: which design you think is strongest and why. If elements from different designs would combine well, propose a hybrid." | `skills/grilling/SKILL.md` L38 (this pattern is run inside the grilling loop: `skills/improve-codebase-architecture/SKILL.md` L65-L75) | "Your recommendation is the simplest option that meets the stated need. Recommend a more complex option only when you name the need it serves." | The two rules use different criteria for the same recommendation. "Strongest" judged by depth, locality and seam placement, plus a hybrid, can pick a richer design than the simplest one that meets the need, with no need named. | `grilling`: recommend the simplest design that meets the stated need, and use depth, locality and seam placement to compare designs. A hybrid only when it removes something. | medium |
| L28 | "Agent 4 (if applicable): "Design around ports & adapters for cross-seam dependencies."" | `skills/spec-driven/references/design.md` L102; `skills/codebase-design/DEEPENING.md` L29 | "Add an abstraction in exactly two cases: where the core would otherwise depend on an outside system … Add no abstraction anywhere else." / "Don't introduce a port unless at least two adapters are justified" | Agent 4 is told to put a port on every cross-seam dependency. "If applicable" is not defined. The seam rules allow a port only toward an outside system or volatile periphery, or where a Scenario's test must fake the dependency. | `design.md` step 5. Limit Agent 4 to dependencies in category 3 or 4 of `DEEPENING.md` and say so in place of "if applicable". | medium |
| L25-L26 | "Agent 1: "Minimize the interface: aim for 1–3 entry points max." … Agent 2: "Minimise what a caller must learn: the fewest concepts, types and rules…"" | `skills/codebase-design/SKILL.md` L16, L108 | "**Interface**: everything a caller must know to use the module correctly" / ""Interface" as the TypeScript `interface` keyword or a class's public methods: too narrow" | Agent 1 counts the interface in entry points, the narrow meaning that `SKILL.md` rejects. In the glossary's meaning, "minimize the interface" and "minimise what a caller must learn" are the same constraint, so two of the three required agents are not "radically different" (L21). | `SKILL.md`. Rename Agent 1's constraint to "fewest entry points" without calling it the interface, or merge Agents 1 and 2. | medium |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L5 | "Uses the vocabulary in [SKILL.md](SKILL.md): **module**, **interface**, **seam**, **adapter**, **leverage**." | `skills/codebase-design/SKILL.md` L10-L28 (always loaded first: this file is reached only through `SKILL.md` L114); also this file's L30 | summary | `skills/codebase-design/SKILL.md`. The instruction to pass the vocabulary to sub-agents stays at L30. |
| L3 | "When the user wants to explore alternative interfaces for a chosen deepening candidate, use this parallel sub-agent pattern." | `skills/codebase-design/SKILL.md` L114; `skills/improve-codebase-architecture/SKILL.md` L75 | paraphrase | `skills/codebase-design/SKILL.md` L114, where the reader decides whether to open this file |
| L42 | "Contrast by **depth** (leverage at the interface), **locality** (where change concentrates), and **seam placement**." | `skills/codebase-design/SKILL.md` L114 | paraphrase | this file (L42), where the comparison is done; `SKILL.md` L114 can keep it as a short summary. Nothing goes from this file. |
| L30 | "Include both [SKILL.md](SKILL.md) vocabulary and CONTEXT.md vocabulary in the brief" | `skills/improve-codebase-architecture/SKILL.md` L13, L57 | paraphrase | this file (it is specific to the sub-agent brief). Nothing goes from this file. |

## 4. Serves no purpose

None found as separate items. The rationale sentences (L3 "your first idea is unlikely to be the best", L17 "The user reads and thinks while the sub-agents work in parallel", L44 "Be opinionated: the user wants a strong read, not a menu") are already counted in section 1.

## Totals

- Words now: 402
- Words saved by shortening: 105 (97 in the table + ~8 in small passages)
- Words that are covered elsewhere and could go from this file: 26 (L5, 10 words; the 16 words left of L3 after shortening)
- Words that serve no purpose: 0
- Estimated words left: ~271
