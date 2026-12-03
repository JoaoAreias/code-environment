---
name: grill-with-docs
description: An interview, run by the grilling rules, to sharpen a plan, decision or design that is not a feature. It writes a Grilling Record under .specs/decisions/ and keeps the glossary (CONTEXT.md) current as we go. To plan or build a feature, use spec-driven instead.
disable-model-invocation: true
---

# Grill with Docs

A grilling session for something that is **not a feature**: a direction ("should billing move to events?"), a trade-off, a naming question, a design idea that is not yet a request to build. The session leaves two things behind: a **Grilling Record** under `.specs/decisions/` and an up-to-date glossary in `CONTEXT.md`. It builds nothing and writes no spec.

## Features go through spec-driven

If the user wants a feature planned or built, this is the wrong entry point. spec-driven's Specify phase runs the same interview, with the same two skills, and then writes the spec that the reviews and Execute need. Say so in one sentence and start spec-driven's Specify instead of grilling here. Carry on in this skill only when the subject is not a feature, or when the user answers that they want it grilled before deciding whether it becomes one.

## Run the grill

Call the Skill tool twice, for "grilling" and "domain-modeling". If the harness cannot load a skill by name, read `../grilling/SKILL.md`, `../domain-modeling/SKILL.md` and `../domain-modeling/GRILLING-RECORD-FORMAT.md` from this skill's directory.

- `grilling` gives the rules of the interview: what is asked and in what order, one question per turn, concrete options, one recommendation, and the "you decide" and "decide the rest" escapes.
- `domain-modeling` gives what is written down and how: the glossary format, the Grilling Record format and the `summary.md` format. Follow it exactly. Before the first question it also has you find the Decisions that already bind the subject, through the read rule in `../spec-driven/references/decisions.md`.

## What the session writes

Write the Grilling Record and keep `CONTEXT.md` current exactly as `domain-modeling` says, from the first answer to the record's row in `.specs/decisions/summary.md`. It also says how a `draft` record is resumed and how a changed Decision is rewritten. Only two points are specific to this skill:

- The record's header reads `Specs: none`, because no spec links it.
- Its row in `summary.md`, added when the record is finished, reads `none` in the Specs cell.

Nothing else is written.

## When the grill turns into a feature

The session ends at shared understanding. It does not go on to design, plan or build. If the user then wants what was decided built, point them to spec-driven: Specify continues this same record, sets its Specs from `none` to the feature's name, and writes the spec from it. Do not start a second record for the feature.
