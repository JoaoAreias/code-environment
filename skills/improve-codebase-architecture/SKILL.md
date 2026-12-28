---
name: improve-codebase-architecture
description: Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick and write the session down as a Grilling Record.
disable-model-invocation: true
---

# Improve Codebase Architecture

Surface architectural friction and propose **deepening opportunities**: refactors that turn shallow modules into deep ones, for testability and AI-navigability. This command proposes and grills; it never refactors. A deepening the user wants built goes through spec-driven (step 4).

Call the Skill tool with "codebase-design" for the vocabulary and its principles, and use its terms exactly in every suggestion. Name domain concepts with the terms of `CONTEXT.md`: "the Order intake module", not "the FooBarHandler" or "the Order service".

## 1. Explore

**Decide where to look first.** Deepening pays off by making future changes easier, so weight the parts that change.

- If the user named a direction (a module, a subsystem, a pain point), take it.
- Otherwise walk back a good stretch of `git log --oneline` and start from the files and areas that keep coming up. If the changes are scattered, widen the net.

Read `CONTEXT.md`, then find the Decisions that bind the paths you will look at with spec-driven's read rule (`../spec-driven/triggers/decisions.md` from this skill's directory). Note each one that governs the area, above all one that records an earlier rejected candidate: an earlier review may already have settled what you are about to suggest.

Then spawn a sub-agent to walk the codebase and note where it meets friction:

- Where does understanding one concept mean bouncing between many small modules?
- Where are modules **shallow**, so that a caller must learn nearly as much as the module does for it?
- Where were pure functions extracted for testability while the bugs hide in how they are called (no **locality**)?
- Where do tightly coupled modules leak across their seams?
- What is untested, or hard to test through its current interface?

Apply the **deletion test** to anything that looks shallow, and classify each candidate's dependencies by the categories of `codebase-design`'s `DEEPENING.md`.

## 2. Present candidates as an HTML report

Write one self-contained HTML file, following [HTML-REPORT.md](HTML-REPORT.md), to `<tmpdir>/architecture-review-<timestamp>.html`, where `<tmpdir>` is `$TMPDIR`, else `/tmp` (`%TEMP%` on Windows), so nothing lands in the repository. Open it (`xdg-open` on Linux, `open` on macOS, `start` on Windows) and tell the user its absolute path.

**A candidate that contradicts an active Decision** appears only when the friction is real enough to reopen that Decision, with a callout naming it. Never re-suggest a candidate that an active Decision records as rejected, unless the reason it gives no longer holds. The report raises a conflict; it does not resolve it.

Do not propose interfaces yet. After the file is written, ask: "Which of these would you like to explore?"

## 3. Grill the chosen candidate

Call the Skill tool with "grilling" for what is asked, and with "domain-modeling" for what is written: the glossary and this session's Grilling Record. What is specific to this command:

- **The deepened module is named in the terms of `CONTEXT.md`.** A concept its name needs that the glossary lacks is a term to settle.
- **The record names no feature**: `Specs: none`.
- **When the user rejects the candidate**, record the rejection as a Decision without asking first. The Choice names the deepening not done and its modules; the Reason is the user's, in their terms; the Trade-off is the friction that stays. Propose its Binds in one line, by `grilling`'s test, for the user to correct: a reason that will still hold at the next review binds the project, with the record's Areas naming the candidate's paths, so the next review does not suggest it again; a reason about timing alone ("not now") binds only this session.
- **To explore alternative interfaces**, use `codebase-design`'s `DESIGN-IT-TWICE.md`.

## 4. Hand the deepening to spec-driven

The session ends at shared understanding, with an `active` Grilling Record. Do not start the refactor. If the user wants the deepening built, load `spec-driven` by name and start its Specify phase from this record. Specify continues the same record and writes the Scenarios the deepened module must satisfy.
