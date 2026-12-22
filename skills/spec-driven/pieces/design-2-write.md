# Design 2: Write the Design

The user confirmed the Core.

## 1. Reuse

Before you design a component as new, search for an existing equivalent and reuse or extend it when it fits: `graphify update .`, then `python3 {{SPEC_DRIVEN_DIR}}/scripts/graph_queries.py symbols --match <concept words and synonyms>`, `graphify query`, and `rg` for literal terms. Every planned module or component gets a row in the reuse table, with the search you ran. A planned component that does what existing code already does, under another name, is a **Semantic Duplicate**. The design also follows the Repo Standards in the spec's `## Standards` section.

## 2. The three structures, Middle Out

The core gets the best architecture you can give it; the periphery (I/O, glue, CRUD, adapters) stays as simple as it can. In both, a business rule sits in a module apart from the interface it is reached through.

- **Modules**: the units of code and what each is responsible for. A core module gets typed public interfaces. A peripheral module or function gets one typed line, such as `load_rates(client: httpx.Client, start: date, end: date) -> pd.DataFrame` downloads the daily rates.
- **Components and connectors**: the parts that run and how they talk. Each connector that touches the core is explicit, with its coupling (section 3). Peripheral parts are wired the simplest way. Draw a mermaid diagram when it helps.
- **Allocation**: where the software meets what is not software: environments, build, tests, deployment. Often one line.

Name modules and public functions in the terms of `CONTEXT.md`. Record only the public side: typed signatures, what each returns or emits, and what it depends on. Helpers, internal state and algorithms are left to Execute. Every signature carries types; type annotations are never overengineering.

## 3. Coupling, and Postel's law at the edge

**Coupling.** For each connector that touches the core, state the kinds of coupling it creates (operational, development, semantic, functional) and its direction: the periphery depends on the core, never the reverse. Add an abstraction in exactly two cases: where the core would otherwise depend on an outside system or volatile periphery, and where a Scenario's test must fake the dependency. That abstraction is a small structural `Protocol` listing only the methods the caller uses. A fake behind it holds no rule: a Scenario whose rule lives behind a fake is proven where the rule lives. Add none anywhere else.

**Postel's law.** At connectors to the outside (outside systems, files, user input), outputs follow their contract exactly. Inputs tolerate only what costs no extra code: unknown fields are ignored, documented optional fields may be absent, whitespace and field order do not matter. Calls between the project's own modules stay strict.

## 4. Record every Design Decision

Every choice Design makes is a Decision in the feature's Grilling Record, written as you make it, in the record format `domain-modeling` owns:

- Under a `## Design` section, after `## Decisions` and before `## Review`, `## Consequences` and `## Related`.
- With the next ID: the highest `D-<slug>.k` in the file, plus one. IDs are never reused.
- With Choice, Reason, Trade-off, Binds and Decided by, and exactly one choice each. A choice you made without asking is recorded too, marked `Decided by: agent`.
- A Decision that binds the project goes in the same place, never into `docs/adr/` or `.specs/STATE.md`. The record's `Binds` header becomes `project` with its first such Decision.
- Keep the record current: its Consequences and Related, its Context with every outside source used, its `Areas`, and its row in `.specs/decisions/summary.md`.

**Changing an existing Decision** follows the record format's one rule: a Decision marked `Decided by: agent` may be changed, in place, with a `Changed` line, and named in your summary to the user; one marked `Decided by: user` changes only when the user says so.

## 5. Write `.specs/features/<feature>/design.md`

````markdown
# [Feature] Design

**Spec**: `.specs/features/[feature]/spec.md`
**Grilling Record**: `.specs/decisions/[slug].md` (Design section: D-[slug].[k] to D-[slug].[n])

## Core

[The core the Problem Statement names, as confirmed with the user.]

| Business rule | Module that holds it | Reached through | Its Scenarios are tested by calling |
| --- | --- | --- | --- |
| [the rule, in the glossary's terms] | [`path/module.py`] | [the route, command or adapter that calls it] | [`path/module.py`] |

## Modules

### Core modules

#### `[path/to/core_module.py]`

[Its responsibility, in one sentence.]

- `[public_function](param: Type) -> ReturnType` - [what it returns]

### Peripheral modules

- `[path/to/io.py]`: `[load_rates](client: httpx.Client, start: date) -> pd.DataFrame` - [what it does]

## Components and Connectors

| Connector touching the core | Kinds of coupling | Direction | Abstraction |
| --- | --- | --- | --- |
| [periphery] → [core] | [operational / development / semantic / functional] | periphery depends on core | none, or `[Name]` `Protocol` |

[Outside connectors: the contract each output follows, and the input tolerance each accepts.]

## Allocation

[Where it runs, how it is built, where its tests run.]

## Code Reuse

| Planned module or component | Searched | Nearest existing equivalent | Decision | Why |
| --- | --- | --- | --- | --- |
| [name] | `symbols --match a,b,c` | `src/file.py:42` [symbol] or none | Reuse / Extend / New | [what differs, if New] |

## Tech Decisions

| Decision | See |
| --- | --- |
| [What was decided, in a few words] | [D-[slug].7](../../decisions/[slug].md#[anchor]) |

[Risks & Concerns: add a table of Concern, Location, Concrete case and Handling only for a concern the user chose to handle.]
````

`## Tech Decisions` holds links only, one row per Decision under the record's `## Design` section and per Decision of another record this design changed. The anchor of `### D-csv-export.7 · Rows are streamed` is `#d-csv-export7--rows-are-streamed`: the heading in lowercase, punctuation dropped, each space a hyphen.

## 6. Present the design

Show the user the path of `design.md`, the core and its modules, and the Decisions this design recorded by ID. Name any Decision you changed. Their agreement is provisional: it means "continue to Tasks", never "build".

Next: end the turn. After the user replies, run the phase-start command for `tasks`.
