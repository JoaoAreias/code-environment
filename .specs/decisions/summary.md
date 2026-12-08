# Decisions

One row per finished Grilling Record, sorted by Date, then File. Read this first, then open the `active` records that either bind the project with Areas overlapping the paths you touch (or Areas `*`) or name your feature in Specs. Each record's header is the source of truth; if a row looks wrong, read the headers in this folder instead.

| File | Date | Summary | Status | Binds | Areas | Specs |
| --- | --- | --- | --- | --- | --- | --- |
| [grill-in-spec-driven.md](grill-in-spec-driven.md) | 2026-10-11 | spec-driven Specify becomes the grill and every grill writes a Grilling Record under `.specs/decisions/`; ADRs and `STATE.md` Decisions are retired. Tickets, mandatory Tasks and Design at Medium, `inspect` proofs, tolerance for legacy and foreign plans, and a single implementation path through spec-driven. | active | project | `skills/`, `agents/`, `install.sh`, `render-adapters.js`, `README.md`, `CONTEXT.md`, `.specs/` | `integrate-skills` |
| [adopt-sdd-ideas.md](adopt-sdd-ideas.md) | 2026-11-24 | Ten ideas from EGM, Kiro and OpenSpec: later features rewrite earlier Scenarios in place (`**Proof**: retired`), a cross-feature `--all` Scenario check, no same-agent Verifier, tool-limited reviewers, reviewer summaries, `## Unchanged Behavior`, property-based proofs, Kiro and OpenSpec interop, two requirement-set checks, checkable contests and ESCALATE. A test proves the Scenario whose ID and text it carries. | active | project | `skills/spec-driven/`, `skills/tdd/`, `skills/diagnosing-bugs/`, `agents/`, `render-adapters.js`, `CONTEXT.md`, `README.md`, `tests/` | `adopt-sdd-ideas` |
| [prevent-overengineering.md](prevent-overengineering.md) | 2026-11-29 | Plans start from the purpose and a domain-driven grill, and add only what a stated need requires; Specify runs `grilling` as its core, and `CONTEXT.md` holds the domain model (terms, relationships, rules). The sweep becomes a private risk check, the user sets the scope at the end of the grill, both reviewers gain a Simplicity dimension and guard the domain rules, Design uses Middle Out over modules, components-connectors and allocation in one shared vocabulary, and the Scenarios set the tests: each proves one core behaviour through real code, with collaborators passed in and runtime facilities mocked. | active | project | `skills/`, `agents/`, `CONTEXT.md`, `README.md` | `prevent-overengineering` |

## Legacy decision sources

- `docs/adr/` holds decisions recorded before Grilling Records existed (0001–0003). Check them as well; they are never written to again.
