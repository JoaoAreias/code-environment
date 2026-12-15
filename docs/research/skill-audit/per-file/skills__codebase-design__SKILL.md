# Audit of `skills/codebase-design/SKILL.md`

- **Words**: 979 · **Lines**: 114
- **What the file is for**: give agents one shared vocabulary (module, interface, depth, seam, adapter, leverage, locality) and a few principles for designing deep modules, as a reference that `improve-codebase-architecture` and `tdd` load.
- **Files read completely besides this one**: `skills/codebase-design/DEEPENING.md`, `skills/codebase-design/DESIGN-IT-TWICE.md`, `skills/codebase-design/agents/openai.yaml`, `skills/improve-codebase-architecture/SKILL.md`, `skills/improve-codebase-architecture/HTML-REPORT.md`, `skills/tdd/SKILL.md`, `skills/tdd/mocking.md`, `skills/tdd/tests.md`, `skills/spec-driven/references/design.md`

## Summary

The file contradicts itself on its central term. The ASCII diagrams and the definition of "shallow" (L20, L32-L52) measure depth by how much implementation sits behind the interface, which is the ratio framing that L62 and L107 reject. It also defines "seam" as the public interface and then introduces private "internal seams". The glossary is stated three times: once as the glossary, again as Relationships (L97-L103) and a third time as Rejected framings (L105-L109). Item 1 of "Designing for testability" is a weaker, untyped copy of `tdd/mocking.md`. Shortening saves about 227 words, and removing restatements saves about 201 more. That leaves about 551 words.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L30-L58 | 95 | 26 | "**Deep module** = small interface + lots of implementation: … When designing an interface, ask:" | `## Deep vs shallow` / Avoid shallow modules. When designing an interface, ask whether you can drop a method, simplify a parameter, or hide more complexity inside. |
| L18 | 48 | 21 | "**Implementation**: what's inside a module, its body of code. Distinct from **Adapter**: a thing can be a small adapter…" | **Implementation**: the code inside a module. It is distinct from **Adapter**: say "adapter" when the seam is the topic, "implementation" otherwise. |
| L22 (without the `Protocol` sentence, see §3) | 50 | 29 | "**Seam** _(Michael Feathers)_: where a module's public interface lives, where callers and tests meet it…" | **Seam** _(Feathers)_: where a module's interface meets its callers and tests; a place to alter behaviour without editing there. Where the seam goes is its own decision. _Avoid_: boundary. |
| L8 | 46 | 26 | "Design **deep modules**: a lot of behaviour behind a small interface, placed at a clean seam…" | Design **deep modules**: much behaviour behind a small interface, at a clean seam, tested through that interface. Use this vocabulary wherever code is designed or restructured. |
| L62 | 53 | 34 | "**Depth is a property of the interface, not the implementation.** A deep module can be internally composed…" | **Depth is a property of the interface.** A deep module may contain small swappable parts and internal seams; they stay out of the interface. Tests go through the external seam at the interface. |
| L12 | 53 | 35 | "The design vocabulary of spec-driven's `design.md` … is the base … Consistent language is the whole point." | This skill adds depth, leverage, locality, seam and adapter to the vocabulary of spec-driven's `design.md` (`../spec-driven/references/design.md`): modules, components and connectors, allocation, core and periphery, `Protocol`. Use the terms exactly; never substitute "service", "API" or "boundary". |
| L20 | 49 | 33 | "**Depth**: leverage at the interface. The amount of behaviour a caller (or test) can exercise…" | **Depth**: how much behaviour a caller or test can exercise per unit of interface it must learn. **Deep**: much behaviour behind a small interface. **Shallow**: an interface nearly as complex as the implementation. |
| L83-L95 (without the last sentence of L95, see §3) | 46 | 31 | "2. **Return results, don't produce side effects.** … 3. **Small surface area.**" | 2. **Return results instead of mutating inputs**: `calculateDiscount(cart): Discount`, not `applyDiscount(cart): void` that changes `cart.total`. 3. **Small surface area**: fewer methods and params mean less to learn and simpler test setup. |

Two smaller passages would save 22 words together: the one-adapter principle at L65 (50 to 37) and the rationale in parentheses at L16 ("too narrow, they refer only to the type-level surface").

