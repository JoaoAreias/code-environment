# Audit of `skills/prototype/LOGIC.md`

- **Words**: 1022 · **Lines**: 67
- **What the file is for**: How to build the logic branch of the prototype skill: one self-contained HTML file with a DOM-free logic module, free-play buttons and tabbed walkthroughs that a non-developer can drive to test a state model.
- **Files read completely besides this one**: `skills/prototype/SKILL.md`, `skills/prototype/UI.md`, `skills/prototype/agents/openai.yaml`. Passages read: `skills/diagnosing-bugs/SKILL.md` L125-L145, `skills/spec-driven/SKILL.md` L36.

## Summary

The steps (L18-L50) are useful, but they are wrapped in repetition. The whole Anti-patterns section (L60-L67) repeats either SKILL.md's shared rules (no tests, no persistence, no abstractions, never production) or this file's own steps 2 and 3. "When this is the right shape" (L7-L14) repeats the branch choice that SKILL.md has already made before this file is opened. The "never production" rule appears three times here (L24, L58, L67) and twice in SKILL.md. Four conflicts: "pure module" against the stateful-class option (L31), "beautiful" against SKILL.md's "Skip the polish", who decides the question is settled, and how persistence works in a double-clicked file. The file could lose about 465 of its 1022 words (~45%).

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L3-L5 | 90 | 32 | "A single, self-contained HTML file (a **shareable demo**) that lets anyone drive a state model…" | A single self-contained HTML file that lets anyone, a non-developer included, drive a state model by clicking buttons. Use it when the question is about business logic, state transitions or data shape. |
| L54 | 66 | 36 | "Send them the file, or open it for them. They'll click through the walkthroughs and free-play whenever…" | Send them the file, or open it for them. Reactions like "wait, that shouldn't be possible" are bugs in the idea, which is what you are looking for. Add any actions or scenarios they ask for. |
| L46 | 76 | 47 | "**Guided walkthroughs**: a set of **scenarios**, one per tab. Each tab holds a short plain-language description…" | 4. **Guided walkthroughs**: one tab per scenario. Each tab has a plain-language description (the setup and what to watch for), then the scenario's steps as real buttons; each click performs that action and moves to the next step. Starting a walkthrough resets to a known initial state. |
| L20 | 62 | 39 | "Before writing code, write down what state model and what question you're prototyping. One paragraph…" | Before writing code, write one paragraph naming the state model and the question it tests. Put it in a visible intro at the top of the demo, not only in a comment, so the question can be checked later. |
| L37-L39 | 61 | 41 | "One file, plain HTML/CSS/JS: no framework, no bundler, no server, everything inline so it opens by double-click…" | One file of plain inline HTML/CSS/JS, with no framework, bundler or server, so it opens by double-click and survives being emailed. Write every label in domain language a non-developer understands, not the reducer's terms, and explain in plain words what happens. |
| L33 | 64 | 45 | "Pick whichever shape best fits the question being asked, *not* whichever is easiest to wire to a page…" | Pick the shape that fits the question, not the one easiest to wire to the page. The module never touches the DOM, `document` or button handlers: the page calls into it, never the reverse, so the verdict can point to the logic in one place. |

