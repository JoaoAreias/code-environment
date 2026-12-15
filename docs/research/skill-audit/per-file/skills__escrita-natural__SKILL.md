# Audit of `skills/escrita-natural/SKILL.md`

- **Words**: 2473 · **Lines**: 158
- **What the file is for**: Make any Portuguese prose the agent writes, edits or translates sound like a native Brazilian wrote it, free of translationese and chatbot register (stated purpose in the description, L4).
- **Files read completely besides this one**: `skills/escrita-natural/references/translationese-pt.md`, `skills/escrita-natural/references/ai-speech-pt.md`, `skills/escrita-natural/README.md`, `skills/caveman/SKILL.md` (L1-L80), `skills/spec-driven/references/coding-principles.md` (Writing Voice section, L55-L74). No file outside `skills/escrita-natural/` names this skill (`rg -i "escrita-natural|escrita natural"` over `skills/` and `agents/`).

## Summary

The file is a style skill, mostly well targeted. Its biggest problem is a register conflict it creates itself: L35 files "tech writing" under an energetic, opinionated journalism register, while L40 and L143 say technical text should be neutral, plain or literal. The worked example (L156) is also written in the spoken register that L35 forbids for content. Many passages carry rationale and attribution a model does not need (the opening L9-L14, the core move L16-L27, the travessão rule L123). The body repeats the description's definitions and its own tests, title-case rule and Interferência examples. Roughly 546 words (22%) could go, leaving about 1,927. Small bug: L73 attaches "never *correntemente*" to "actually" instead of "currently".

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L16-L27 | 166 | 97 | "The single most important idea here, from the Interpretive Theory of Translation (ESIT). When you write Portuguese, do **not** translate…" | "## The core move: deverbalize, then reformulate. Do not translate a sentence you already formed in English. 1. **Deverbalize:** keep only the meaning, the intent and the effect you want on the reader; let the source wording go. 2. **Reformulate from zero:** write what a Brazilian, writing from scratch for this audience, would say. Aim for equivalence of effect, not of words, and never drift from the meaning. Test any doubtful sentence: read it aloud (sounds like film dubbing → rewrite), and ask whether a native with no English in front of them would write it unprompted." |
| L123 | 63 | 27 | "**Travessão / em dash (—):** drop it. It's rare enough in everyday Portuguese that it reads as an AI tell…" | "**Travessão (—):** replace each with a comma, period, colon or parentheses (in that order of preference), or restructure. Exception: dialogue in fiction (*— Vamos? — perguntou ela.*)." |
| L35 | 77 | 46 | "Polished but energetic, the register of mainstream Brazilian tech journalism (think TecMundo/Voxel)…" | "Polished and energetic, like mainstream Brazilian tech journalism (TecMundo/Voxel): clean medium-length sentences, vivid word choice (*começa quente*, *uma enxurrada de novidades*), light reader address, the odd rhetorical aside (*Quem diria, não?*), English tech/game terms as-is, a point of view. No text-message syntax (*tava, te salva, modinha*)." (See contradiction 1: the row label also needs fixing.) |
| L14 | 51 | 22 | "For an LLM, both are the default pull. The model reasons in an English-dominant space (→ translationese)…" | "Both are an LLM's default pull. The method below prevents translationese; the audit at the end catches what is left of either." |
| L86 | 29 | 3 | "These are language-agnostic chatbot habits, rendered for Portuguese. The fuller catalog (adapted from Wikipedia's…" | "Fuller catalog: `references/ai-speech-pt.md`." |
| L40 | 60 | 36 | "**Voiceless is its own tell.** Removing AI-isms is only half the job; flat, opinion-free, even-cadence prose…" | "**Voiceless is its own tell.** In content and opinion pieces, let a real perspective and varied rhythm show. In academic, technical, legal or reference text, neutral and plain is correct: no fake opinions or first person." |
| L145 | 54 | 30 | "**Isolated patterns aren't proof.** Polish ≠ AI: many people write clean, edited prose. One *No entanto*…" | "**Isolated patterns aren't proof.** Polished prose, mixed casual-formal register, one *No entanto*, one formal word, a salutation or a single short emphatic sentence is not a tell. Look for clusters." |
| L46 | 51 | 29 | "The five recurring tells. Feel them, don't just match them — each has a *why*…" | "The five recurring tells. Generalize from each tell's *why*, not only its examples. Full tables and the false-cognate dictionary: `references/translationese-pt.md`; read it for depth or a thorough edit." |
| L141 | 52 | 30 | "**Keep consagrated loanwords in tech and professional contexts.** *deploy, commit, branch…*" | "**Keep established tech loanwords** (*deploy, commit, branch, merge, build, pipeline, design, feature, bug, review, deadline*); *implantação* or *ramo* is unnatural. Context decides: Git *push* stays *push*, a door is **empurrar**." |
| L29-L31 | 35 (L31) | 15 | "Translationese and AI speech both pull toward stiff, over-correct, statistically-average prose. Resist in two directions at once…" | "Write in the register the context calls for, without sanding it down to something voiceless." |
| L74 | 67 | 50 | "**Calqued connectors — a density problem, not banned words.** *Além disso, No entanto…* are legitimate; the tell is…" | "**Connector density, not banned words:** *Além disso, No entanto, Por outro lado, Em suma, Vale ressaltar que* are fine; opening paragraph after paragraph with them is the tell. Cut most, vary the rest, let coordination carry the logic. Literal idioms: *no final do dia*, *em uma base diária* → **diariamente**." |
| L139 | 16 | 0 | "Naturalness is the target, not slang density, not hypercorrection, and not paranoia about every stylistic choice." | (delete: the bullets below state each of these) |

