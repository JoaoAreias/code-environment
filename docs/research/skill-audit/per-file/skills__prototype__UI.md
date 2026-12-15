# Audit of `skills/prototype/UI.md`

- **Words**: 1124 · **Lines**: 110 (109 by `wc -l`; no trailing newline)
- **What the file is for**: The UI branch of the `prototype` skill: build several structurally different variants of a page, switchable via `?variant=` and a floating bar, so the user can pick a design before it is specified.
- **Files read completely besides this one**: `skills/prototype/SKILL.md`, `skills/prototype/LOGIC.md`, `skills/prototype/agents/openai.yaml`; also read `skills/spec-driven/SKILL.md` L36 and `skills/diagnosing-bugs/SKILL.md` L130-L145 (the only other places that mention prototypes)

## Summary

The core recipe (pick N, draft structurally different variants, wire a `?variant=` switcher, build the bar) is sound and specific. The problems are around it. The preference for sub-shape A over B is stated five times in L14-L32 (292 words that fit in ~114). The routing guard, the "when this is the right shape" list, the wiring notes for A and B, the clean-up paragraph and two anti-patterns repeat SKILL.md or earlier lines of this file. Two instructions conflict with the rest of the skill: L75 hard-codes a `/prototype/<name>` route although L28 and SKILL.md say to follow the project's routing convention, and L92 puts the switcher "wherever shared UI lives", not next to the prototype. The file could lose ~577 words (~51%).

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L14-L32 | 292 | 114 | "## Two sub-shapes: strongly prefer sub-shape A … A UI prototype is much easier to judge when it's **butting up against the rest of the app**" | "## Where the variants live / **Sub-shape A (default): an existing page.** Render the variants on its route, gated by a `?variant=` URL search param; keep its data fetching, params and auth, and swap only the rendering. Something new that would naturally live inside an existing page (a dashboard section, a settings card, a step in a flow) is still A: mount the variants inside that page. A populated page exposes design problems an empty route hides. / **Sub-shape B, only when nothing existing could host it (e.g. a new top-level surface): a new page.** Create a throwaway route following the project's routing convention, with `prototype` in its path or filename, and the same `?variant=` pattern." (The preference for A is currently said at L14 heading, L16 twice, L18 heading, L20, L24 heading, L26 and L30; L32 repeats L92.) |
| L79-L89 | 124 | 78 | "A small fixed-position bar at the bottom-centre of the screen with three pieces: … **Left arrow**: cycles to the previous variant (wraps around)." | "A small fixed bar at the bottom-centre, visually distinct from the page (e.g. a high-contrast pill): left arrow, the current variant's key plus its name if it has one (e.g. `B (Sidebar layout)`), right arrow. The arrows and the `←`/`→` keys cycle with wrap-around, except while an `<input>`, `<textarea>` or `[contenteditable]` has focus. Each switch updates `?variant=` through the framework's router (e.g. `router.replace` in Next, `navigate` in React Router) so the variant is shareable and survives a reload." |

