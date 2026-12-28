# Domain Docs

- **The glossary** is `CONTEXT.md` at the root. When a `CONTEXT-MAP.md` exists at the root, it lists one `CONTEXT.md` per context; read the ones your work touches. Name domain concepts with the glossary's terms.
- **The Decisions** live in Grilling Records under `.specs/decisions/`, indexed by `summary.md`, in one folder at the root whatever the layout. Find those that bind your paths with spec-driven's read rule, in its `triggers/decisions.md`. If your work has to contradict an active Decision, stop and name it by its ID.

A missing glossary or decisions folder is not a problem: `domain-modeling` creates them when a term or a Decision is settled.