4 smaller passages would save about 42 words together: L114 "The dead giveaway that assistant text got pasted as content." (10), L54 "(This is also where text starts to smell 'AI-generated.')" (~9), L59 "How a bold brand ends up sounding like a government memo." (~11), and the framing lines of the worked example, L150 and L158 (18 words, ~12 saved).

Separate clarity bug, no word saving: L73 reads "*atualmente* is fine for 'currently' but 'actually' → **na verdade** (never *correntemente*)". The "never *correntemente*" belongs to "currently", as the reference has it (translationese-pt.md L78). As written it pairs "actually" with the wrong trap word. Write: "'actually' → **na verdade** (✗ *atualmente*); 'currently' → *atualmente* (✗ *correntemente*)".

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L35 | "Blog / content / tech writing \| Polished but energetic… real flair in word choice… Have a point of view" | same file, L40 and L143 | L40: "for academic, technical, legal, or reference text, neutral and plain *is* the correct human voice"; L143: "For technical specs, legal text, code, API docs… a closer rendering is the right call" | "Tech writing" is put in the flair-and-opinion row, but "technical text" is told to be neutral and plain. A model writing a README, docs page or technical report in Portuguese gets two opposite registers. The row means tech *journalism* (TecMundo/Voxel), but the label does not say so. | L40/L143 for technical documentation. Rename the L35 row "Blog / content / tech journalism" | high |
| L156 | "Chegou o novo recurso de colaboração. Agora dá pra trabalhar junto… Testa lá." | same file, L35 | "write it as engaging journalism, not as loose spoken text (avoid *tava, te salva, modinha* and other text-message syntax)" | The only worked example is a feature-launch announcement, which is content/marketing, and it is written in the spoken, text-message register (*dá pra*, *Testa lá*) that L35 forbids for content. Small models copy worked examples. | L35. Either name the channel in the example (for example a Slack announcement) or rewrite the "After" in the journalism register | medium |
| L77 | "keep passive only when the agent is genuinely unknown" | `skills/escrita-natural/references/translationese-pt.md` L111 | "Keep the agentless passive only when the agent is genuinely unknown or irrelevant (*o prédio foi construído em 1950*)" | The condition differs. Followed literally, the SKILL would rewrite natural passives with an irrelevant agent, such as the reference's own example. | The reference's "unknown or irrelevant" | medium |
| L35, L33-L38 (register table) | "Clean, medium-length sentences with real flair in word choice… Have a point of view" | `skills/spec-driven/references/coding-principles.md` L69, L72 | "**One idea per sentence; short sentences.**"; "**Writing in Portuguese:** keep sentences short… Plain and direct beats formal." | This skill's description covers "reports". When a spec-driven artifact (spec, Grilling Record, validation report) is written in Portuguese, both files apply. Escrita-natural has no row for engineering artifacts. The nearest one ("tech writing") asks for medium-length sentences, flair and a point of view, while coding-principles asks for short, plain, decided sentences. | coding-principles for workflow artifacts. Escrita-natural could add a row or a line saying engineering artifacts follow the plain register | medium |
| description L4 ("chat messages") with L110 | "Apply whenever you write or edit Portuguese prose — … chat messages"; L110: "a run of short fragments to manufacture drama… a stack of them is engineered" | `skills/caveman/SKILL.md` L13, L19, L31 | "Default style for this whole session, every response"; "Drop: articles… Fragments OK."; "'Drop articles' = article languages only" | With caveman active and the user writing in Portuguese, every reply is Portuguese prose. Caveman wants article-dropping fragments; escrita-natural's test "would a Brazilian write this unprompted?" and its staccato rule reject them. Neither file says which wins. It is unclear whether "chat messages" means the agent's own replies or messages drafted for the user. | Escrita-natural for deliverables, caveman for the agent's own replies, if both stay. Clarify "chat messages" in L4 | low |

