# Foreign and Legacy Plans

Open this when the input is a plan written outside spec-driven, or when a feature's `spec.md` has no `**Grilling Record**:` line.

## Three kinds of plan

| Kind | How to tell | How it is treated |
| --- | --- | --- |
| **Native plan** | `.specs/features/<feature>/spec.md` has a `**Grilling Record**:` line | every check applies |
| **Legacy plan** | that `spec.md` has no `**Grilling Record**:` line | read, reviewed and built from as it is; the newer checks only warn |
| **Foreign plan** | anything else: a teammate's PRD, an RFC, a design document, another tool's spec folder, a ticket | read as a source of requirements and decisions; never validated, never edited |

The `**Grilling Record**:` line alone separates native from legacy: not a `context.md`, not a row in `summary.md`, not the date.

## A legacy plan

Work on it as it is; it is not rewritten to the new shape. Its decisions live in the legacy decision sources: the feature's `context.md` when it exists (read the whole file), `docs/adr/` folders and an old `## Decisions` section in `.specs/STATE.md`. The phase-start block names the ones that exist.

## A foreign plan

A foreign plan belongs to its author. Never edit it, reformat it, or run `validate_spec.py` or `validate_tasks.py` on it. A foreign plan in a folder is one plan made of every Markdown file in that folder. spec-driven never builds from it directly: building starts with Specify, which writes a native spec that links it.

**Specifying from it.**

- Read it completely before the first question, and take what it answers as given.
- Ask only about the gaps you can name a concrete case for: a branch it leaves open that bears on the purpose or is hard to reverse, a risk with a concrete case, and any place where it contradicts the code or an active Decision. Settle any other gap as a default.
- If it looks wrong, say so to the user; its author changes it.
- Link it and copy none of it. The native spec carries, under its `**Grilling Record**:` line, a line `**Source plan**: [<path>](<relative link>) at commit <short hash>`, with the hash from `git log -1 --format=%h -- <path>`, or the date you read it when the file is not committed. The spec states the requirements in its own criteria and Scenarios. The record's Context cites the plan the same way and says which of its answers were taken as given.

**Reviewing it.** The user runs `/spec-review <path>`. The report goes under `.specs/reviews/<path slug>/`, and the plan stays untouched.

## Kiro and OpenSpec

Two planning tools a teammate may use in the same repository:

- **Kiro** keeps specs under `.kiro/specs/<name>/` and project rules under `.kiro/steering/*.md`.
- **OpenSpec** keeps current specs under `openspec/specs/<capability>/spec.md`, proposed changes under `openspec/changes/<name>/`, and project rules in `openspec/config.yaml`. An OpenSpec "change" is a planning folder, not a Change in this workflow's sense.

Their spec and change folders are foreign plans. Their rule files bind work in the same repository: the phase-start block and the review contexts list them as rule files, and they go into the spec's `## Standards` section. A Spec Review of an `openspec/changes/<name>/` folder lists, in its context, the current `openspec/specs/<capability>/spec.md` of every capability the change touches, or says the capability is new.
