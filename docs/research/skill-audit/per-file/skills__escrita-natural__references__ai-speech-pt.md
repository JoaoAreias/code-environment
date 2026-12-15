# Audit of `skills/escrita-natural/references/ai-speech-pt.md`

- **Words**: 1486 · **Lines**: 129
- **What the file is for**: the full catalog of chatbot-register tells ("AI speech") with Portuguese examples and rewrites, loaded for a thorough de-AI edit of Portuguese prose; SKILL.md Part 2 carries the compressed version.
- **Files read completely besides this one**: `skills/escrita-natural/SKILL.md`, `skills/escrita-natural/README.md`, `skills/escrita-natural/references/translationese-pt.md`

## Summary

The file is meant to be the deeper layer behind SKILL.md Part 2, but about 640 of its 1486 words restate SKILL.md, which is always loaded first: the em dash rule, the four formatting rules, the chatbot residue phrases, the authority tropes, staccato punchlines, rule of three, synonym cycling, and nearly all of "What NOT to flag" and "Signs of human writing" (SKILL.md Guardrails L145-L146). Often the example is the same one too. What the file adds is new tells (weasel words, formulaic "desafios", filler phrases, diff-anchored writing, fake-candid openers, fragmented headers, curly quotes) and extra examples for tells SKILL.md only names. One real conflict: the emoji rule here has an exception that SKILL.md lacks. With the duplicates removed and the intro shortened, the file could drop to roughly 790 words.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L3 | 48 | 23 | "Adapted for Portuguese from Wikipedia's "Signs of AI writing" (WikiProject AI Cleanup), the basis of the `humanizer` skill. The SKILL.md body groups…" | Full catalog behind SKILL.md Part 2, adapted from Wikipedia's "Signs of AI writing", with more examples. Read it for a thorough de-AI edit. |
| L5, L7 | 31 | 16 | "Two framing notes: … The rule throughout: **rewrite, don't delete.** Cover everything the original covered. If a paragraph makes three points…" | Rule throughout: **rewrite, don't delete.** The rewrite keeps every point the original made, without the slop. (L6 is listed under section 3.) |

2 smaller passages would save about 20 words together: L71 (curly quotes, 29 to ~17: "**Curly vs. straight quotes**: weak tell in PT, where typography varies; count it only alongside other tells.") and L103 (diff-anchored writing, 50 to ~42, by folding "Unless it's a changelog or migration guide" into a parenthesis).

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L69 | "**Emojis** decorating headings or bullets → remove (unless the channel and voice genuinely call for them)." | `skills/escrita-natural/SKILL.md` L122 | "**Emojis** decorating headings/bullets → remove." | Different condition for the same rule: SKILL.md says always remove; the reference allows an exception. An agent that reads only SKILL.md (the usual case) removes emojis even in a WhatsApp message where they are the human voice. | The reference's conditional version, moved into SKILL.md L122 (SKILL.md's own register table, L36, treats chat as casual). Then L69 here can go. | medium |

No other contradictions found. Checked and ruled out: the em dash rule here (L61) lists no order of preference while SKILL.md L123 gives one, which is compatible; `spec-driven/references/coding-principles.md` L71 says "Avoid the em dash as a default connector", which dropping every em dash also satisfies; SKILL.md L80 files "Vamos mergulhar…" under translationese while L99 here files it under AI speech, which is a classification difference, not conflicting instructions.

## 3. Already covered elsewhere

