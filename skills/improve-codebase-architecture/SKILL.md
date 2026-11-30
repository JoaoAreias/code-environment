---
name: improve-codebase-architecture
description: Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick and write the session down as a Grilling Record.
disable-model-invocation: true
---

# Improve Codebase Architecture

Surface architectural friction and propose **deepening opportunities**: refactors that turn shallow modules into deep ones. The aim is testability and AI-navigability.

This command is _informed_ by the project's domain model and built on a shared design vocabulary:

- Call the Skill tool with "codebase-design" for the architecture vocabulary and its principles (the deletion test, "the interface is the test surface", "one adapter = hypothetical seam, two = real", except a `Protocol` toward an outside system or volatile periphery, which spec-driven's `design.md` step 5 allows even with one adapter). The vocabulary of spec-driven's `design.md` (modules, components and connectors, allocation, core and periphery) is the base, and `codebase-design` adds **depth**, **leverage**, **locality**, **seam** and **adapter** on top of it. Use these terms exactly in every suggestion, and don't drift into "service" or "API."
- The domain language in `CONTEXT.md` gives names to good seams. The project's active Decisions record choices this command should not re-litigate. They live in Grilling Records under `.specs/decisions/`; find the ones that bind the area you look at with the read rule in spec-driven's `references/decisions.md` (`../spec-driven/references/decisions.md` from this skill's directory). That file is the one source of the rule, and it also covers the legacy decision sources of older repositories.

This command proposes and grills. It does not refactor. A deepening the user decides to do is built through spec-driven (step 4).

## Process

### 1. Explore

**Scope before you scan: YAGNI.** Deepening a module pays off by making future changes to it easier, so put extra weight on the parts of the codebase that have recently changed. Decide *where* to look before you look:

- If the user named a direction (a module, a subsystem, a pain point), take it, and skip the inference below.
- Otherwise, walk back a good stretch of the commit history (`git log --oneline`) to find the codebase's hot spots, the files and areas that keep coming up, and let those paths pull your attention first. If the changes are scattered with no clear hot spot, widen the net.

Read the project's domain glossary (`CONTEXT.md`) first. Then run the read rule in `../spec-driven/references/decisions.md`, completely and in order, for the paths you are about to look at: open the `active` Grilling Records that bind the project there, and check the legacy decision sources it lists. An architecture review has no feature, so skip that file's feature test. Note every Decision that governs the area, and in particular every Decision that records an earlier rejected candidate: an earlier review may already have settled what you are about to suggest.

Then spawn a sub-agent to walk the codebase. Don't follow rigid heuristics; explore organically and note where you experience friction:

- Where does understanding one concept require bouncing between many small modules?
- Where are modules **shallow**, with an interface nearly as complex as the implementation?
- Where have pure functions been extracted just for testability, but the real bugs hide in how they're called (no **locality**)?
- Where do tightly-coupled modules leak across their seams?
- Which parts of the codebase are untested, or hard to test through their current interface?

Apply the **deletion test** to anything you suspect is shallow: would deleting it concentrate complexity, or just move it? A "yes, concentrates" is the signal you want.

### 2. Present candidates as an HTML report

Write a self-contained HTML file to the OS temp directory so nothing lands in the repo. Resolve the temp dir from `$TMPDIR`, falling back to `/tmp` (or `%TEMP%` on Windows), and write to `<tmpdir>/architecture-review-<timestamp>.html` so each run gets a fresh file. Open it for the user (`xdg-open <path>` on Linux, `open <path>` on macOS, `start <path>` on Windows) and tell them the absolute path.

The report uses **Tailwind via CDN** for layout and styling, and **Mermaid via CDN** for diagrams where a graph/flow/sequence reliably communicates the structure. Mix Mermaid with hand-crafted CSS/SVG visuals: use Mermaid when relationships are graph-shaped (call graphs, dependencies, sequences), and hand-built divs/SVG when you want something more editorial (mass diagrams, cross-sections, collapse animations). Each candidate gets a **before/after visualisation**. Be visual.

For each candidate, render a card with:

- **Files**: which files/modules are involved
- **Problem**: why the current architecture is causing friction
- **Solution**: plain English description of what would change
- **Removes**: what the deepening removes, stated concretely: modules, lines, concepts or cases to handle (for example "3 shallow modules and about 60 lines fewer")
- **Benefits**: explained in terms of locality and leverage, and how tests would improve
- **Before / After diagram**: side-by-side, custom-drawn, illustrating the shallowness and the deepening
- **Recommendation strength**: one of `Strong`, `Worth exploring`, `Speculative`, rendered as a badge

End the report with a **Top recommendation** section: which candidate you'd tackle first and why.

**Use CONTEXT.md vocabulary for the domain, and the `/codebase-design` vocabulary for the architecture.** If `CONTEXT.md` defines "Order," talk about "the Order intake module," not "the FooBarHandler," and not "the Order service."

**Decision conflicts**: if a candidate contradicts an active Decision, only surface it when the friction is real enough to warrant revisiting that Decision. Mark it clearly in the card with the Decision's ID (e.g. a warning callout: _"contradicts D-billing-rules.3, but worth reopening because…"_). Don't list every theoretical refactor a Decision forbids, and never re-suggest a candidate that an active Decision records as rejected unless the reason it gives no longer holds. A legacy decision the read rule found is treated the same way and is named by its file name or entry ID. Only the user changes a Decision: the report raises the conflict, it does not resolve it.

See [HTML-REPORT.md](HTML-REPORT.md) for the full HTML scaffold, diagram patterns, and styling guidance.

Do NOT propose interfaces yet. After the file is written, ask the user: "Which of these would you like to explore?"

### 3. Grilling loop

Once the user picks a candidate, call the Skill tool with "grilling" and grill the candidate by its rules: `grilling` decides what is asked.

The grilling loop is a grilling session. Call the Skill tool with "domain-modeling" as well: it decides what is written and how, and keeps `CONTEXT.md` and the session's Grilling Record current as the session goes. Its steps are not restated here. What is specific to this command:

- **A deepened module is named in the terms of `CONTEXT.md`.** A concept its name needs that the glossary lacks is a term to settle and write down, as `domain-modeling` says.
- **The record names no feature.** Its header and its row in `.specs/decisions/summary.md` say `Specs: none`.
- **User rejects the candidate?** Record the rejection as a Decision in that Grilling Record, without asking first. The Choice says which deepening is not done and names the modules; the Reason is the user's reason in their own terms; the Trade-off is the friction that stays. When the reason will still hold the next time someone reviews this area (a constraint, a dependency, a deliberate design choice), the Decision's Binds is `project` and the record's Areas name the candidate's paths, so the read rule shows it to the next architecture review and the candidate is not suggested again. When the reason is only about timing ("not worth it right now"), the Decision says so and its Binds is `feature`, meaning it matters only to this session, so a later review may raise the candidate again.
- **A decision of this session changes an earlier Decision?** Change it in the record that holds it, as `domain-modeling` says.
- **Want to explore alternative interfaces for the deepened module?** Call the Skill tool with "codebase-design" and use its design-it-twice parallel sub-agent pattern.

### 4. Hand the deepening to spec-driven

The session ends at shared understanding, with an `active` Grilling Record. Do not start the refactor. If the user wants the deepening built, it is a feature: load `spec-driven` by name and start its Specify phase from this record. Specify continues the same record instead of starting a new one, sets its Specs from `none` to the feature's name, and writes the Scenarios the deepened module has to satisfy.