Smaller passages: 2 (L54, 45→31 words: drop "Three slightly-tweaked card grids isn't a UI prototype, it's wallpaper"; L96, 40→~29: drop "The user will flip through whenever they get to it"), saving ~25 words together.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L75 | "For sub-shape B (new page): the throwaway route under `/prototype/<name>` mounts the same switcher." | `skills/prototype/UI.md` L28; `skills/prototype/SKILL.md` L21 | L28: "Create a **throwaway route** following whatever routing convention the project already uses. Don't invent a new top-level structure." SKILL L21: "obey whatever routing convention the project already uses; don't invent a new top-level structure." | L75 fixes a new top-level `/prototype/` path, which is exactly the invented top-level structure L28 and SKILL.md forbid; a literal-minded model will create `/prototype/<name>` regardless of the project's convention. | L28 / SKILL.md L21 (delete L75 or reword to "the throwaway route mounts the same switcher") | high |
| L92 | "Put the switcher in a single shared component so both sub-shapes can reuse it. Locate it wherever shared UI lives in the project." | `skills/prototype/SKILL.md` L21 | "Locate the prototype code close to where it will actually be used (next to the module or page it's prototyping for) … name it so a casual reader can see it's a prototype" | The switcher is prototype code; SKILL.md says put it next to the page and mark it as prototype, L92 says put it in the project's shared UI location. Also clashes with SKILL rule 4 "no abstractions". | SKILL.md L21 | medium |
| L96 | "Surface the URL (and the `?variant=` keys)." | `skills/prototype/SKILL.md` L22 | "A UI prototype starts from one command in the project's task runner: `pnpm <name>`, `python <path>`, `bun <path>`, etc." | SKILL.md implies a dedicated run command per UI prototype; UI.md never asks for one and, in sub-shape A, the variants run inside the app's existing dev server, so the hand-over is a URL. A model following both may add a task-runner entry the prototype does not need. Tension rather than a strict conflict. | UI.md (a URL on the running app); SKILL.md L22 should say "a URL on the app's usual dev command" for UI | low |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L5 | "If the question is about logic/state rather than what something looks like, this is the wrong branch. Use [LOGIC.md](LOGIC.md)." | `skills/prototype/SKILL.md` L12-L17 (also mirrored at `skills/prototype/LOGIC.md` L14) | summary | `skills/prototype/SKILL.md` L12-L17 (the branch is chosen there, before this file is opened) |
| L7-L12 | "## When this is the right shape - \"What should this page look like?\" … three vague mockups in their head." | `skills/prototype/SKILL.md` L15 | paraphrase | `skills/prototype/SKILL.md` L15 |
| L73-L75 | "For sub-shape A (existing page): keep all the existing data fetching above the switcher; only the rendered subtree changes per variant." | `skills/prototype/UI.md` L20, L28 | paraphrase | `skills/prototype/UI.md` L20 / L28 (sub-shape section) |
| L102 | "The full set of variants and the switcher is the primary source, so it all lands on the throwaway branch, not the bin…" | `skills/prototype/SKILL.md` L28-L29 | paraphrase | `skills/prototype/SKILL.md` rule 6 (L100 here already points to it) |
| L109 | "**Moving prototype code into production.** The variant code was written under prototype constraints … never copied from a variant." | `skills/prototype/SKILL.md` L26, L32; `skills/prototype/UI.md` L100 | paraphrase | `skills/prototype/SKILL.md` L32 |
| L108 | "**Wiring variants to real mutations.** Read-only prototypes are fine. If a variant needs to mutate, point it at a stub" | `skills/prototype/SKILL.md` L23 | paraphrase (medium confidence: rule 3 speaks of persistence, this of mutations) | `skills/prototype/SKILL.md` L23 (rule 3, "No persistence by default") |
| L106 | "**Variants that differ only in colour or copy.** That's a tweak, not a prototype. Real variants disagree about structure." | `skills/prototype/UI.md` L54 | paraphrase | `skills/prototype/UI.md` L54 (where the variants are drafted) |

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |
| L92 | 23 | "Put the switcher in a single shared component so both sub-shapes can reuse it. Locate it wherever shared UI lives in the project." | A prototype uses one sub-shape, and all of it is parked on a throwaway branch (L102, SKILL rule 6), so nothing ever reuses the component; the reuse is an imagined need (outcome 6, 8) and the location conflicts with SKILL.md L21. |
| L90 | 25 | "Hidden in production builds: gate on `process.env.NODE_ENV !== 'production'` … so a stray prototype merge can't ship the bar to users." | Guards against a merge that SKILL.md L28-L29 forbids and checks ("It is never merged"; main branch left as it was). Extra code for an imagined edge case. Medium confidence: a cheap belt-and-braces guard some owners may want. |
| L44 | 12 | "This works whether the user is here to push back or not." | Gives no instruction and no step reads it. |

## Totals

- Words now: 1124
- Words saved by shortening: 249
- Words that are covered elsewhere and could go from this file: 268
- Words that serve no purpose: 60
- Estimated words left: 547
