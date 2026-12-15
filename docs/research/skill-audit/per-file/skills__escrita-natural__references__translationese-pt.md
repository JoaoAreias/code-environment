# Audit of `skills/escrita-natural/references/translationese-pt.md`

- **Words**: 1592 · **Lines**: 116 (117 in INVENTORY, which counts the trailing newline)
- **What the file is for**: the on-demand depth reference for the escrita-natural skill: full English → translationese → natural example tables for the five translationese tells, plus a false-cognate dictionary, read when the agent wants depth or the user asks for a thorough edit (SKILL.md L46).
- **Files read completely besides this one**: `skills/escrita-natural/SKILL.md`, `skills/escrita-natural/README.md`, `skills/escrita-natural/references/ai-speech-pt.md`. No file outside `skills/escrita-natural/` mentions this file or its topics (`rg` for cognat, translationese, gerundismo, pro-drop, realizar, correntemente over `skills/` and `agents/` found nothing).

## Summary

The example tables and the false-cognate dictionary are the file's real value, and they are not repeated anywhere else. The rest mostly repeats rules that SKILL.md already gives in its Quick sweep (L72-L80), which is always loaded before this file: the whole "Structural calques reference" section except the phrasal-verb line (L111-L114, L116), the Interferência "Why" (L64), and the Nivelamento section (L68). Six dictionary entries restate the gloss of the entry above them. The passive rule at L111 also gives a different condition from SKILL.md L77 ("unknown or irrelevant" against "genuinely unknown"). The file could drop about 510 words (~32%) and keep all of its unique content.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L5 | 35 | 11 | "Tables read left to right as **English source → literal translationese → native Portuguese**, so you can see what the English was…" | Tables read **English source → literal translationese → natural Brazilian Portuguese**. |
| L36 | 52 | 29 | "*Why:* the vivid, specific word carries image and energy that the safe, high-frequency substitute leaks. Translationese often flattens a strong verb…" | *Why:* the specific word carries image and energy; the safe one leaks them. Do not flatten a strong verb into a bland one plus adverbs (*disse baixinho* → *resmungou*). |
| L24 | 58 | 40 | "*Why:* over-explaining means saying more than Portuguese needs — naming a cause that juxtaposition already implies, repeating subject pronouns…" | *Why:* Portuguese leaves implicit what context already gives: a cause that juxtaposition implies, the subject the verb carries, the possessive on an obvious owner, an empty noun (*o processo de investigação* → *a investigação*), a referent that is already clear. |

