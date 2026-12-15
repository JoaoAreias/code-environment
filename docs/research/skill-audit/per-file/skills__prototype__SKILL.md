# Audit of `skills/prototype/SKILL.md`

- **Words**: 756 · **Lines**: 33
- **What the file is for**: Route a throwaway prototype to the logic or UI branch, set the rules both branches share, and hand the settled verdict to spec-driven's Specify without touching production code.
- **Files read completely besides this one**: `skills/prototype/LOGIC.md`, `skills/prototype/UI.md`, `skills/prototype/agents/openai.yaml`; the relevant parts of `skills/diagnosing-bugs/SKILL.md` (Phase 5, L116-L172), `skills/spec-driven/SKILL.md` (L36 and the passages the searches found) and `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` (record template, L15-L45).

## Summary

The file is short, but almost every line is longer than it needs to be. Rule 6 (L26-L32, 337 words, 45% of the file) spells out a four-step hand-off whose instructions fit in about half the words. The shared rules were written with the logic branch in mind and clash with UI.md: rule 3 says state lives in memory, but the preferred UI shape uses the app's real data fetching. Rule 2 asks for a dedicated task-runner command, but UI.md hands over a URL. Rule 5 asks for a state display on each variant switch, but UI.md has none. The branch descriptions at L14-L15 repeat LOGIC.md and UI.md. About 343 words (45%) could go, leaving roughly 413.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L30 | 90 | 52 | "Start Specify with the verdict as input. Load `spec-driven` by name with your harness's skill tool (the Skill tool in Claude Code, …" | **Start Specify.** Load `spec-driven` with your harness's skill tool, or read `../spec-driven/SKILL.md` if it cannot load skills by name. Give Specify the verdict, the question and the branch name. Specify takes the verdict as given, cites the branch in its Grilling Record's Context, and writes the Scenarios the real code must satisfy. |
| L29 | 71 | 37 | "Leave the main branch as it was. Switch back and check `git status`: the prototype files are not on the main branch, and …" | **Leave the main branch as it was.** Switch back and confirm with `git status` that neither the prototype nor any wiring edit (route, import, task-runner entry) is there; wiring edits are committed on the throwaway branch only. |
| L21 (first two sentences) | 49 | 24 | "Throwaway from day one, and clearly marked as such. Locate the prototype code close to where it will actually be used …" | **Throwaway and clearly marked.** Put it next to the module or page it serves, named so a casual reader sees it is a prototype. |
| L17 | 56 | 35 | "The two branches produce very different artifacts, so getting this wrong wastes the whole prototype. If the question is genuinely ambiguous …" | If the question stays ambiguous and the user is not reachable, pick by the surrounding code (backend module → logic; page or component → UI) and state the assumption at the top of the prototype. |
| L26 (minus the sentence under section 3) | 32 | 13 | "When the question is settled, keep the prototype on a throwaway branch and hand the verdict to Specify. … When the user says …" | **When the user says the question is settled**, do these steps in order: |
| L32 | 45 | 26 | "Do not copy prototype code or the validated behavior onto the main branch yourself, however small the change looks. The real code …" | Never copy prototype code or its behavior onto the main branch, however small the change. The real code is written from the spec in spec-driven's Execute. |
| L28 | 53 | 34 | "Commit the prototype to a throwaway branch. Create a branch whose name says what it is (for example `prototype/order-held-state`), commit …" | **Commit the prototype to a throwaway branch** named for what it is (e.g. `prototype/order-held-state`), with the question and verdict in the commit message. The branch is the evidence for the verdict; never merge it. |
| L23 | 45 | 27 | "No persistence by default. State lives in memory. Persistence is the thing the prototype is _checking_, not something it should depend on." | **No persistence by default.** State lives in memory. Only when the question is about a database, use a scratch DB or local file named "PROTOTYPE, wipe me". |
| L22 (minus the logic-demo sentence) | 31 | 15 | "Trivial to run. A UI prototype starts from one command in the project's task runner: `pnpm <name>`, `python <path>`, `bun <path>`, etc." | **Trivial to run.** A UI prototype starts with one command from the project's task runner. |

Together these nine passages save 209 words. Four smaller passages (L12, L24, L25, L27) would save 38 words between them, for 247 in all.

Notes:
- L30: the harness examples ("the Skill tool in Claude Code, the `skill` tool in opencode") are examples, not instructions. Dropping them keeps the instruction.
- L32: "after a human-run `/spec-review` and Execution Approval" describes spec-driven's own gates (spec-driven/SKILL.md L36). The prototype agent has nothing to do with it, so the shorter wording leaves it out.
- L23: the sentence "Persistence is the thing the prototype is _checking_" is rationale. It also reads as if it contradicted the rule it explains.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L23 | "No persistence by default. State lives in memory. Persistence is the thing the prototype is _checking_, not something it should depend on." | `skills/prototype/UI.md` L16, L20 | "real header, real sidebar, real data, real density … The existing data fetching, params, and auth all stay." | Rule 3 says a prototype keeps its state in memory and does not depend on persistence. The preferred UI sub-shape renders real data through the app's existing data fetching, so it reads from the real store. | UI.md: real data is the point of sub-shape A. Narrow rule 3 to "no writes to real storage" (UI.md L108 already stubs mutations). | medium |
| L22 | "A UI prototype starts from one command in the project's task runner: `pnpm <name>`, `python <path>`, `bun <path>`, etc." | `skills/prototype/UI.md` L20, L96 | "Variants are rendered on the same route, gated by a `?variant=` URL search param. … Surface the URL (and the `?variant=` keys)." | Rule 2 implies a command dedicated to the prototype (`pnpm <name>`). The preferred UI shape lives on an existing route of the running app and is handed over as a URL, with no command of its own. `python <path>` and `bun <path>` are not task-runner commands either. | UI.md: say the UI prototype is reached at a URL served by the app's usual dev command. | medium |
| L21 | "For throwaway UI routes, obey whatever routing convention the project already uses; don't invent a new top-level structure." | `skills/prototype/UI.md` L75 | "For sub-shape B (new page): the throwaway route under `/prototype/<name>` mounts the same switcher." | UI.md L75 fixes a `/prototype/<name>` top-level path. Unless the project already has one, that is a new top-level structure, which L21 here and UI.md L28 forbid. | L21 / UI.md L28: change UI.md L75 to "the throwaway route". | medium |
| L25 | "After every action (logic) or on every variant switch (UI), print or render the full relevant state so the user can see what changed." | `skills/prototype/UI.md` L79-L82 | "Variant label: shows the current variant key and, if the variant exports a name, that name too." | Rule 5 asks a UI prototype to render the full relevant state on each variant switch. UI.md's switcher shows only the variant key and name, and UI.md never renders state. The two files disagree about what a variant switch shows. | UI.md: limit rule 5 to the logic branch (LOGIC.md L44 already says it there). | low |
| L28 | "Create a branch whose name says what it is … commit the prototype files there … It is never merged." | `skills/diagnosing-bugs/SKILL.md` L142-L144 | "Throwaway harnesses and prototypes are deleted, or moved to a clearly-marked debug location. … Nothing is committed." | The two skills give opposite fates to a throwaway prototype: this one commits it to a branch as evidence, and diagnosing-bugs deletes it and commits nothing. They belong to different flows, so an agent can follow both only if it knows which skill built the prototype. | Each rule within its own flow. diagnosing-bugs could say "debug harnesses" instead of "prototypes" to remove the overlap. | low |

I also checked these and found no conflict:
- Rule 6's order against spec-driven/SKILL.md L36 (spec, `tasks.md`, `/spec-review`, Execution Approval, Execute).
- "cites the branch in the Context of its Grilling Record" against the Context section of GRILLING-RECORD-FORMAT.md, whose "Outside sources used" field fits it.
- LOGIC.md and UI.md, which both point back to rule 6 (LOGIC.md L58, UI.md L100).

One gap remains: specify.md has no instruction for receiving a prototype verdict. Only this file tells Specify to take the verdict as given. Because the same agent carries the instruction into Specify, that is not a contradiction.

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L14 (33 words after the link) | "Build a single shareable HTML file (free-play buttons plus tabbed guided walkthroughs) that pushes the state machine through cases …" | `skills/prototype/LOGIC.md` L3-L5, L41-L46 | summary | LOGIC.md. The router needs only the question and the link. |
| L15 (21 words after the link) | "Generate several radically different UI variations on a single route, switchable via a URL search param and a floating bottom bar." | `skills/prototype/UI.md` L3 | summary | UI.md |
| L21 (18 words) | "For throwaway UI routes, obey whatever routing convention the project already uses; don't invent a new top-level structure." | `skills/prototype/UI.md` L28 | identical | UI.md L28, where the agent creates the route |
| L26 (13 words) | "A prototype never becomes production code, and this skill never edits production code." | this file L29, L32; also `skills/spec-driven/SKILL.md` L36, LOGIC.md L67, UI.md L109 | paraphrase | this file, L32 |
| L22 (11 words) | "A logic demo is a single HTML file the user double-clicks." | `skills/prototype/LOGIC.md` L37, L66 | paraphrase | LOGIC.md L37 |
| L24 | "No tests, no error handling beyond what makes the prototype _runnable_, no abstractions." | `skills/prototype/LOGIC.md` L62 | paraphrase | this file (it applies to both branches); LOGIC.md L62 is the copy |
| L23 | "No persistence by default. State lives in memory." | `skills/prototype/LOGIC.md` L63 | paraphrase | this file; LOGIC.md L63 is the copy |
| L30 | "Load `spec-driven` by name with your harness's skill tool (the Skill tool in Claude Code, the `skill` tool in opencode), or read …" | `skills/diagnosing-bugs/SKILL.md` L150 | identical | both places: each skill needs it at the moment it hands off |
| L32 | "The real code is written in spec-driven's Execute, after a human-run `/spec-review` and Execution Approval" | `skills/spec-driven/SKILL.md` L36 | summary | spec-driven/SKILL.md (the L32 shortening already drops it) |

Only the first five rows count toward the total (96 words). The last four keep their home in this file, or are already removed by a shortening above.

## 4. Serves no purpose

None found. Every rule bears on simplicity, scope, honesty or the readable trail. The only candidate was the UI half of rule 5 (L25), which nothing in UI.md implements; it is reported under section 2 instead.

## Totals

- Words now: 756
- Words saved by shortening: 247 (209 from the table, 38 from four smaller passages)
- Words that are covered elsewhere and could go from this file: 96
- Words that serve no purpose: 0
- Estimated words left: 413
