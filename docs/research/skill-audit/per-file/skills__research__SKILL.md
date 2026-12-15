# Audit of `skills/research/SKILL.md`

- **Words**: 131 · **Lines**: 12
- **What the file is for**: Delegate a research question to a background agent that reads primary sources and writes cited findings to one Markdown file in the repo.
- **Files read completely besides this one**: `skills/research/agents/openai.yaml`. Read in part, at every passage that names research, sources or citations: `skills/spec-driven/SKILL.md` (L60-L66, L185-L215), `skills/spec-driven/references/design.md` (L30-L62, L226), `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` (L102), `skills/spec-driven/references/decisions.md` (L32), `README.md` (L242, L251). No skill or agent file names this skill; only `README.md` does.

## Summary

The file is short and nearly every word carries an instruction. No passage saves 15 words or more; two small trims would save about 10 words. The one real problem is a conflict with spec-driven's Knowledge Verification Chain: this skill excludes secondary write-ups, while the chain, which `skills/spec-driven/SKILL.md` L191 says applies "when researching", allows "reputable sources, community patterns" and prescribes a fixed source order this skill does not mention. A second, weaker conflict is about where findings go: here a separate Markdown file, in Design step 1.6 "briefly in the design doc or as inline notes". Nothing here is already covered elsewhere, and nothing serves no purpose. The file could lose about 10 words.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |

No passage saves 15 words or more. Two smaller passages would save about 10 words together: L10 "not a secondary write-up of them" (6 words) repeats what "primary sources" and "Follow every claim back to the source that owns it" already say, and L12 "match the existing convention" (4 words) repeats "where the repo already keeps such notes".

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L10 | "Investigate the question against **primary sources** (official docs, source code, specs, first-party APIs), not a secondary write-up of them." | `skills/spec-driven/SKILL.md` L191, L193-L198 | "When researching, designing, or making any technical decision, follow this chain in strict order. Never skip steps." … "Step 4: Web search → official docs, reputable sources, community patterns" | The chain claims all research, so an agent with both skills loaded gets two rules for the same activity. The chain accepts community patterns and reputable secondary sources, while this skill rejects secondary write-ups. The chain also sets a strict order (codebase, project docs, Context7, web) that this skill neither states nor follows. | This skill's rule for which sources count as evidence, because a fact must trace to its owner. The chain's Step 4 should say "primary sources" or point here. The order is the owner's decision. | medium |
| L11-L12 | "Write the findings to a single Markdown file, citing each claim's source. … Save it where the repo already keeps such notes" | `skills/spec-driven/references/design.md` L38 | "research before designing. Document findings briefly in the design doc or as inline notes." | For research done during Design, the two files name different outputs: a separate notes file, or a brief note inside `design.md`. They apply under different triggers (the user's request here, Design step 1.6 there), so they collide only when this skill is used inside Design. | Owner's decision. The Grilling Record already cites outside sources by path (`GRILLING-RECORD-FORMAT.md` L102), so a separate cited file that the record points to would fit with this skill. | low |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |

None found. Other files mention research (the chain in `skills/spec-driven/SKILL.md`, Design step 1.6) and citing sources (`GRILLING-RECORD-FORMAT.md` L102, `decisions.md` L32), but none of them gives this skill's instructions: delegate to a background agent, write one cited Markdown file, and save it where the repo keeps such notes.

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |

None found. Each line serves the purpose in the skill's description. L10-L11 cover sourcing and citation (honesty, outcome 7), L12 covers placement and "say where" (a readable trail, outcome 11), and L6 covers delegation.

## Totals

- Words now: 131
- Words saved by shortening: ~10
- Words that are covered elsewhere and could go from this file: 0
- Words that serve no purpose: 0
- Estimated words left: ~121
