# Audit of `skills/caveman/SKILL.md`

- **Words**: 980 · **Lines**: 90 (89 by `wc -l`, no trailing newline)
- **What the file is for**: An optional output style that compresses chat replies (levels lite, full, ultra and three wenyan levels) while keeping technical accuracy, and that the caveman hooks inject into every session.
- **Files read completely besides this one**: `skills/caveman/README.md`. Read in part, for the passages that name or load this file: `hooks/caveman-config.js` (L620-L736, `loadFilteredRuleset`), `hooks/caveman-mode-tracker.js` (L355-L385), `hooks/caveman-activate.js` (grep for the loader), `README.md` (L55-L66, L240-L272), `install.sh` (L88-L150 by grep), `skills/escrita-natural/SKILL.md` (L1-L60), `skills/spec-driven/references/coding-principles.md` (L55-L75), `skills/spec-driven/SKILL.md` (L200-L218).

## Summary

The file's general Rules section is written for the **full** level, but the hooks load it at every level. `hooks/caveman-config.js` filters only the intensity-table rows and the `- level:` example lines. So **lite** gets "Drop articles, fragments OK" and "Keep articles + full sentences" at the same time. The language rule ("never switch" language) conflicts with the wenyan levels. The examples break the file's own rules: they use `obj`/`ref` abbreviations and mangled verb forms. `README.md` says ultra *uses* abbreviations and arrows, which the skill forbids. The text repeats itself: the full and ultra rows restate L19, and L90 restates L13. It also carries tokenizer rationale the model does not need in order to act. About 290 words (~30%) could go.

Two constraints for any rewrite. Keep the `| **level** |` row format and the `- level: "…"` example format, because the hook filter matches them. The owner's memory note `clarity-over-compression` says they do not use caveman at any level. Whether to keep the skill at all is a decision for the owner, and this audit does not judge it.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L59-L64 | 54 | 0 | "Example "Explain database connection pooling." - lite: "Connection pooling reuses open connections…" | Delete. The React example set (L51-L57) already gives one example per level, including wenyan-lite, which this set lacks. |
| L23 | 73 | 40 | "Never ADD word to sound caveman. Compression only style never grow output. No inserted pronoun or copula…" | Never add words to sound caveman. No inserted pronoun or copula ("when not", not "when it not"). Keep correct verb forms when they cost the same ("sees", not "see"). If caveman phrasing is not shorter than plain phrasing, use plain. |
| L19 | 88 | 59 | "Drop: articles (a/an/the), filler (just/really/basically/actually/simply)… tokenizer split them same as full word: zero token saved…" | Drop: articles (a/an/the), filler (just/really/basically/actually/simply), pleasantries (sure/certainly/of course/happy to), hedging. Fragments OK. Short synonyms (big not extensive, fix not "implement a solution for"). No decorative tables/emoji. No long raw error logs unless asked; quote the shortest decisive line. Well-known acronyms OK (DB/API/HTTP). No invented abbreviations (cfg/impl/req/res/fn/auth), no causal arrows (→). Technical terms exact. Code blocks unchanged. Errors quoted exact. *(Tokenizer rationale cut; "No tool-call narration" is covered by L27.)* |
| L46 | 48 | 23 | "\| **ultra** \| Strip conjunctions when cause-then-effect stay unambiguous… NO prose abbreviations (cfg/impl/req/res/fn/auth), NO arrows…" | \| **ultra** \| Strip conjunctions when cause and effect stay unambiguous. One word when one word is enough. State each fact once. \| *(The abbreviation, arrow and "never touch code symbols" rules are already in L19 and L29, which the hook loads at every level. Move `auth` into the L19 list.)* |
| L25 | 79 | 55 | "Clarity register: mix ASD-STE100 Simplified Technical English into caveman, always. One idea per sentence…" | Clarity rules (ASD-STE100), always: one idea per sentence, 20 words max. Active voice. Present tense where true. Same term for same thing every time. Instructions imperative ("Run X", not "X should be run"). Noun clusters 3 words max. Pronoun only with one clear referent, else repeat the noun. If compression and clarity conflict, clarity wins. |
| L29 | 65 | 43 | "Preserve user's dominant language exactly reply in the language user writes, never switch regardless of example text…" | Reply in the user's language in every line, status lines included, whatever language examples or context use. Compress style, not language. Keep technical terms, code, API names, CLI commands, commit types (feat/fix/...) and exact error strings verbatim unless the user asks for translation. |