The L18 examples are also confusing as written. An in-memory fake is described as "a large adapter with a small implementation", and the file never explains what makes an adapter "large".

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L32-L52, L20 | "**Deep module** = small interface + lots of implementation … **Shallow module** = large interface + little implementation" | same file L62, L107 | "Depth is a property of the interface, not the implementation." / "Depth as ratio of implementation-lines to interface-lines (Ousterhout): rewards padding the implementation." | The diagrams and the shallow definition measure depth by the amount of implementation, which is the ratio framing the file itself rejects. `HTML-REPORT.md` L89 (mass diagram) and `improve-codebase-architecture` L32 also use the rejected ratio. | Depth as leverage (L20 first sentence, L62, L107). Delete the diagrams and define shallow by behaviour per unit of interface. | high |
| L22 | "**Seam** _(Michael Feathers)_: where a module's public interface lives, where callers and tests meet it" | same file L62 | "A module can have **internal seams** (private to its implementation) as well as the **external seam**" | A seam is defined as the place where the public interface lives (L101 repeats this), but L62 introduces seams that are private. By the definition, an internal seam cannot exist. | Define a seam in Feathers' sense and say the external seam is where the interface lives, or drop internal seams. | medium |
| L14 | "**Module**: anything with an interface and an implementation. Deliberately scale-agnostic: a function, class, package, or tier-spanning slice." | `skills/spec-driven/references/design.md` L90 | "**Modules**: the units of code (packages, files, functions) and the functional responsibility of each." | L12 says `design.md` supplies the base vocabulary and this file adds five terms. Yet it redefines Module more widely: a tier-spanning slice spans `design.md`'s modules and components. The two files use the same term with different meanings. | `design.md`'s meaning. This file should add only the five terms, as L12 says. | medium |
| L62 | "Depth is a property of the interface, not the implementation." | same file L100 | "**Depth** is a property of a **Module**, measured against its **Interface**." | The same property is assigned to two different owners. With L20 ("Depth: leverage at the interface") and L26 ("Leverage: what callers get from depth"), the definitions become circular. | One definition, in the glossary (L20). Drop L100. | low |
| L71-L80 | "1. **Accept dependencies, don't create them.** … `function processOrder(order, paymentGateway) {}`" | `skills/tdd/mocking.md` L8, L14, L27 | "A function receives each dependency it really uses as a typed parameter … never takes a parameter that exists only for tests, such as `sleep=`, `clock=`" | This file states the rule without qualification and gives an untyped example. `mocking.md` requires typed parameters (so does `design.md` L98: "Every signature carries types") and forbids injecting the clock, randomness or environment variables. A reader of this file alone may inject a clock or write untyped signatures. | `tdd/mocking.md`. Replace item 1 with a pointer to it. | low |
| L83 | "2. **Return results, don't produce side effects.**" | `skills/improve-codebase-architecture/SKILL.md` L33 | "Where have pure functions been extracted just for testability, but the real bugs hide in how they're called (no **locality**)?" | This file asks for interfaces shaped for testability. The caller skill treats pure functions extracted for testability as a smell. Neither states the condition that separates the two. | State the condition: return results unless the side effect is the behaviour (as `tdd/mocking.md` L84-L85 does). | low |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L97-L103 (59 w) | "A **Module** has exactly one **Interface** … **Depth** produces **Leverage** for callers and **Locality** for maintainers." | same file L14-L28 | paraphrase | The glossary (L14-L28). Delete Relationships. |
| L105-L109 (54 w) | "**Depth as ratio of implementation-lines…** … **\"Boundary\"**: overloaded with DDD's bounded context." | same file L12, L16, L20, L22, L62 | paraphrase | The glossary (the L16 Avoid list, L20, the L22 Avoid entry). Delete Rejected framings. |
| L22, the `Protocol` sentence (38 w) | "A `Protocol` sits at a seam only in the two cases `design.md` step 5 allows: where the core would otherwise depend…" | `skills/spec-driven/references/design.md` L102; same file L65; `skills/tdd/mocking.md` L43 | paraphrase | `design.md` step 5. Keep the one-adapter exception once, at L65 here. |
| L69-L81 (32 w) | "1. **Accept dependencies, don't create them.** … `const gateway = new StripeGateway();`" | `skills/tdd/mocking.md` L12-L25 | paraphrase | `tdd/mocking.md`, which carries the types and the runtime-facility exception. |
| L95, last sentence (18 w) | "The number of tests does not follow the number of methods: the Scenarios set how many tests exist." | `skills/tdd/SKILL.md` L39 | paraphrase | `tdd/SKILL.md` |
| L62, second sentence | "A module can have **internal seams** (private to its implementation) as well as the **external seam** at its interface, which is where tests go." | `skills/codebase-design/DEEPENING.md` L30 | paraphrase | This file (always loaded). Remove it from `DEEPENING.md`. |
| L65 | "**One adapter means a hypothetical seam. Two adapters means a real one.**" | `skills/codebase-design/DEEPENING.md` L29; `skills/improve-codebase-architecture/SKILL.md` L13 | paraphrase | This file. The other two should point here. |
| L63 | "**The deletion test.** Imagine deleting the module. If complexity vanishes, it was a pass-through." | `skills/improve-codebase-architecture/SKILL.md` L13, L37 | paraphrase | This file. `improve-codebase-architecture` keeps only the instruction to apply it. |
| L64 | "**The interface is the test surface.** Callers and tests cross the same seam." | `skills/codebase-design/DEEPENING.md` L35-L37; `skills/tdd/SKILL.md` L37, L47 | paraphrase | This file for the design principle; `tdd/SKILL.md` L47 for the testing rule. |
| L12 | "This skill adds five terms on top of it: depth, leverage, locality, seam and adapter." | `skills/tdd/SKILL.md` L53; `skills/improve-codebase-architecture/SKILL.md` L13; `skills/improve-codebase-architecture/HTML-REPORT.md` L111 | summary | This file. The callers should only name the skill. |
| L22, definition | "where a module's public interface lives, where callers and tests meet it" | `skills/tdd/SKILL.md` L47 | paraphrase | This file. |

The first five rows (201 words) could leave this file. In the remaining rows this file is the right home, and the repeats should leave the other files.

## 4. Serves no purpose

None found. The glossary terms are used by `DESIGN-IT-TWICE.md`, `HTML-REPORT.md` and `tdd/SKILL.md`. The "Going deeper" pointers (L111-L114) are what `improve-codebase-architecture` L75 relies on to reach the design-it-twice pattern. One side note: the description promises help to make code "AI-navigable", but the body never addresses that.

## Totals

- Words now: 979
- Words saved by shortening: 227
- Words that are covered elsewhere and could go from this file: 201
- Words that serve no purpose: 0
- Estimated words left: 551
