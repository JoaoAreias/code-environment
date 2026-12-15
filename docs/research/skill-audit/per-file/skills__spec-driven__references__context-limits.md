# Audit of `skills/spec-driven/references/context-limits.md`

- **Words**: 121 · **Lines**: 32
- **What the file is for**: Sets size caps for a feature's spec.md, design.md and tasks.md, a 40k-token context target, and a "context zones" footer the agent should display above 40k.
- **Files read completely besides this one**: none in full besides the relevant sections; read `skills/spec-driven/SKILL.md` L55-L70 and L123-L160 (the only file that names this one, at L147), `skills/spec-driven/references/sub-agents.md` L84, `skills/spec-driven/references/lessons.md` L110; searched every script in `skills/spec-driven/scripts/` for any size or token check (none exists).

## Summary

The file is short, but most of it asks for something no agent can do honestly: a footer with exact per-file token counts (L17-L26). An agent has no tool that measures its own context, no script computes it, and nothing reads the footer, so the numbers would be guesses. Its own example contradicts its own table (tasks.md at 11k marked "ok" against a 10k max). The 40k target (L28-L31) repeats SKILL.md L145-L146, and the per-file caps define no action when exceeded and no script enforces them; their sum (23k tokens) plus the skill prompts loaded at Execute (~16k tokens) already reaches the 40k target. About 93 of 121 words could go; the remaining size caps fit in one sentence in SKILL.md, after which this file and its link can be deleted.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L3-L9 | 51 | 25 | "## File Size Limits … \| spec.md \| 5,000 \| 3,000 \| 4,000 \|" | "Keep spec.md under 5k tokens (~3,000 words), design.md under 8k (~4,800), tasks.md under 10k (~6,000); warn the user at 80% of each." |

No smaller passages.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L23 | "- tasks.md: 11k (ok)" | same file, L9 | "\| tasks.md \| 10,000 \| 6,000 \| 8,000 \|" | The example marks tasks.md at 11k tokens as "ok", while the table caps it at 10,000 and warns at 8,000. A model copying the example learns that over-limit is fine. | L9 (the table); drop the example with the footer (section 4). | high |
| L30 | "**Target:** <40k tokens loaded (20% of window)" | same file, L7-L9, and `skills/spec-driven/SKILL.md` L124-L139 | "tasks.md (when executing tasks)" … "design.md (when implementing from design)" | The allowed doc sizes sum to 23k tokens; Execute also loads SKILL.md (3,900 words), implement.md (5,728), standards.md (2,011) and coding-principles.md (642), ~16k tokens. Loading what SKILL.md tells it to load reaches the 40k target before any code is read. | Neither as written: either relax the target or lower the caps. A decision for the owner. | medium (arithmetic is from `wc -w` at ~0.75 words per token; exact token counts depend on the tokenizer) |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L28-L31 | "**Target:** <40k tokens loaded (20% of window) **Reserve:** 160k+ tokens for work, reasoning, outputs" | `skills/spec-driven/SKILL.md` L145-L146 | identical (Reserve), paraphrase (Target) | `skills/spec-driven/SKILL.md` L145-L146, which is always loaded |
| L19 | "Display context status in footer when >40k:" | `skills/spec-driven/SKILL.md` L147 | paraphrase | Neither: see section 4 (both should go) |

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |
| L11-L26 | 51 | "🟢 **Healthy** (<40k total): Silent … 📊 Context: 52k tokens (moderate) - tasks.md: 11k (ok)" | The zones and footer ask the agent to report exact token counts per file and in total. An agent cannot measure its own context; no script in `skills/spec-driven/scripts/` counts tokens (searched: only `graph_queries.py` tokenizes identifiers); harnesses already show context usage. The numbers would be invented, which works against honesty (outcome 7). No step, script or person reads the footer. "Suggest optimization" names no action. The "/ 200k" assumes one window size. |

Note, not counted as "no purpose": the size caps at L3-L9 have some value for simplicity and a readable trail (outcomes 6 and 11), but no instruction says what to do when a doc exceeds them (split the feature? trim?), and no validator checks them. If kept, they should say what to do.

## Totals

- Words now: 121
- Words saved by shortening: 26
- Words that are covered elsewhere and could go from this file: 16
- Words that serve no purpose: 51
- Estimated words left: 28