Checked and not a contradiction: L123 (drop every travessão) against coding-principles L71 ("Avoid the em dash as a default connector"). Dropping all of them satisfies both.

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L9-L12 | "**Translationese** — the text reads as *translated*… **AI speech** — the text reads as *written by a chatbot*…" | same file, L4 (description) | paraphrase | L4. The description is always loaded and already defines both terms with their tells (82 words could go) |
| L132-L133 | "**"Would a Brazilian write this unprompted?"** (translationese) and **"Does this sound like a person or like a chatbot?"**… re-read aloud once more" | same file, L23-L25 | paraphrase | L23-L25 states the tests. The audit step should point to them: "2. Run the two tests above and name the tells you still see. 3. Fix those." (~28 words could go) |
| L64-L67 | "*Eu finalmente realizei…* → *Finalmente percebi…* / *Foi dito que…* / *Ele levantou a sua mão.* / *Eu acho que eu vou sair.*" | same file, L73, L75-L77 (quick sweep); `references/translationese-pt.md` L54, L56, L59, L60 (identical rows) | identical (examples) | The quick sweep (L72-L80) for the rules, the reference table for examples. Keep one example in L64 (~40 of 50 words could go) |
| L79 | "**English title-case** in headings → Portuguese sentence case." | same file, L119; `references/ai-speech-pt.md` L67 | identical | L119 (formatting cluster) (9 words could go) |
| L35 (part) | "English tech/game terms kept as-is" | same file, L141 | paraphrase | L141 (~5 words could go) |
| L73 | "**False cognates**… *realizar* → **perceber/notar**… Full list in the reference." | `references/translationese-pt.md` L76-L89 | summary | This file, for the most common traps; the reference keeps the full dictionary. Nothing to cut here |
| L74-L78 | connector density, dropped subjects, possessives, passive, gerundismo | `references/translationese-pt.md` L111-L116 | paraphrase | This file (always loaded). Cut the reference's restatement, not this one |
| L88-L123 | clusters A-G (inflation, gerund tail, AI vocabulary, *ser* avoidance, rule of three, negative parallelism, *falsa autoridade*, chatbot residue, formatting) | `references/ai-speech-pt.md` L13-L69, L75-L107 (L111 ≈ ref L97 word for word; L123 ≈ ref L61) | paraphrase, some identical | This file. The reference should keep only what the SKILL does not (weasel words, "desafios" sections, filler table, fake-candid openers, diff-anchored writing) |
| L145-L146 | "**Isolated patterns aren't proof.**… **Preserve the human signals.**…" | `references/ai-speech-pt.md` L113-L129 | summary | This file. It guards every edit, so it belongs where it is always read |
| L148-L158 | worked example ("Nós estamos extremamente empolgados…" → "Chegou o novo recurso…") | `skills/escrita-natural/README.md` L45-L55 | identical | This file for the agent. The README copy is for human readers and can stay |

Words that could go from this file: 82 + 28 + 40 + 9 + 5 = 164.

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |
| L129 | 4 | "adapted from the humanizer" | Credit only, with no instruction attached. There is no `humanizer` skill in the repository or in `~/.claude/skills`, so the reader cannot follow the pointer. Credits already live in README.md L59. (The similar credits at L18, ESIT, and L86, Wikipedia, are already removed by the shortened wording in section 1 and are not counted again.) |

## Totals

- Words now: 2473
- Words saved by shortening: 378 (336 in the table + ~42 in small passages)
- Words that are covered elsewhere and could go from this file: 164
- Words that serve no purpose: 4
- Estimated words left: ~1927
