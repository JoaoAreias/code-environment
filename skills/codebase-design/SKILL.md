---
name: codebase-design
description: Shared vocabulary for designing deep modules. Use when the user wants to design or improve a module's interface, find deepening opportunities, decide where a seam goes, make code more testable or AI-navigable, or when another skill needs the deep-module vocabulary.
---

# Codebase Design

Design **deep modules**: much behaviour behind a small interface, at a clean seam, tested through that interface. Use this vocabulary wherever code is designed or restructured.

## Glossary

spec-driven's Design supplies the base vocabulary (`../spec-driven/pieces/design-2-write.md` from this skill's directory): modules, components and connectors, allocation, core and periphery, and the structural `Protocol`. A **module** means what it means there. This skill adds the terms below. Use them exactly; never substitute "service", "API" or "boundary".

**Interface**: everything a caller must know to use a module correctly: the type signature, and also its invariants, ordering constraints, error modes, required configuration and performance. _Avoid_: API, signature.

**Implementation**: the code inside a module. Say "adapter" when the seam is the topic, "implementation" otherwise.

**Depth**: leverage at the interface, the behaviour a caller or test can exercise per unit of interface it must learn. A module is **deep** when a small interface gives much behaviour, and **shallow** when a caller must learn nearly as much as the module does for it. Depth is never measured by the amount of implementation: counting implementation lines rewards padding.

**Seam** _(Feathers)_: a place where behaviour can be altered without editing in that place. The **external seam** is where a module's interface meets its callers and tests; a module may also have **internal seams**, private to its implementation and never exposed for a test. Where the seam goes is its own decision. _Avoid_: boundary, which collides with DDD's bounded context.

**Adapter**: whatever satisfies the interface at a seam, the real class or a test's fake. It names a role, not what is inside.

**Leverage**: what callers get from depth: more capability per unit of interface, one implementation paying back across many call sites and tests.

**Locality**: what maintainers get from depth: change, bugs and knowledge concentrate in one place. Fix once, fixed everywhere.

## Principles

- **Design for a small interface.** Ask whether you can drop a method, simplify a parameter or hide more inside.
- **The deletion test.** Imagine deleting the module. If complexity vanishes, it was a pass-through. If it reappears across the callers, it was earning its keep.
- **The interface is the test surface.** Callers and tests cross the same seam. Wanting to test past the interface means the module has the wrong shape.
- **One adapter is a hypothetical seam; two make a real one.** Add a `Protocol` at a seam only in the two cases spec-driven's Design allows: where the core would otherwise depend on an outside system or volatile periphery, and where a Scenario's test must fake what is behind it.
- **Dependencies are passed in, results are returned.** A module receives what it uses as typed parameters, as `tdd`'s fakes rule says (`../tdd/triggers/fakes.md`), and returns a result instead of mutating its inputs, unless the side effect is the behaviour.

## Going deeper

- **Deepening a cluster given its dependencies**: [DEEPENING.md](DEEPENING.md).
- **Exploring alternative interfaces** with parallel sub-agents: [DESIGN-IT-TWICE.md](DESIGN-IT-TWICE.md).