Two smaller passages would save 18 words together: L27 (the tool-call rule, 37 to 29: "After result: next call direct or final answer never announce next call" restates "no … progress note … between calls") and L33 (36 to 26: "Answer directly. No mode announcement ("caveman mode on", "Caveman:" prefix), no recap, no normal answer plus caveman duplicate. Asked which mode is on, say so plainly.").

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L19 | "Drop: articles (a/an/the)… Fragments OK." | `skills/caveman/SKILL.md` L44 | "\| **lite** \| No filler/hedging. Keep articles + full sentences." | The Rules section sits outside the table, so `loadFilteredRuleset` (`hooks/caveman-config.js` L680-L712) keeps it for every level. At lite the model is told to both drop and keep articles, and to use both fragments and full sentences. The wenyan levels inherit the same English rules. | The level row. Move "drop articles, fragments OK, short synonyms" into the full/ultra rows. Keep only level-independent rules in Rules. | high |
| L29 | "reply in the language user writes, never switch regardless of example text… Compress the style, not the language." | `skills/caveman/SKILL.md` L48, L66 | "Fully 文言文." / "Classical chars = wenyan modes only." | The wenyan levels switch the reply to classical Chinese, whatever language the user writes in. That is the switch L29 forbids "regardless". | The wenyan rows, since the user chooses them explicitly. Add "except at wenyan levels" to L29. | high |
| L19, L46 | "never invent new abbreviations (cfg/impl/req/res/fn)" / "NO prose abbreviations (cfg/impl/req/res/fn/auth)" | `skills/caveman/SKILL.md` L53-L54 | "New object ref each render." / "Inline obj prop, new ref, re-render." | The examples use the invented abbreviations `ref` and `obj`. At ultra the hook hands the model only the L54 example, next to the row that forbids it. L53 also chains with `=` ("prop = new ref = re-render"), which works like the causal arrow L19 bans. | The rule. Fix the examples ("Inline object prop, new reference, re-render."). | high |
| L23 | "Keep correct verb form when correct form cost same "sees" one token, "see" one token, so mangle buy nothing" | `skills/caveman/SKILL.md` L38, L61-L62, L86 | "Token expiry check use `<`" / "Pool reuse open DB connections." / "Verify backup exist first." | The examples, and the file's own voice ("substance stay", "fluff die"), use the mangled verb forms that L23 says to avoid. A model imitates the examples. | L23. Fix the examples to "uses", "reuses" and "exists". | high |
| L90 | "body go to other humans, so body normal English." | `skills/caveman/SKILL.md` L29 | "reply in the language user writes, never switch" | If a Portuguese-speaking user files an issue, L90 says to write it in English and L29 says to use their language. The intended meaning is probably "normal prose", not "the English language". | Neither as written. Say "normal prose". The issue's language follows the project, not caveman. | medium |
| L46 | "NO prose abbreviations (cfg/impl/req/res/fn/auth), NO arrows (X → Y)" | `skills/caveman/README.md` L19, L47 | "\| `ultra` \| Bare fragments. Abbreviations (DB, auth, fn). Arrows for causality." / "Inline obj prop → new ref → re-render." | The README describes ultra as the opposite of the skill. | SKILL.md, which the hooks load. Fix the README row and example. | high |
| L29, L31 | "Compress the style, not the language." / "'Drop articles' = article languages only." | `skills/escrita-natural/SKILL.md` L4 | "Apply whenever you write or edit Portuguese prose — … chat messages… if the deliverable is Portuguese meant to sound human, this applies" | In a Portuguese session with caveman at full, caveman says to drop articles and use fragments in chat (Portuguese is an article language). escrita-natural says chat in Portuguese must read as natural human prose. A reply cannot follow both. | An owner decision. State the precedence in one of the two files, for example "caveman lite only when writing Portuguese" or "escrita-natural does not apply to caveman chat". | medium |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L45 | "No tool-call narration, no decorative tables/emoji, no long raw error-log dumps unless asked. Standard acronyms OK; no invented abbreviations" (19 w) | `skills/caveman/SKILL.md` L19, L27 | identical | L19 (loaded at every level), with the tool-call rule at L27 |
| L90 | ""Open a defect" or "file a bug" mean the same as "open issue": body go to other humans, so body normal English." (22 w) | `skills/caveman/SKILL.md` L90 (same line, the list "issue/PR/MR/defect/ticket/bug-report text") | paraphrase | The L90 list |
| L90 | ""stop caveman" or "normal mode": revert. Level persist until changed or session end." (13 w) | `skills/caveman/SKILL.md` L13, L15 | paraphrase | L13-L15 (Persistence) |
| L79 | "Example shows FORMAT only write warning in session language, not example's." (11 w) | `skills/caveman/SKILL.md` L29 | paraphrase | L29 ("never switch regardless of example text") |
| L13 | "Keep terse on long sessions no filler drift." (8 w) | `skills/caveman/SKILL.md` L13 (same line: "every response, until user say…") | paraphrase | L13, first sentence |
| L25 | "One idea per sentence. Sentence short, target 20 words max." (with "Caveman cut filler") | `skills/spec-driven/references/coding-principles.md` L66-L72 ("One idea per sentence; short sentences."; "Cut filler and mechanical hedging.") | paraphrase | Both stay. The scopes differ: this file covers chat replies, and coding-principles covers persisted artifacts, which caveman exempts at L90. Nothing goes from this file. |
| L27 | "No preamble, plan, or progress note before or between calls." | `skills/spec-driven/SKILL.md` L209; `coding-principles.md` L70 ("Do not announce the phase.") | paraphrase (partial) | Both stay. The scopes differ: tool calls in any session here, phase announcements there. Nothing goes from this file. |
| L42-L49, L68-L77, L51-L54 | Intensity table, Auto-Clarity triggers, React example | `skills/caveman/README.md` L13-L24, L36-L47 | summary | This file, which the hooks load. The README should link here and stop restating the table (its restatement has already drifted, see section 2). Nothing goes from this file. |

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |
| L48 | 6 | "80-90% character reduction chars, not tokens." | A statistic, not an instruction. Nothing reads it. It also contradicts the README L9-L11 ("no aggregate reduction … claim is published"). Confidence: high. |
| L90 | 2 | "(/caveman-compress exempt)" | No `caveman-compress` skill exists in this repo. `README.md` L270 says only the small "skill" part of caveman is installed. The hooks have a `compress` mode (`hooks/caveman-parse.js` L256), but nothing installed sends it. Confidence: medium. |

## Totals

- Words now: 980
- Words saved by shortening: 205
- Words that are covered elsewhere and could go from this file: 73
- Words that serve no purpose: 8
- Estimated words left: 694
