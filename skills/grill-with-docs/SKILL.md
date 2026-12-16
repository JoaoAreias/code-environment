---
name: grill-with-docs
description: An interview, run by the grilling rules, to sharpen a plan, decision or design that is not a feature. It writes a Grilling Record under .specs/decisions/ and keeps the glossary (CONTEXT.md) current as we go. To plan or build a feature, use spec-driven instead.
disable-model-invocation: true
---

# Grill with Docs

A grilling session for something that is **not a feature**: a direction ("should billing move to events?"), a trade-off, a naming question, a design idea that is not yet a request to build. It builds nothing and writes no spec.

## A feature goes to Specify

When the user wants a feature planned or built, say in one sentence that spec-driven's Specify runs this same interview and writes the spec, and wait for one reply. Unless the user asks to grill it first, load `spec-driven` by name and start its Specify phase.

## Run the grill

Call the Skill tool for "grilling", which decides what is asked, and for "domain-modeling", which decides what is written: the glossary in `CONTEXT.md` and the session's Grilling Record, with `Specs: none`. If the harness cannot load a skill by name, read `../grilling/SKILL.md` and `../domain-modeling/SKILL.md` from this skill's directory.

## When the user wants the result built

The session ends at shared understanding and goes no further on its own. When the user wants what was decided built, hand it to Specify: load `spec-driven` by name and start its Specify phase from this record. Specify continues the same record and sets its Specs to the feature's name.