All "other file" entries below are `skills/escrita-natural/SKILL.md`, which every reader of this reference has already loaded.

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L113-L119 (111 w) | "A clean human writer hits several of these … **Polish ≠ AI.** … Look for **clusters**, not isolated hits." | SKILL.md L145 | paraphrase (every point is there; only the "confession" example at L119 is extra) | SKILL.md L145 (move the L119 cluster example there if wanted) |
| L121-L123, L125-L129 (82 w) | "Specific, hard-to-fabricate detail … Mixed feelings … When these are present, lean toward leaving the prose alone." | SKILL.md L146 | paraphrase (L124 "Dated, era-bound references" is the only item SKILL.md lacks) | SKILL.md L146; add the era-bound item there |
| L61 (72 w) | "**Em/en dash (travessão).** Drop it. The travessão is rare enough in everyday Portuguese that it reads as an AI tell…" | SKILL.md L123 | paraphrase (SKILL.md also gives the order of preference; the extra "mainstream outlets" note carries no instruction) | SKILL.md L123 |
| L49-L51 (59 w) | "**Elegant variation (synonym cycling).** Portuguese *does* avoid word repetition more than English, so calibrate…" | SKILL.md L105 | paraphrase, same protagonist/personagem/figura central/herói example | SKILL.md L105 |
| L45-L47 (38 w) | "**Rule of three.** Forcing triplets to look comprehensive. *O evento traz palestras, painéis e networking…*" | SKILL.md L104 | paraphrase, near-identical example ("teoria, prática e networking") | SKILL.md L104 |
| L35 (36 w) | "**AI vocabulary.** High-frequency post-2023 words that cluster: *crucial, fundamental, essencial, robusto…*" | SKILL.md L97-L99 | identical list, plus two extras (*navegar* figurative, *além disso* as default glue) | SKILL.md L99; add the two extras there |
| L75 (34 w) | "**Collaborative artifacts.** Assistant chatter pasted as content: *Ótima pergunta!, Claro!, Com certeza!, Espero que ajude!…*" | SKILL.md L114-L116 | identical phrase list and "cut entirely" | SKILL.md L115-L116 |
| L97 (32 w) | "**Persuasive authority tropes.** *A verdadeira questão é, no fundo, na realidade, o que realmente importa…*" | SKILL.md L111 | identical | SKILL.md L111 |
| L6 (28 w) | "These tells are **language-agnostic** — they show up in English and Portuguese alike." | SKILL.md L86 | paraphrase ("language-agnostic chatbot habits, rendered for Portuguese") | SKILL.md L86 |
| L93 (26 w) | "**Generic positive conclusions.** *O futuro é promissor. Tempos empolgantes estão por vir…* → end on a concrete fact, or just stop." | SKILL.md L115-L116 | identical phrases and identical fix | SKILL.md L115-L116 |
| L105 (24 w) | "**Manufactured punchlines / staccato drama.** A run of short fragments to force drama. One short sentence for emphasis is fine…" | SKILL.md L110 | identical (SKILL.md also has an example) | SKILL.md L110 |
| L65 (19 w) | "**Inline-header bullet lists.** *- **Desempenho:** o desempenho melhorou...* → fold into prose…" | SKILL.md L121 | identical | SKILL.md L121 |
| L67 (19 w) | "**Title case in headings.** Portuguese uses sentence case…" | SKILL.md L119 (and L79) | identical rule, different example; stated twice in SKILL.md already | SKILL.md L119 |
| L79 (17 w) | "**Sycophancy.** *Ótima pergunta!, Excelente ponto!, Você tem toda razão!* → drop the praise" | SKILL.md L115-L116; also this file L75 | identical; "Ótima pergunta!" appears in both L75 and L79 here | SKILL.md L115-L116 |
| L69 (16 w) | "**Emojis** decorating headings or bullets → remove…" | SKILL.md L122 | identical except the exception (see section 2) | SKILL.md L122, with the exception added |
| L63 (14 w) | "**Boldface overuse.** Mechanical bolding of phrases mid-prose. Drop it; let the sentence carry emphasis." | SKILL.md L120 | identical | SKILL.md L120 |
| L91 (12 w) | "**Excessive hedging.** *Poderia possivelmente talvez ser argumentado que...* → *É possível que...*" | SKILL.md L115-L116 | identical | SKILL.md L116 |

Not counted as removable: L13-L15, L17-L19, L21-L23, L37-L39, L41-L43, L53-L55, L77, L99, L107. Their one-line definitions repeat SKILL.md A-F, but each adds an example or extra phrases that SKILL.md lacks, which is this file's stated job.

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |

None found as standalone items. The "the basis of the `humanizer` skill" clause in L3 (no such skill in the repository) and the "(Note: mainstream outlets do use the travessão…)" aside in L61 carry no instruction, but they are already removed by the L3 shortening and the L61 duplicate above.

## Totals

- Words now: 1486
- Words saved by shortening: 60 (40 in the table, 20 in small passages)
- Words that are covered elsewhere and could go from this file: 639
- Words that serve no purpose: 0
- Estimated words left: 787
