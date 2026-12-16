# The Glossary Format

Open this when you are about to write a term and `CONTEXT.md` does not exist yet, or when the repository has a `CONTEXT-MAP.md`.

## `CONTEXT.md`

```md
# {Context Name}

{One or two sentences: what this context is and why it exists.}

## Language

**Order**:
A request from a Customer to buy one or more products.
_Avoid_: Purchase, transaction

**Invoice**:
A request for payment sent to a customer after delivery.
_Avoid_: Bill, payment request

## Relationships

- A **Customer** places many **Orders**; an **Order** belongs to exactly one **Customer**.
- An **Order** has at most one **Invoice**; an **Invoice** belongs to exactly one **Order**.

## Rules

- An **Invoice**'s total never changes after it is issued.
- An **Invoice** goes Draft, Issued, Paid, and never backwards.
```

- **Be opinionated.** When several words name one concept, pick the best and list the others under `_Avoid_`.
- **Tight definitions.** One or two sentences: what the term is, not what it does.
- **Only this project's terms.** A general programming concept (a timeout, an error type) does not belong, however much the project uses it.
- **Group terms under subheadings** when natural clusters appear; a flat list is fine otherwise.
- **One line per relationship and per rule.** Write one only when the grill settles it; never invent one to fill a section.

## Several contexts

A `CONTEXT-MAP.md` at the root lists the contexts, where their glossaries live, and how they relate:

```md
# Context Map

## Contexts

- [Ordering](./src/ordering/CONTEXT.md): receives and tracks customer orders
- [Billing](./src/billing/CONTEXT.md): generates invoices and processes payments

## Relationships

- **Ordering → Billing**: Ordering emits `OrderPlaced` events; Billing consumes them to generate invoices
```

Which layout applies is read from the repository, never asked:

- `CONTEXT-MAP.md` exists: read it to find the contexts, and write to the glossary of the context the topic belongs to. When that is unclear, ask.
- Only a root `CONTEXT.md` exists: one context.
- Neither exists: create a root `CONTEXT.md` when the first term is settled.