~3 smaller passages (L24 "(the bit that's answering the question)", L44, L48) would save ~22 words together.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L31 | "A class or module with a clear method surface when the logic genuinely owns ongoing internal state." | `skills/prototype/LOGIC.md` L24, L33 | "written as a small, pure module" / "Keep it pure: no DOM, no `document`, no button handlers reaching inside it." | A class that owns mutable internal state is not pure in the usual sense. L33 actually means "DOM-free", but a smaller model reading "pure" may rule out the class option, or may build a class and think it has broken the rule. | Keep the class option and replace "pure" with "DOM-free" (L22 heading, L24, L33, L65). | medium |
| L50 | "Keep it beautiful but restrained: clean typography, generous spacing, one accent colour." | `skills/prototype/SKILL.md` L24 | "**Skip the polish.** No tests, no error handling beyond what makes the prototype _runnable_, no abstractions. The point is to learn something fast." | One file says make it beautiful; the shared rule says skip the polish. SKILL.md's list does not name visual styling, so the conflict is in spirit more than in letter. | SKILL.md: ask for "readable and restrained, no animations" and drop "beautiful". | medium |
| L56-L58 | "Once the prototype has answered its question, hand the verdict to Specify the way rule 6…" | `skills/prototype/SKILL.md` L26 | "When the user says the question is settled, do these steps in order" | Different trigger and a different decider: here the agent judges that the question is answered; in SKILL.md the user has to say it is settled. | SKILL.md: the user decides. | medium |
| L63 | "Use in-memory state unless the question is specifically about persistence." | `skills/prototype/SKILL.md` L23; same file L37 | "hit a scratch DB or a local file with a clear \"PROTOTYPE, wipe me\" name" / "no framework, no bundler, no server" | SKILL.md allows a scratch DB or local file for persistence questions, but a double-clicked HTML file with no server cannot reach a DB or write a local file. Persistence would have to mean browser storage, which neither file says. | Decide explicitly: either browser storage (for example a `localStorage` key named PROTOTYPE) or "persistence questions are out of scope for this branch". | low |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L7-L12 | "## When this is the right shape … Anything where someone wants to **press buttons and watch state change**." | `skills/prototype/SKILL.md` L14 | paraphrase | SKILL.md L14 (the branch is chosen there, before this file is opened) |
| L14 | "If the question is \"what should this look like,\" this is the wrong branch. Use [UI.md](UI.md)." | `skills/prototype/SKILL.md` L10-L17 | summary | SKILL.md "Pick a branch" |
| L58 | "The whole file, the logic module included, stays on the throwaway branch as the primary source; … No part of it moves into the real code." | `skills/prototype/SKILL.md` L26-L32 (rule 6, step 2 and the closing paragraph) | paraphrase | SKILL.md rule 6; keep only L58's first sentence as the pointer |
| L60-L62 | "**Don't add tests.** A prototype that needs tests is no longer a prototype." | `skills/prototype/SKILL.md` L24 | paraphrase | SKILL.md rule 4 |
| L63 | "**Don't wire it to the real database.** Use in-memory state unless the question is specifically about persistence." | `skills/prototype/SKILL.md` L23 | paraphrase | SKILL.md rule 3 |
| L64 | "**Don't generalise.** No \"what if we wanted to support X later.\" The prototype answers one question." | `skills/prototype/SKILL.md` L8, L24 ("no abstractions") | paraphrase | SKILL.md rule 4 |
| L65 | "**Don't blur the logic and the page together.** If the pure module references the DOM, `document`, or button handlers…" | `skills/prototype/LOGIC.md` L33 | paraphrase | LOGIC.md L33 (step 2, where the module is written) |
| L66 | "**Don't reach for a framework, bundler, or server.** One file the recipient double-clicks…" | `skills/prototype/LOGIC.md` L37; `skills/prototype/SKILL.md` L22 | paraphrase | LOGIC.md L37 (step 3) |
| L67 | "**Don't ship any of it into production.** Neither the HTML shell nor the logic module becomes production code…" | `skills/prototype/LOGIC.md` L24, L58; `skills/prototype/SKILL.md` L26, L32 | paraphrase | SKILL.md rule 6 |
| L24 | "The page and the module are both throwaway: the real code is written later from the spec, not from this module." | `skills/prototype/SKILL.md` L32; `skills/prototype/LOGIC.md` L58, L67 | paraphrase | SKILL.md rule 6 |
| L44 | "re-rendered after every click so the change is visible" | `skills/prototype/SKILL.md` L25 (rule 5) | paraphrase | LOGIC.md L44 (where the panel is built); SKILL.md rule 5 could go. Not counted as removable from this file. |
| L37 | "everything inline so it opens by double-click" | `skills/prototype/SKILL.md` L22 (rule 2) | paraphrase | LOGIC.md L37. Not counted as removable from this file. |

The "never production" rule appears in five places in total: LOGIC.md L24, L58 and L67, and SKILL.md L26 and L32.

## 4. Serves no purpose

None found as a standalone item. The rationale sentences that do no work ("A logic prototype that answers the wrong question is pure waste" L20, "Prototypes evolve." L54, "being one self-contained file, it stays trivially re-runnable there" L58, "So it speaks their language, not the code's." L5) are already removed by the shorter wordings in section 1 or by the removals in section 3.

## Totals

- Words now: 1022
- Words saved by shortening: 179 (~22 more from smaller passages, not included)
- Words that are covered elsewhere and could go from this file: 286 (the 10 rows whose single home is elsewhere or earlier in this file; the L44 and L37 rows are not counted)
- Words that serve no purpose: 0
- Estimated words left: 557
