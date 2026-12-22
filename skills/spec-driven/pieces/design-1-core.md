# Design 1: The Core

Design says how the feature is built. A Full feature always gets a `design.md`. A Small feature gets one only when the change holds an architectural choice: a new pattern, a new component, or a choice between two structures.

## 1. Before the first design choice

**The phase-start block.** You ran `python3 {{SPEC_DRIVEN_DIR}}/scripts/phase_start.py design <feature>`. On a `STOP:` line, show it to the user and stop. The block lists the Decisions that bind the Areas of the feature's record. When the design touches a path outside those Areas, add the path to the record's `Areas` header and run the command again, so the Decisions that bind it are listed too. Every `Binding Decision:` line and every legacy decision that sets a rule for the code is a constraint the design conforms to. When what is best for this feature conflicts with one, either conform, or put the conflict to the user as one question that names the Decision ID. Never ignore an active Decision silently. An `Unreadable Grilling Record:` line sends you to [the read rule](../triggers/decisions.md).

**The spec and its record.** Read `spec.md` and the Grilling Record its `**Grilling Record**:` line links, with every Decision and the options the user rejected. A Decision marked `Decided by: user` is fixed: design within it. In a new session, load `grilling` and `domain-modeling` by name first.

**Business rules apart from the interface.** Code that holds a business rule (what a criterion says must be true) never lives in the code it is reached through: an HTTP route, a command line, a database client, a message broker. The rule gets a module of its own, with typed functions named in the glossary's terms; the route or adapter calls it and holds no rule. A rule or a fact about a glossary term belongs to the part that owns the term, and the code has one type for each term: no second type with a mapping between the two. This holds in the core and in the periphery alike: a peripheral part with logic of its own keeps that logic apart from its interface. The separation is part of keeping the code simple, so the simplicity rules below never argue against it: "single use" or "one caller" is no reason to put a rule into a route. Neither is an earlier Decision: if one seems to require it, quote its sentence and ask the user. The state a rule needs lives in an object that the interface creates and hands to the rule, never in module-level variables: a test then starts from a fresh object, and production code needs nothing for tests. When a rule moves out of an Interface file, all the state it reads and writes moves with it. A rule's failure is an error named in the glossary's terms, never a built-in error of the storage behind it (`KeyError`). A Scenario of a business rule is proven through that module; only a contract Scenario goes through the route.

**Use what the project already has.** Before you design a mechanism, check whether the framework or a library the project uses provides it (a status code declared on a route, a validator, a test client), and use that.

**The simplicity rules.** They hold for the design as for the code, for everything except that separation:

- Nothing beyond what was asked. Every addition names the need it serves.
- No abstraction for single-use code.
- No flexibility or configurability nobody asked for.
- No error handling for cases that cannot happen.
- Split a part only when it is reused elsewhere, a Scenario must test it alone, or its parts change for unrelated reasons.
- 200 lines that could be 50 are rewritten.

**Research.** When the design depends on technology nobody in the session has verified (a library, an API or a pattern this codebase does not use yet), open [research](../triggers/research.md).

**Concerns in the code you read.** While you read the areas the feature touches, raise a concern (fragile code, tech debt, a security risk, a performance bottleneck, a test gap) only when you can name a concrete case in this feature: who or what triggers it, and what goes wrong. A concern without a case leaves no trace. A named case is one question with two options: "handle it", with the simplest handling, which goes into `## Risks & Concerns`; or "accept the risk", which becomes a Decision in the record.

## 2. The design questions

A design choice that is the user's to make is a grill question, asked by the `grilling` rules: one per turn, with options and one recommendation that says what the answer binds. Ideas about how to build (a design pattern, a library, a code structure) are raised here, not in Specify.

**The Core question, always.** The spec's Problem Statement names the core: the part of the feature that answers its purpose, in the glossary's terms. List the business rules the criteria state, and map each to the module that will hold it and the interface it is reached through. Put this table to the user as one question, with your mapping as the recommendation, because it decides where the architecture goes and is hard to reverse:

```markdown
| Business rule | Module that holds it | Reached through | Its Scenarios are tested by calling |
| --- | --- | --- | --- |
| [the rule, in the glossary's terms] | [`path/module.py`: `typed_function(...)`] | [the route, command or adapter that calls it] | [`path/module.py`: the same function] |
```

The phase-start block lists the paths' Interface files. A file on that list never stands in the second column: when a rule sits in one today, the row names a new module, and keeping the rule where it is never appears as an option. The fourth column names the second column's module. The table holds business rules only: a wire contract is no row. Everything outside the core is periphery. Ask it and end the turn.

**The approach question, only with real alternatives.** When real alternatives exist, they are the options of one question, each with its trade-offs. Every option delivers the same feature within the spec's boundary; no option changes what is built. Wait for the answer before detailing components. When one approach is plainly right, take it and record it as a Decision marked `Decided by: agent`.
**A pattern, when it removes something.** Propose a design pattern, as a question, when it removes lines, files, concepts or cases compared with the direct approach, and say what it removes.

Write each question into the record's Session path as you ask it, as `domain-modeling` says.

Next: end the turn with the Core question; when the user confirms the Core, open [`design-2-write.md`](design-2-write.md).
