# Research

Open this when the design depends on technology nobody in the session has verified: a library, an API or a pattern this codebase does not use yet, or a performance- or security-sensitive part you have not seen work here.

## The order

Look in this order and do not skip a step that is available:

1. **The codebase.** `graphify query "<question>"`, `python3 {{SPEC_DRIVEN_DIR}}/scripts/graph_queries.py symbols --match <terms>`, then `rg`: existing code, conventions and patterns.
2. **The project's documents.** The README, `docs/`, comments in the code, and the Grilling Records under `.specs/decisions/`.
3. **Current library documentation.** A documentation tool such as Context7 when the harness has one: resolve the library, then ask for the current API.
4. **The web.** Official documentation first, then reputable sources.
5. **Uncertain.** When none of these answers it, say so: "I am not certain about X; here is my reasoning, verify it."

## The rule

Never invent an API, a pattern or a behavior. If you cannot find an answer, say "I don't know" or "I couldn't find documentation for this". A wrong assumption in the design spreads into the Tasks and the code; uncertainty stated openly does not.

## Where findings go

A finding that shaped a choice is cited in the Context of the Grilling Record, by path or URL with its commit or date. A finding that leaves a doubt is an Assumption in the spec, or a question to the user when it bears on the purpose.
