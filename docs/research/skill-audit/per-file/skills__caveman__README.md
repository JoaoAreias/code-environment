# Audit of `skills/caveman/README.md`

- **Words**: 269 · **Lines**: 53
- **What the file is for**: A human-facing overview of the caveman skill (what it does, its levels, how to invoke it, an example); no agent or hook loads it.
- **Files read completely besides this one**: `skills/caveman/SKILL.md`, `README.md` (repo root). Read in part: `hooks/caveman-parse.js` (L140-L200), `hooks/caveman-stats.js` (L70-L95), `install.sh` (L55-L100).

Who reads this file: `install.sh` copies the whole `skills/caveman/` folder (L60-L61), so the file lands in `~/.claude/skills/caveman/`. Nothing references it: `SKILL.md` does not link it, and no hook, script or other skill names it (`rg -n README hooks install.sh render-adapters.js skills agents tests`). Its only reader is a person browsing the repository.

## Summary

The file is a second, shorter copy of `SKILL.md`, and the copy has drifted. Its `ultra` row (L19) allows abbreviations "(DB, auth, fn)" and "Arrows for causality". Its ultra example (L47) uses arrows. `SKILL.md` L19 and L46 ban both. A reader who learns the skill from this README learns the opposite of the rule. The "See also" link (L52) says it leads to the "Caveman README … benchmarks", but `../../README.md` is this repo's `code-environment` README, which has no benchmarks. About 241 of the 269 words restate `SKILL.md`. If the README became a short pointer to `SKILL.md` plus the invocation line, the file could lose about 240 words.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |

No passage saves 15 words or more. 1 smaller passage: L7-L11 (44 words) could become "Compresses responses to caveman-style prose: no articles, filler, pleasantries or hedging; keeps technical detail, code blocks, error strings and symbols. Savings vary by model and workload. Mode persists until changed or stopped." (~33 words), which saves ~11 words. These lines also fall inside the "covered elsewhere" ranges below.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L19 | "`ultra` \| Bare fragments. Abbreviations (DB, auth, fn). Arrows for causality." | `skills/caveman/SKILL.md` L46 (also L19) | "NO prose abbreviations (cfg/impl/req/res/fn/auth), NO arrows (X → Y) measured zero token saving under tokenizer"; L19: "never invent new abbreviations (cfg/impl/req/res/fn)… No causal arrows (→)" | The README's ultra level allows `auth`, `fn` and arrows, and `SKILL.md` forbids those exact items at ultra and at every level. | `SKILL.md`: it is the text the hooks inject (`caveman-activate.js` reads SKILL.md), and it records the reason (no token saving). | high |
| L47 | "Caveman (ultra): > Inline obj prop → new ref → re-render. `useMemo`." | `skills/caveman/SKILL.md` L54 | "ultra: \"Inline obj prop, new ref, re-render. `useMemo`.\"" | The same example appears in both files, and only this README's version uses the arrows that SKILL.md L46 bans. | `SKILL.md` | high |
| L52 | "[Caveman README](../../README.md): repo overview, install, benchmarks" | `README.md` (repo root) L1-L5 | "# code-environment … Personal Claude Code skills, agents and hooks" | The relative link resolves to this repo's README, not the upstream caveman README, and that README has no benchmarks. The link carried over from the upstream layout. | Fix the link: point it to https://github.com/JuliusBrussee/caveman (the source in `README.md` L254), or delete it. | high |
| L9-L10 | "no aggregate reduction or quality-equivalence claim is published" | `hooks/caveman-stats.js` L77-L81 | "Mean per-task savings from benchmarks/results/*.json (avg_savings: 65 … const COMPRESSION = { 'full': 0.65 };" | The README says no reduction figure is claimed. The shipped stats hook applies a fixed 65% savings figure to `full` and shows it to the user as "Savings est. from benchmarks/". The `benchmarks/` folder is not in this repo. | Decide which is true. If the 65% estimate is kept, the README sentence is wrong. If no claim stands, the hook's estimate should go. | medium |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L3 | "Talk like smart caveman. Same brain, fewer tokens." | `skills/caveman/SKILL.md` L9 | paraphrase | `skills/caveman/SKILL.md` |
| L7-L11 | "Compress model responses to caveman-style prose by dropping articles, filler, pleasantries, and hedging…" | `skills/caveman/SKILL.md` L13, L19-L21, L90 | summary | `skills/caveman/SKILL.md` |
| L13-L22 | "Six intensity levels: … `lite` \| Drop filler/hedging. Sentences stay full…" | `skills/caveman/SKILL.md` L40-L49 | summary (and wrong at L19, see section 2) | `skills/caveman/SKILL.md` |
| L24 | "Auto-clarity rule: caveman drops to normal prose for security warnings, irreversible-action confirmations…" | `skills/caveman/SKILL.md` L68-L77 | summary (it lists 4 of SKILL.md's 5 triggers and leaves out "Compression itself creates technical ambiguity") | `skills/caveman/SKILL.md` |
| L28-L34 | "/caveman # full mode (default) … stop caveman # back to normal prose" | `skills/caveman/SKILL.md` L13, L15 | summary | `skills/caveman/SKILL.md` (a one-line invocation can stay in the README for humans) |
| L38-L47 | "Question: \"Why does my React component re-render?\" … Caveman (full): > New object ref each render…" | `skills/caveman/SKILL.md` L51-L54 | identical for full; paraphrase for lite/normal; ultra differs (see section 2) | `skills/caveman/SKILL.md` |

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |

None found as a separate item. No agent loads the file and a person can read it on GitHub, so it still has a reader. Its broken link (L52) is listed under contradictions.

## Totals

- Words now: 269
- Words saved by shortening: 11 (inside the L7-L11 covered range; not subtracted twice)
- Words that are covered elsewhere and could go from this file: 241
- Words that serve no purpose: 0
- Estimated words left: 28 (headings plus a pointer to `SKILL.md`)
