# Design It Twice

Run this when the user wants alternative interfaces for a chosen deepening candidate. Your first idea is rarely the best (Ousterhout).

## 1. Frame the problem space

Show the user the candidate's problem space: the constraints any new interface must satisfy, the dependencies it relies on and their categories ([DEEPENING.md](DEEPENING.md)), and a rough code sketch that makes the constraints concrete, not a proposal. Then go straight to step 2 without waiting for a reply.

## 2. Spawn sub-agents

Spawn at least three sub-agents in parallel, each producing a radically different interface. Give each its own technical brief, separate from the step 1 text: the file paths, the coupling, the dependency categories, what sits behind the seam, and the vocabulary of [SKILL.md](SKILL.md) and `CONTEXT.md`. Give each a different constraint:

- Agent 1: "The fewest entry points: one to three at most."
- Agent 2: "The least a caller must learn: the fewest concepts, types and rules needed to use it correctly."
- Agent 3: "Optimise for the most common caller: make the default case trivial."
- Agent 4, only when a dependency is in category 3 or 4: "Design around a port and adapters for that dependency."

Each sub-agent returns:

1. The interface: types, methods, parameters, invariants, ordering and error modes.
2. A usage example from a caller.
3. What the implementation hides behind the seam.
4. Its dependency strategy and adapters.
5. Its trade-offs: where leverage is high and where it is thin.

## 3. Present and compare

Present the designs one at a time, then compare them in prose by **depth**, **locality** and **seam placement**. Recommend the simplest design that meets the stated need, and say why. Propose a hybrid only when it removes something from the recommended design. The user chooses; when the session keeps a Grilling Record, the choice and the rejected designs go into it.