2 smaller passages would save 20 words together: L48 (38 → 25: "*Why:* voice makes copy persuasive. Do not make text "more correct than correct"; keep the orality, slang and expressive punctuation a native would use there.") and L74 (24 → 17).

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L111 | "Keep the agentless passive only when the agent is genuinely unknown or irrelevant (*o prédio foi construído em 1950*)." | `skills/escrita-natural/SKILL.md` L77 | "keep passive only when the agent is genuinely unknown" | The two files give different conditions for the same rule. A passive whose agent is known but irrelevant (this file's own example, a building's construction) is allowed here but forbidden by SKILL.md, which is the file the agent reads while writing. | This file ("unknown or irrelevant") matches real Portuguese usage and its own example. Put that condition in SKILL.md L77 and delete L111 here (see section 3). | medium |
| L57 (and L20) | "Foi-lhe dado o domínio / Concederam-lhe o domínio." … "Ele entrou na sala e sentou-se." | Same file L5, and `skills/escrita-natural/SKILL.md` L4 | "what a Brazilian would actually write" / "Default to Brazilian Portuguese unless told otherwise." | The "Natural" column is supposed to show what a Brazilian would write. These answers use enclitic, formal forms (*foi-lhe*, *concederam-lhe*, *sentou-se*), which read as European or very formal Portuguese. Everyday Brazilian Portuguese would use *se sentou* or *Deram a ele o domínio*. L57 also offers a passive (*Foi-lhe dado*) as the fix for a passive. This is a judgment about language use, not a mechanical check. The biblical-sounding source sentence in L57 may justify a formal register. | The Brazilian default: use Brazilian forms in the Natural column, or mark the formal option as formal. | low |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L3 | "Read this when you want the full example tables or the complete false-cognate dictionary. The SKILL.md body carries the compressed version…" | `skills/escrita-natural/SKILL.md` L46 | paraphrase | SKILL.md L46. The decision to open this file is made there, and a reader of L3 has already opened it. |
| L64 | "*Why:* this is the most *detectable* tell — passive abuse, false cognates, possessive and pronoun overuse read as foreign or as outright error. PT drops subject pronouns…" | `skills/escrita-natural/SKILL.md` L63, L75-L77; same file L111-L113 | paraphrase | SKILL.md L63 for "most detectable" and SKILL.md L75-L77 for the rules. Inside this file, the same rules appear a third time at L111-L113. |
| L68 | "No table — it's about a whole text, not single sentences. In an original, characters and moments sound different… Fix: give distinct speakers distinct voices…" | `skills/escrita-natural/SKILL.md` L69-L70 | paraphrase | SKILL.md L69-L70. This section has no table and adds no depth, so it does not do the job this file exists for. |
| L111 | "**Passive voice.** English reaches for the passive far more than Portuguese. Default to active, or to the *se* construction…" | `skills/escrita-natural/SKILL.md` L77; same file L61, L64 | paraphrase | SKILL.md L77, after moving the "or irrelevant" condition and the *vende-se* example into it (see section 2). |
| L112 | "**Subject pronouns.** PT is a pro-drop language. *Eu acho, você sabe, ele disse* spell out a subject the verb already encodes…" | `skills/escrita-natural/SKILL.md` L75; same file L20, L60, L64 | paraphrase | SKILL.md L75. It gives the same rule, including the "unless needed for contrast" exception. |
| L113 | "**Possessives.** English marks possession that Portuguese leaves implicit, especially body parts and obvious owners…" | `skills/escrita-natural/SKILL.md` L76; same file L19, L59, L64 | paraphrase | SKILL.md L76 |
| L114 | "**Gerundismo.** *Vou estar enviando, vamos estar verificando* — a call-center tic reinforced by calquing the English progressive…" | `skills/escrita-natural/SKILL.md` L78; same file L62 | paraphrase | SKILL.md L78 for the rule. The table row at L62 stays as the example. |
| L116 | "**Connector density.** Even legitimate connectors (*Além disso, No entanto, Por outro lado*) become a tell when every paragraph opens with one…" | `skills/escrita-natural/SKILL.md` L74 | paraphrase | SKILL.md L74, which already says more (it adds *Em suma*, *Vale ressaltar que* and the literal idioms). |
| L81, L86, L88, L94, L97, L101 | "**to intend** → pretender…" / "**sensitive** → sensível" / "**to pull** → puxar" / "**to disappoint** → decepcionar" | Same file L80, L85, L89, L93, L96, L100 | identical | The ✗ gloss in the entry just above each one, for example L89 "(✗ *pretender* = to intend)". These reverse entries are true cognates, not traps, and only repeat that gloss. |
| L96 (clause) | "— except Git *push*, which stays *push*" | `skills/escrita-natural/SKILL.md` L141 | paraphrase | SKILL.md L141 (loanword guardrail) |
| L59-L60 | "He raised his hand. \| Ele levantou a sua mão." / "I think I'll leave early. \| Eu acho que eu vou sair mais cedo." | Same file L19-L20; also `skills/escrita-natural/SKILL.md` L66-L67 (the same two sentences) | paraphrase | L19-L20 in the Explicitação table. The same possessive and pronoun overuse is shown under two different tells here. SKILL.md also files it under Interferência (L63) and Explicitação (L51). Keep one table row for each phenomenon. |

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |
| L92 | 5 | "**to comprehend** → compreender" | Not a false friend and not the gloss of a neighbouring trap. It is a true cognate that no writer would get wrong, so the entry prevents no error. |
| L7-L10 | 18 | "## Contents - The five tells, with full example tables - False-cognate dictionary… - Structural calques reference" | Low confidence. The file is 116 lines and is read whole. The three headings are visible anyway, and nothing (script or step) reads the list. The counterargument: a table of contents helps an agent that previews only the first lines of a reference file. |

## Totals

- Words now: 1592
- Words saved by shortening: 85
- Words that are covered elsewhere and could go from this file: 400
- Words that serve no purpose: 23
- Estimated words left: 1084

Note: the title (L1, "referência completa") and SKILL.md L46 ("the complete false-cognate dictionary") call this file complete. Yet SKILL.md L74 and L79-L80 list fingerprints this file does not contain: the literal idioms *no final do dia* and *em uma base diária*, title case, and opener calques. This does not block following any instruction, but "complete" is inaccurate.
