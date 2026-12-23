---
name: domain-modeling
description: Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a CONTEXT.md, or writing or changing a Grilling Record.
---

# Domain Modeling

This skill decides what a grill writes down, and when: the glossary in `CONTEXT.md` and the Grilling Record under `.specs/decisions/`. The `grilling` skill decides what is asked. Merely reading `CONTEXT.md` for vocabulary is not this skill; this skill is for changing the model.

## Where things live

- **The glossary.** Most repositories have one `CONTEXT.md` at the root. A repository with several contexts has a `CONTEXT-MAP.md` at the root that points to one `CONTEXT.md` per context, beside the code it describes.
- **The Grilling Records.** Always in the one `.specs/decisions/` folder at the root, with its index `summary.md`. A record's `Areas` header says which paths its Decisions govern.

Create files lazily, only when you have something to write: `CONTEXT.md` when the first term is settled, `.specs/decisions/` and its `summary.md` with the first record.

When you are about to write a term and no `CONTEXT.md` exists yet, or the repository has a `CONTEXT-MAP.md`, open [the glossary format](triggers/context-format.md).

## The Decisions that already bind the subject

They are given, not asked again. A phase-start block or a review context lists them. When neither exists, as in a grill outside a feature, find them by the read rule in spec-driven's `triggers/decisions.md`. A conflict with one is a question that names the Decision ID.

## After every answer, in this order

1. Append the question's entry to the Grilling Record. Its last line is `- **Glossary**:`.
2. On that line, quote the term, relationship or rule the answer settled, or write `no change`. An answer about what a thing is, how things relate, what always holds or which states a thing goes through settles one.
3. When the line is not `no change`, write it into `CONTEXT.md` now, and correct a Rule the answer changed.
4. Only then ask the next question. The glossary is never written in a batch at the end.

What goes into `CONTEXT.md`:

- a **term**, with a one- or two-sentence definition and the words to avoid;
- a **relationship** between terms: how many, and which belongs to which;
- a **rule** that always holds, or a lifecycle: the states a term goes through, in order.

`CONTEXT.md` holds the domain model and nothing else: no implementation details, no spec, no scratch notes, no implementation decisions. "An Invoice belongs to exactly one Order" is the domain; a foreign key is not.

## The Grilling Record, as the grill goes

Every grilling session that puts a decision to the user writes one Grilling Record, whatever started it: spec-driven's Specify, `/grill-with-docs`, an architecture review. Design and the reviews add their Decisions to the feature's existing record; they never start a new one. The record is the complete account of the session, so every decision the session makes goes into it, and no shorter kind of decision file exists. A conversation that only sharpens glossary terms writes no record.

- **At the first answer**, create the record as a `draft`.
- **After every answer**, append the question, every option offered, the recommendation, the answer, the Decision it settles and the `Glossary` line, before you ask the next question.
- **When a draft for this subject already exists**, continue it instead of starting another.
- **At shared understanding**, finish the record, set it `active`, and add its row to `summary.md`.
- **When a Decision changes later**, rewrite it in place by the one rule in the record format.

A session that is not about a feature writes `Specs: none`. When it later turns into a feature, Specify continues the same record.

Next: at the first answer, open [`pieces/grilling-record.md`](pieces/grilling-record.md).
