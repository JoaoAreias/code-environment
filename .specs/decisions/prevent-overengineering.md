# prevent-overengineering · Stop spec-driven from pushing plans toward overengineering

- **Date**: 2026-11-29
- **Started from**: `/spec-driven` in Claude Code, main session, branch `feat/prevent-overengineering`
- **Specs**: `prevent-overengineering`
- **Binds**: project
- **Areas**: `skills/`, `agents/`, `CONTEXT.md`, `README.md`
- **Status**: active

## Context

**Purpose**: every plan contains only what its purpose needs, settled through a domain-driven grill, so the line that is not needed stays unwritten, while static typing, deliberate architecture for the core and honest tests stay.

The user finds that spec-driven encourages overengineering: "the best line is the one not written." In another session, a research script the user had asked to be a fast prototype grew into a Large-scope plan with walk-forward validation, Romano-Wolf correction, a PTAX fallback, Source objects and injected test seams. That session's agent wrote a self-assessment and a draft "Complexity Budget" section. The user pasted both into this session as a reference starting point for the grill, not as the source of truth, and said they disagree with some of its ideas.

What the skill showed at the start:

- `skills/spec-driven/SKILL.md` (Auto-Sizing table) has the agent pick the scope. No step asks the user to confirm it, and the scope unlocks the sweep depth, the closure gate and the Design depth.
- `skills/grilling/SKILL.md:6` says "Interview me relentlessly about every aspect of this ... Walk down each branch of the decision tree". Nothing bounds the number of questions or asks whether an answer would change the result.
- `skills/spec-driven/references/specify.md:80` says "Challenge vagueness. Never accept fuzzy answers."
- `skills/spec-driven/references/specify.md:117`: at Large and Complex scope the sweep goes through all nine implicit-requirement dimensions and asks one question per turn about each one it cannot resolve.
- `skills/spec-driven/references/specify.md:203-215`: the Requirement Closure Gate is full at Large and Complex scope.
- `agents/spec-reviewer.md` (What to check, Verification) asks for missing failure-mode Scenarios; the only check against excess is one mention of Speculative Generality under Engineering Craft. `skills/spec-driven/references/finding-format.md` has no Finding type whose recommendation removes something.
- `skills/spec-driven/references/design.md:164-219`: the design template has Components with typed Interfaces, Data Models written as TypeScript `interface`s and an Error Handling Strategy table. Its Tips say "Interfaces first" and "Small components - If component does 3+ things, split it" (`design.md:252-254`).
- `skills/tdd/mocking.md:16-35`: "Designing for Mockability" makes dependency injection its first rule. This is the source of injected seams such as `transport=` and `sleep=` parameters. `skills/spec-driven/references/standards.md:76` only says mocks belong at system boundaries.
- `skills/spec-driven/references/coding-principles.md` (Simplicity) already says "No features beyond what was asked" and "No abstractions for single-use code", but it is read only at Execute, after the plan is already large.
- `skills/spec-driven/references/standards.md` (Smell Baseline) already lists Speculative Generality.
- `skills/grilling/SKILL.md` ("Say what each decision binds") makes every recommendation state its binding; nothing argues against `project`.

Forces and constraints:

- The user works alone with an agent on small local projects and in teams on large shared work repos, across opencode, Claude Code and omp.
- Approving a planning artifact is provisional; only an explicit Execution Approval authorizes building (`docs/adr/0001-only-execution-approval-authorizes-building.md`).
- Vendored skills are starting points the user edits freely.
- Active project Decisions in `.specs/decisions/grill-in-spec-driven.md` govern this area (the grill inside Specify, one question per turn, mandatory Tasks, Design at Medium scope and above).

Outside sources used:

- The other session's self-assessment and draft "Complexity Budget" section, pasted by the user into this session on 2026-11-29 (not committed anywhere).
- `~/Downloads/MBA-Arquitetura_de_software.pdf` ("Fundamentos de Arquitetura de Software", Full Cycle MBA slides, 49 pages), read 2026-11-29, outside the repository. Used for Q11 onward: architecture as the relation between business goals and constraints and the components and their responsibilities; only the public side of an element's interface is architectural, private implementation details are not (Bass, Clements, Kazman); the three structures (component-connector, modules, allocation); Middle Out (the core and business rules get the best architecture possible, peripheral and supporting parts need not carry the same weight, for all three structures); fitness functions; kinds of coupling (Nygard), afferent and efferent coupling and instability (Martin); Postel's law; Lehman's law that complexity grows unless explicit effort reduces it.

## Session path

Each question was asked alone, with a recommendation, and answered before the next.

### Q1 · How should the skill know how much rigor a feature deserves?
- **Options**: (a) Simplicity is the default, with no mode: every phase starts from the smallest plan that meets the stated need, and every addition (a requirement, a type, a guard, a Scenario, a review Finding that adds something) must name the need it serves, in the user's words or in an existing criterion. (b) Add a complexity class, Prototype or Production, asked first and set beside scope, with a lean and a full variant of each phase (the other session's proposal). (c) Fold it into scope: the user confirms the scope, the scope alone sets the rigor, and a prototype is Small or Medium by definition.
- **Recommended**: (a), binds the project. A mode is itself extra machinery: every phase would get two variants to maintain, and "Production" would become today's "do everything" setting again. A need test works at any scope and removes the failure where options were recommended for being "more rigorous" rather than needed. Whether the user confirms the scope is a separate question.
- **Answer**: (a). → D-prevent-overengineering.1

### Q2 · What counts as a need that justifies adding something to the plan?
- **Options**: (a) A need the user stated, or one an existing criterion, Repo Standard or active Decision already requires; a need the agent suspects but nobody stated (for example idempotency for a webhook) is raised as a question for the user and never added as a default. (b) Only what the user said, word for word; existing criteria and Repo Standards do not count unless the user repeats them. (c) What the user stated plus needs the agent infers from the domain, recorded as `Decided by: agent` (close to today's behavior).
- **Recommended**: (a), binds the project. (b) ignores rules that are already decided; (c) is today's behavior, where the agent invents requirements and records them as its own defaults. With (a) the agent can still raise a real production risk, but only the user turns it into scope.
- **Answer**: (a). The user added: the agent should also raise questions about design patterns that would simplify a part of the job in that particular feature. → D-prevent-overengineering.2, D-prevent-overengineering.3

### Q3 · When does a pattern count as simplifying, so the agent may propose it?
- **Options**: (a) It must remove something compared with the direct approach (lines, files, concepts or cases to handle), for example a lookup table instead of an if-chain, an existing library call instead of hand-written code, or one generic function instead of three near-copies; each proposal says what it removes, concretely ("about 40 lines and 2 functions fewer"); a pattern that adds a layer for flexibility never qualifies. (b) Any well-known pattern that fits the problem, proposed whenever the agent recognises the shape; the user judges whether it is simpler. (c) Only reuse: an existing capability in the codebase, the standard library or an installed dependency; no structural patterns.
- **Recommended**: (a), binds the project. (b) brings overengineering back under the label of patterns; (c) is safe but misses simplifications that are not reuse, such as the lookup table. Under (a) the proposal carries the burden of proof: if it cannot name what it removes, it is not asked.
- **Answer**: (a). → D-prevent-overengineering.4

### Q4 · What happens to the implicit-requirement sweep?
- **Options**: (a) It becomes a private checklist: the agent scans the nine dimensions silently at every scope and asks about a dimension only when it can name a concrete risk in this feature (D-prevent-overengineering.2); the spec loses the sweep table and its `N/A` rows; the Spec Reviewer stops re-checking `N/A`s but can still raise an evidenced risk. (b) Delete the sweep; production risks surface only if the user or a reviewer raises them. (c) Keep the sweep tiered by scope, require every sweep question to name a concrete risk, and keep the table with its `N/A` rows.
- **Recommended**: (a), binds the project. The nine dimensions are a useful memory aid for production code; the damage comes from treating them as a form where each dimension becomes a question and each row a requirement. (c) still makes the agent write nine rows for a research script.
- **Answer**: the user asked what (a) would look like. The agent showed draft text replacing `specify.md:115-121` (a private "Risk check": name the case, who or what triggers it and what goes wrong, or move on; a named case becomes a grill question with "handle it" and "accept the risk"; only "handle it" becomes a criterion), the edits that come with it (sweep table out of the spec template, sweep column out of the `SKILL.md` scope table, the reviewer's `N/A` re-check removed), and two examples: a research script that gets one question (an API rate limit, solved by bulk requests) instead of nine rows, and a payment webhook that gets three questions (duplicate delivery, partial failure, unsigned requests). It named the cost: nothing on disk proves the check ran. The question was asked again with the same options.

### Q4 · What happens to the implicit-requirement sweep? (second round)
- **Options**: (a) A private checklist; the agent asks only about concrete cases, as shown. (b) Delete the sweep. (c) Keep it tiered by scope, every question naming a concrete risk, with the table and its `N/A` rows.
- **Recommended**: (a), binds the project. The script gets one question instead of nine rows, and the webhook still gets the three questions that matter.
- **Answer**: (a). → D-prevent-overengineering.5

### Q5 · Which questions does the Specify grill ask?
- **Options**: (a) Only questions whose answer changes the result (what is built, what it outputs, or what the user will decide from it); the agent settles every other branch with the simplest rule (a missing value, an empty group) and lists those defaults one line each at the shared-understanding check, so the user can override any in one reply; "Challenge vagueness" is narrowed to vagueness that changes the result; no numeric cap. (b) The same filter plus a fixed cap per scope (for example Small 3, Medium 8, Large 15), switching to "decide the rest" when the cap is hit. (c) Keep today's grill and rely on the user saying "you decide" or "decide the rest".
- **Recommended**: (a), binds the project. A cap is arbitrary: it cuts a Large feature short when every question matters and still lets a Small one spend its questions on trivia. The filter targets the real waste, and the one-line defaults keep the user in control without costing turns. (c) puts the burden on the user, which is what failed in the other session.
- **Answer**: (a). → D-prevent-overengineering.6

### Q6 · Where does the result-changing filter (D-prevent-overengineering.6) live?
- **Options**: (a) In `specify.md` and `design.md` as an explicit override of `grilling`'s "every aspect"; `grilling` stays relentless for `/grill-with-docs`. (b) In `skills/grilling/SKILL.md` itself, so every grill in every skill asks only result-changing questions. (c) In `grilling` as an option the caller switches on; spec-driven switches it on, `/grill-with-docs` leaves it off.
- **Recommended**: (a), binds the project. It changes only the flow that produced the overengineering and leaves the thorough grill alone; (c) adds a switch to maintain; (b) changes tools that did not cause the problem.
- **Answer**: (b). The user said that agents usually grill them a lot on unimportant matters and give little attention to what usually matters, so the filter should help every grill ask better questions, not only spec-driven's. → D-prevent-overengineering.7

### Q7 · How does the grill find out what matters most and give it the attention?
- **Options**: (a) A ranked map confirmed by the user: before the first real question, the agent shows the 3 to 7 decisions it thinks matter most, ranked by how much they change the result and how hard they are to reverse, and asks whether the ranking is right and anything is missing; high-ranked branches get depth, low-ranked ones become defaults. (b) The same ranking kept private: asked highest first, never shown. (c) No ranking: the D-prevent-overengineering.6 filter is enough and the order stays dependency-only.
- **Recommended**: (a), binds the project. The failure is the agent's sense of importance; a private ranking carries the same blind spot, and showing the map costs one turn where the user can say "you missed X".
- **Answer**: none of them. The user said the agent must be really clear on why the thing is being built, and ask clarifying questions when that is not clear. It should then ask the questions that directly affect this purpose. Hard-to-reverse decisions and ideas for improvement should also be grilled; menial details should not. → D-prevent-overengineering.8; D-prevent-overengineering.6 rewritten.

### Q8 · What counts as an "idea for improvement" the grill may raise?
- **Options**: (a) An idea that serves the stated purpose better at the same or lower cost: a simpler approach (D-prevent-overengineering.4), dropping a requirement that does not serve the purpose, a cheaper way to the same answer; an idea that adds a capability is mentioned in one line as deferred and never grilled. (b) Any idea that serves the purpose better, new capabilities included, each naming what it adds; the user decides. (c) Only simplifications: D-prevent-overengineering.4 patterns and cuts.
- **Recommended**: (a), binds the project. It keeps the grill open to good ideas ("one split answers your question instead of walk-forward") while blocking the main way scope grows; (b) invites "while we're here" features into every grill; (c) misses improvements that are neither patterns nor cuts, such as a cheaper data source.
- **Answer**: (a). → D-prevent-overengineering.9

### Q9 · How do the reviewers push back on overengineering?
- **Options**: (a) A new dimension, Simplicity, in both reviewers' dimension tables, always marked `assessed`; it raises Findings for any type, parameter, module, abstraction, guard, Scenario or process step that serves no need (D-prevent-overengineering.2) and for options chosen as "more rigorous" with no need; its recommendation removes or merges something; every additive Finding in any dimension must cite a need or a concrete failure case; a Finding resolvable by adding or by removing offers the removal. (b) The same checks folded into Engineering Craft and Practical Judgment, no new dimension. (c) Only constrain additive Findings with the need test; no removal checks.
- **Recommended**: (a), binds the project. Speculative Generality already sits inside Engineering Craft (`agents/spec-reviewer.md`) and did not fire in the other session; a dimension of its own forces a status line in every report. (c) stops growth but never shrinks a plan.
- **Answer**: (a), and Simplicity can also recommend a design pattern or a refactoring when implementing it simplifies the design or removes more code than it adds. → D-prevent-overengineering.10, D-prevent-overengineering.11

### Q10 · In a Change Review, which code may Simplicity recommend refactoring?
- **Options**: (a) Only code the Change adds or modifies; a larger refactoring of existing code that would simplify the Change is reported in one line as a deferred idea, not as a Finding to fix now. (b) The Change plus the code it directly calls or extends, when the refactoring makes the Change smaller. (c) Any code, as long as the refactoring removes more than it adds.
- **Recommended**: (a), binds the project. It resolves the conflict with `coding-principles.md` (Surgical Changes: "Don't refactor things that aren't broken"): a fix Ticket from a Change Review should make the Change smaller, not start a codebase cleanup; "directly calls" in (b) can reach most of a module; the deferred note keeps the idea. It does not apply to the Spec Review, where the whole plan is in scope.
- **Answer**: agreed, (a). → D-prevent-overengineering.12

### Q11 · What does `design.md` become?
- **Options**: (a) A short core with everything else included only when needed: an approach overview tied to the purpose, a list of new or changed modules and functions with signatures and run order, reuse rows only for "New" items, and the Decision links; Data Models, Error Handling, Integration Points and Risks only when a criterion or named risk needs them; "Interfaces first" and "split at 3+ things" removed from the Tips, replaced by a plain-by-default rule (plain functions in flat modules, no new class, config object, custom exception or injected parameter unless a criterion needs it; the caller passes real objects). (b) Keep the template and add the plain-by-default rule. (c) Two templates: lean for Medium, full for Large and Complex.
- **Recommended**: (a), binds the project. The empty sections and the counting tip pull in structure; a rule on top of the form, as in (b), fights it; (c) brings back the prototype/production split rejected in Q1, tied to scope.
- **Answer**: the user asked for a better explanation of the "split at 3+ things" tip, both as it is and under (a). The agent explained that the tip (`design.md:254`) counts "things", so the FX script's download step (build the URL, fetch, parse, write a CSV) splits into four components with Interfaces, a reuse row each and a `Rate` type to pass data between them, which is roughly how the other session got Source objects; under (a) the step is one line in a function list, and the agent offered to replace the tip with reason-based splitting (split only when a part is reused elsewhere, a Scenario must test it alone, or the parts change for unrelated reasons). The question was asked again with the same options.

### Q11 · What does `design.md` become? (second round)
- **Options**: (a) The short core as above, plain functions by default, and the 3+ tip replaced by the reason-based split rule. (b) Keep the template and add the plain-by-default rule. (c) Two templates by scope.
- **Recommended**: (a), binds the project, for the same reason as before.
- **Answer**: none of them. The user agrees Design must be simplified but does not like (a). They like type hints and believe static typing gives a project stability and confidence. They think it is good practice to think about the modules, the components, the connectors and the allocations. They pointed to `~/Downloads/MBA-Arquitetura_de_software.pdf` as the way they would like the skill to behave. → D-prevent-overengineering.13, D-prevent-overengineering.14

### Q12 · How does Design decide how much architecture each part gets?
- **Options**: (a) Middle Out, anchored on the purpose: Design names the core (the part that answers the purpose of D-prevent-overengineering.8), and naming it is one grill question because it is hard to reverse; the core gets typed public interfaces, explicit connectors and a deliberate coupling direction; the periphery gets one typed line per module or function, wired the simplest way; only the public side is written down. (b) The same depth for every part: typed signatures and a place in all three structures, nothing more elaborate. (c) Agent judgment case by case, no core/periphery rule.
- **Recommended**: (a), binds the project. It is the reference deck's own answer (Middle Out, slides 24-27; only the public side is architectural, slide 13), and it makes "simplify" checkable: periphery written with core-level structure becomes a Simplicity Finding. The agent showed a sketch `design.md` for the FX backtest with a typed core (`run_backtest`), one-line peripheral modules, a connector diagram and a one-line allocation.
- **Answer**: (a). The user added that the skill should follow Postel's law. → D-prevent-overengineering.15, D-prevent-overengineering.16

### Q13 · Where and how far does "liberal in what you accept" apply?
- **Options**: (a) At connectors to the outside, and only where tolerance costs no extra code: incoming data from external systems, files and users tolerates unknown fields, absent documented optional fields, whitespace and field order; no handling is built for variants nobody has seen (that needs a stated need, D-prevent-overengineering.2); outputs follow the contract exactly; calls between the project's own modules stay strict and type-checked (D-prevent-overengineering.13). (b) At outside connectors, including normalisation of plausible variants (alternative formats, case, encodings) nobody has seen yet. (c) Everywhere, internal module calls included.
- **Recommended**: (a), binds the project. It keeps the law's real benefit (a provider adding a field does not break you) while keeping D-prevent-overengineering.2; internal calls need no tolerance because the type checker enforces their contract.
- **Answer**: (a). → D-prevent-overengineering.16 completed.

### Q14 · What does `skills/tdd/mocking.md` say about designing for tests?
- **Options**: (a) A function takes as a typed parameter only what it really uses (the HTTP client), never a parameter that exists only for tests (`sleep=`, `clock=`, `transport=`, `now=`); tests build the real object with a test double inside (`httpx.AsyncClient(transport=MockTransport(...))`) or patch the boundary with the test framework; the SDK-style wrapper section is removed, since a wrapper per endpoint is a peripheral layer D-prevent-overengineering.15 gives no weight. (b) Keep dependency injection as written, drop the SDK-style section. (c) Remove all guidance on designing for mockability; tests patch what they need.
- **Recommended**: (a), binds the project. Passing the real client in is still dependency injection, the honest kind; (a) bans only parameters that serve the test; (c) loses the rule that keeps code from building its clients internally.
- **Answer**: the user asked what (b) would look like. They fear tests that mock objects and then test the mocks; they like dependency injection but think it was badly implemented in the other session. The agent showed that under (b) the rule "pass external dependencies in", together with "Time/randomness" as a boundary (`mocking.md:3-8`), produces `download_rates(url, *, transport=None, sleep=asyncio.sleep)`: the function still builds its own client, injects hooks, and the test asserts `sleeps == [1, 2]`, which tests the mock. Under (a) the function takes `client: httpx.AsyncClient`, the test builds the client on a `MockTransport` and asserts the resulting DataFrame value. The agent proposed adding one rule to (a): a test asserts on the outcome, never on what a double received, unless the outcome itself is a message sent outside. The question was asked again.

### Q14 · What does `skills/tdd/mocking.md` say about designing for tests? (second round)
- **Options**: (a) Dependency injection of real dependencies only (typed parameters for what the function really uses; no test-only parameters; doubles at the wire inside the real object), plus the outcome rule, and the SDK-wrapper section removed. (b) Keep the current dependency-injection rule and drop the SDK section. (c) Remove all guidance on designing for mockability.
- **Recommended**: (a), binds the project. It keeps the dependency injection the user likes and closes both holes the example showed: injected hooks and assertions on mocks.
- **Answer**: (a). → D-prevent-overengineering.17, D-prevent-overengineering.18

### Q15 · Who sets the scope?
- **Options**: (a) The agent proposes a scope with one line of reasoning tied to the purpose and the user confirms or corrects it; the agent may lower it later on its own, but raises it only by asking, as a hard-to-reverse question. (b) The agent decides and states the scope in its first message; the user corrects it only if they notice. (c) The user sets it unprompted; the agent never proposes one.
- **Recommended**: (a), binds the project. Scope sets how much process a feature gets (Design required, the approach question, closure-gate depth, Ticket granularity), so it is a hard-to-reverse decision of the kind D-prevent-overengineering.6 grills; down-freely, up-only-by-asking prevents a silent "Large".
- **Answer**: (a), but the agent cannot lower it either: every change after the user confirms or corrects the scope must be asked. → D-prevent-overengineering.19

### Q16 · Shared-understanding check (first attempt)
- The agent summarised D-prevent-overengineering.1 to .19 and listed defaults for the branches never asked: (A) `grilling` recommends the simplest option meeting the need, and "more rigorous", "more robust", "best practice", "future-proof" are not needs; (B) Binds defaults to `feature`, `project` only when a named future feature must follow; (C) the spec's Problem Statement states the purpose and Design names the core from it; (D) spec sections required by `validate_spec.py` stay, Goals, Success Criteria, Edge Cases and References only with content; (E) the closure gate stays, scope-tiered; (F) Data Clumps and Primitive Obsession are judged only in the core; (G) `coding-principles.md` Simplicity is also loaded at Design; (H) inline edits plus one Critical Rule in `SKILL.md`, no new reference file; (I) Speculative Generality moves into Simplicity, `finding-format.md` and `prep_review.py` get nine dimensions, old eight-dimension reports stay valid; (J) deferred to Out of Scope: voiding Execution Approval on post-approval plan edits, fitness functions and coupling metrics from the deck, a prototype mode; (K) Tasks, Tickets, Execute, the Verifier and lessons unchanged. It proposed scope Medium (about 12 prompt files across `spec-driven`, `grilling`, `tdd`, `agents/`, plus `skills/spec-driven/scripts/prep_review.py`, which lists the review dimensions).
- **Answer**: not confirmed. The user asked to grill default J, because they think coupling is also a concern here.

### Q17 · How does the skill handle coupling?
- **Options**: (a) Design states coupling deliberately for the core only, in words, with no metrics: for each connector touching the core, the kinds of coupling it creates (operational, development, semantic, functional) and the dependency direction (periphery depends on core, never the reverse); an abstraction (a `Protocol`, an interface) only where the core would otherwise depend on an outside system or volatile periphery; Simplicity Findings cover incidental coupling and abstractions that decouple parts that never change separately. (b) (a) plus a `graph_queries.py` fan-out/instability command (Martin's I = Ce / (Ca + Ce)) used by reviewers as a fitness function. (c) Keep coupling deferred; Middle Out and Simplicity cover it implicitly.
- **Recommended**: (a), binds the project. Coupling becomes a visible, grillable design decision where it matters, without a script and metric to maintain; (b) only pays if coupling problems slip past a reading of the design; (c) leaves the core-to-periphery direction unstated. Fact noted: `graph_queries.py callers NAME` already counts fan-in; nothing counts fan-out.
- **Answer**: (a). → D-prevent-overengineering.20

### Shared-understanding check (second attempt)
- The agent restated default J with coupling removed from it (now D-prevent-overengineering.20): deferred to Out of Scope are voiding Execution Approval on post-approval plan edits, fitness functions and coupling metrics, and a prototype mode. Defaults A to I and K stood as first listed, and the scope proposal stood at Medium.
- **Answer**: "Yes". The user confirmed shared understanding, the Medium scope and defaults A to K unchanged. → D-prevent-overengineering.21 to D-prevent-overengineering.30
- Correction found while writing the spec: default I said `skills/spec-driven/scripts/prep_review.py` lists the review dimensions. It does not; it only names Truthful Reporting once (`prep_review.py:465`). The dimension list lives in `skills/spec-driven/references/finding-format.md`, `agents/spec-reviewer.md` and `agents/change-reviewer.md`, so no script changes. D-prevent-overengineering.30 is written to the facts.

### Design (2026-11-29)
- No question was asked. The approach was plainly right (inline edits, D-prevent-overengineering.29). One agent decision was recorded. → D-prevent-overengineering.31

### Spec Review SR1 grill (2026-11-29)
- **SR1-F1** (the plan contradicts D-grill-in-spec-driven.29 and .14 without rewriting them). Options: (a) accept, with a new Task in K2 that rewrites both in place with `Changed` lines; (b) accept, inside T4; (c) reject. Recommended (a): the rewrite rule already exists, and a separate Task keeps commits to one file. **Answer**: (a).
- **SR1-F2** (D-prevent-overengineering.23 creates a second Binds test that would hide project rules). Options: (a) accept and remove D-prevent-overengineering.23 and GRL-04, keeping the existing Binds test; (b) accept and sharpen the existing test with a counter-example; (c) reject. Recommended (a): the other session misapplied the existing test, which is right. **Answer**: agreed, (a). → D-prevent-overengineering.23 rewritten
- **SR1-F3** (`specify.md` keeps its own ask-everything rules). The user asked why the plan does not touch `specify.md`'s interview rules and asked for an audit of `specify.md` against `grilling/SKILL.md`. The agent found nine divergences (listed in the report's Grill notes). Options: (a) accept: `specify.md` defers to `grilling` and keeps only spec-specific steps; (b) fix only the contradictions and keep aligned copies; (c) reject. Recommended (a). **Answer**: the user said `integrate-skills` was meant to unify them and did not; Specify should use `grilling`, and their core must match; `grilling` may leave out coding-specific steps because it also serves non-coding sessions. They added that agents keep forgetting the `domain-modeling` rules and `CONTEXT.md`. → accept, recorded in the report
- **Domain-modeling follow-up to SR1-F3**: how to make the `domain-modeling` duties part of every turn. Options: (a) one after-answer routine owned by `domain-modeling`, called from `grilling`'s loop, with a one-line receipt per turn; (b) the same without the receipt; (c) only make `specify.md`'s glossary bullet more prominent. Recommended (a), citing this session: "Need", "Core" and "Periphery" were settled at Q2 and Q12 but written to `CONTEXT.md` only after shared understanding. **Answer**: none of them. The agent should read the glossary first, the questions should model the domain they talk about, and the whole planning and grilling for a spec should be tied to domain-driven design.

- **Domain-driven design scope**: what "tied to domain-driven design" includes. Options: (a) strategic DDD drives the grill and the plan (read `CONTEXT.md` first, state the purpose in its terms, questions model concepts, relationships, invariants and lifecycles, terms written to the glossary as they are settled, the core is the core domain, every criterion, Scenario, module and test uses the glossary's terms), with tactical patterns (Aggregates, Value Objects, Repositories, Domain Events) only under the need test; (b) strategic DDD plus tactical patterns by default for the core domain; (c) shared language only, no modeling questions. Recommended (a), with the FX example (questions about what a *Rate*, *Strategy* and *Backtest* are; no `Rate` Value Object class without a need). **Answer**: agreed, (a). → D-prevent-overengineering.32, D-prevent-overengineering.33

- **SR1-F4** (the duty to add a failure-mode Scenario wherever a dimension applies survives in `specify.md:199`, `standards.md:86`, `spec-reviewer.md:46`, `change-reviewer.md:55` and `finding-format.md:60`). Options: (a) accept and delete the duty, since a handled risk is already a criterion that needs a Scenario; (b) accept and reword each line to "where the risk check answered 'handle it'"; (c) reject. Recommended (a). **Answer**: do not delete the checks. They should check the Grilling Records to see whether the risk was already accepted, and otherwise flag it for grilling. → D-prevent-overengineering.34

- **SR1-F5** (no order between the Redundant Feature question, the purpose and the scope). Options: (a) Redundant Feature, purpose, scope, then the domain questions; (b) Redundant Feature, purpose, the domain questions, and the scope as the last question before the shared-understanding check; (c) purpose first, with the Redundant Feature question folded into it. Recommended (b): with the sweep gone, nothing in the grill uses the scope, and a scope sized from the modeled domain is less likely to be wrong. **Answer**: (b). → D-prevent-overengineering.19 rewritten

- **SR1-F6** ("core" has no meaning where no design names one). Options: (a) the grill names the core domain in the glossary's terms for every spec and records it in the Problem Statement, Design maps it to modules, and without any named core the two type-adding smells are not raised; (b) the same, but without a named core the whole Change counts as core; (c) the core stays a Design concept and the smells are not raised without a design. Recommended (a): it follows from D-prevent-overengineering.33 and leaves only the `--no-spec` case. **Answer**: (a). → D-prevent-overengineering.15, .24, .27 rewritten

- **SR1-F7** (GRL-03's "not needs" list conflicts with D-prevent-overengineering.2 when the user says the words). Options: (a) the words are not a justification the agent may use, and when the user uses them the agent asks for the concrete case, whose answer is the need; the glossary lists the same five words; (b) the words are never needs, even from the user; (c) reject. Recommended (a): stated needs stay authoritative and the vague word becomes one useful question. **Answer**: (a). → D-prevent-overengineering.22 rewritten

- **SR1-F8** (`implement.md:185` says call assertions and state assertions "may both be needed"). The user did not understand the first two framings; the agent restated it plainly. The user explained the intent of Q14: test behaviour, not implementation; they want tests and coverage, but tests must not assert configs or call a mock for the sake of coverage; real tests test real code. Options: (a) rewrite D-prevent-overengineering.18 to that principle and add one Task that puts it into `implement.md`; (b) the same with adjusted wording; (c) leave `implement.md` alone. Recommended (a). **Answer**: (a), and tests that break and do not follow these rules should be removed. → D-prevent-overengineering.18 rewritten, D-prevent-overengineering.35

- **SR1-F9** (the Assumption to run `render-adapters.js` contradicts D-prevent-overengineering.31). Options: (a) accept and delete the row; (b) reject. Recommended (a). **Answer**: (a).

- **Audit item 4 of SR1-F3** (`specify.md:98` bans architecture, library and code-structure questions, while `grilling` will propose simplifying patterns and cheaper approaches). Options: (a) split by kind: Specify raises improvements that change what is built (drop a requirement, a cheaper data source, an existing capability), and patterns, libraries and code structure wait for Design, which runs the same `grilling` core; `specify.md` keeps line 98 as a spec-specific ordering rule and says why; (b) anywhere: Specify may raise a pattern or library as soon as it sees one, and line 98 goes; (c) Design only, for every improvement. Recommended (a): choosing how to build before the domain and behaviour are settled is guessing, and only Specify can drop a requirement. **Answer**: agreed, (a). → D-prevent-overengineering.36

### Spec Review SR2 grill (2026-11-29)
- **SR2-F1** (`domain-modeling` keeps an unfiltered "invent scenarios that probe edge cases" rule; the spec's claim that it loads `grilling` is false; GRL-07 restates its glossary-writing duty). Options: (a) a new Task bounds `domain-modeling`'s scenario habit by `grilling`'s filter and states the split of ownership, GRL-07 points to `domain-modeling` for recording, the Out of Scope row is corrected; (b) leave `domain-modeling` unchanged and correct the row; (c) reject. Recommended (a). The user asked for elaboration; the agent showed the habit table (four habits unchanged, "Discuss concrete scenarios" bounded), the reworded GRL-07 paragraph, and the FX example (the Rate's closing-versus-average boundary is asked; holidays become a default). **Answer**: (a). → D-prevent-overengineering.37

- **SR2-F2** (DES-04 allows a `Protocol` at the core's edge, but TST-02 names only three placements for a test double; `codebase-design/DEEPENING.md:29` counts the test adapter as a reason for a port). Options: (a) allow a simple fake of the core's own interface, and edit `DEEPENING.md:29` so a test alone never justifies a port; (b) allow the fake and leave `codebase-design` out of scope; (c) forbid fakes of the core's interface. Recommended (a). **Answer**: the user said the testing rules are not nailed down: what may be mocked depends on what is tested. Example: `GenerateInvoices` uses `ContractRepository` (reads contracts from a database); testing `GenerateInvoices`, it is natural to mock the repository.
- **SR2-F2, which collaborators a test may replace**. Options: (a) Middle Out decides: a core test may fake periphery, other core code runs for real; (b) anything passed as a parameter may be faked; (c) only true outside systems may be faked. Recommended (a). **Answer**: not quite. If `MakePayment` is also core, a test must not actually pay anyone. Every test must be tied to one piece of core functionality, and everything outside that functionality is mocked.
- **SR2-F2, the rule restated**. The agent restated: the functionality under test runs for real, everything outside it (database, gateway, clock, other core functionality) is faked, and the test checks the output or, when the behaviour is an outgoing message, what the fake received. It named the consequence that flows across core functionality would go untested, and proposed that the Scenario draws the line. Options: (a) the Scenario defines the functionality under test: what its behaviour includes runs for real, everything outside it is faked; this replaces the three placements of D-prevent-overengineering.17; (b) tests always cover exactly one function or class, flows are not tested together; (c) adjust. Recommended (a). **Answer**: (a). → D-prevent-overengineering.17, .18 rewritten

- **SR2-F2, typing faked dependencies**. With static typing (D-prevent-overengineering.13), a fake must satisfy the parameter's type, but D-prevent-overengineering.20 allows an abstraction only toward an outside system. Options: (a) a small structural `Protocol` per dependency a test fakes, listing only the methods the caller uses; D-prevent-overengineering.20 widened to allow it; `DEEPENING.md:29` stays, since the test fake is a real second adapter; (b) concrete types with fakes that subclass the real class; (c) relaxed typing (`Any`, `cast`) on faked parameters. Recommended (a). **Answer**: (a). → D-prevent-overengineering.20 rewritten

- **SR2-F3** (D-prevent-overengineering.26, the Consequences and the Out of Scope row call the closure gate and Execute unchanged, though SPC-07 and T9 change them). Options: (a) accept and correct the wording, with a `Changed` line on .26; (b) reject. Recommended (a). **Answer**: (a), and accept all wording fixes. The agent took SR2-F5 (two always-read rules still allow claiming a rule-breaking test) and SR2-F6 (the record's Areas omit the grill skills) as wording fixes under that answer. → D-prevent-overengineering.26 rewritten

- **SR2-F4** ("core" means the glossary's per-feature part or DDD's core domain). Options: (a) the part of this feature that answers its purpose, named in the domain's terms, usually in the core domain when the feature touches it, so every feature has a core; (b) the business's core domain, so a feature in a supporting or generic area has no core. Recommended (a), with the CSV-export example. **Answer**: (a). → D-prevent-overengineering.15, .24, .33 rewritten

### Verifier round 1 follow-up (2026-11-29)
- The Verifier passed all 35 Scenarios but listed inconsistencies, and the batch workers had reported more. The user asked why they were not flagged and said they must be fixed. The agent explained that the plan applied the SR2 test rule only to the files it already listed and never searched every file that states a test rule, and that it held the workers' reports back until the end. It then searched every skill and agent file for test-double rules, read each hit, and listed the fixes: `tdd/SKILL.md` and `tdd/tests.md` still ban mocking internal collaborators and asserting calls; `change-reviewer.md` says a deleted test must have been unclaimed; clocks are faked through a `Protocol` in `standards.md` and `implement.md` but patched in `mocking.md`; "scope" has two meanings in `specify.md`; and leftover wording in `SKILL.md`, `finding-format.md`, `implement.md` and `specify.md`.
- **How a test controls time**. Options: (a) time is an outside dependency: code receives a small `Clock` `Protocol` and the test passes a fake clock; (b) time is patched with the test framework, and clocks leave the list of faked dependencies. Recommended (a), the same rule as `ContractRepository` and `MakePayment`. The user asked what this meant and why it mattered; the agent showed the "contracts active today" example and the two contradicting lines. **Answer**: the user would not care to patch this kind of thing, but it has to be consistent with the rest of the rules. → D-prevent-overengineering.38 (option (a), the consistent one)
- The agent decided the "scope" naming itself, as a menial detail settled for consistency, and told the user: "scope" keeps meaning the Small, Medium, Large or Complex size, and the feature's boundary is called its boundary. → D-prevent-overengineering.39

### Spec Review SR3 grill (2026-11-29)
- **SR3-F1** (D-prevent-overengineering.38 makes time a `clock: Clock` dependency, while D-prevent-overengineering.17 and the verified TST-01 ban `clock=` and `now=`). Options: (a) keep D-prevent-overengineering.38, define a test hook by its purpose, rewrite D-prevent-overengineering.17 and amend TST-01; (b) reverse D-prevent-overengineering.38: time is patched with the test framework and clocks leave the faked-dependency lists. Recommended (a). **Answer**: the user asked why time is being passed in at all: they had said they wanted it mocked. The agent had misread the earlier answer ("the type of thing I would not care to patch, but it must be consistent") as asking for a passed-in clock. → (b); D-prevent-overengineering.38 rewritten

- **SR3-F1, reopened**: the user said F1 was not settled: they wanted time mocked and fitting the rest of the rules, and the agent should have grilled how it fits. The agent explained that D-prevent-overengineering.17 and .18 pass in and fake whatever lies outside the behaviour under test, while mocking time is a different mechanism, and that randomness, sleeping and environment variables behave like time. Question: where is the line between "pass in and fake" and "mock with the test framework"? Options: (a) split by what the thing is: collaborators (repositories, gateways, HTTP clients, other core services) are passed in as typed dependencies and faked; runtime facilities (the clock, sleeping, randomness, environment variables) are read directly and mocked with the test framework, never passed as parameters; both are outside the Scenario's line; (b) mock everything with the test framework, collaborators included; (c) only time is mocked, everything else passed in. Recommended (a). **Answer**: agreed, (a). → D-prevent-overengineering.38 rewritten

- **SR3-F2** (D-prevent-overengineering.39 binds every skill, but K6 changes only `specify.md`; `implement.md` and `change-reviewer.md` use "scope" for the boundary in established phrases). Options: (a) narrow the rule: "the scope" as a noun on its own means the size, established phrases keep their everyday meaning, only "Keep the scope fixed" changes; (b) apply the rule everywhere with one or two more Tasks. Recommended (a). **Answer**: (a). → D-prevent-overengineering.39 rewritten

- **SR3-F3** (the `CONTEXT.md` Grandfathered Test definition still says a touched test is claimed or treated as Unclaimed, against D-prevent-overengineering.35). Options: (a) accept with one small Task adding the removal clause, and note in Related that D-prevent-overengineering.35 narrows ADR 0002; (b) reject. Recommended (a). **Answer**: (a).

- **SR3-F4** (the index row, the Consequences, `design.md:23` and `spec.md:341` describe superseded choices). Options: (a) accept as a wording fix with no Task; (b) reject. Recommended (a). **Answer**: (a).

### K6 worker follow-up (2026-11-29)
- After K6, the worker reported further inconsistencies, and the agent checked each against the files before raising them: D-prevent-overengineering.18 and TST-02 still list clocks among the things faked through a `Protocol`, against D-prevent-overengineering.38; `implement.md:88` says to rewrite a test that fakes the behaviour under test, which a reader could apply to a touched old test that D-prevent-overengineering.35 says to remove; `specify.md` step 2.5 and a Tip restate `domain-modeling`'s rules for finishing a Grilling Record, against D-prevent-overengineering.37; `tdd/SKILL.md:47` says `design.md` names "the components and their interfaces". The remaining "component" wording in `design.md` is correct under D-prevent-overengineering.14. Options: (a) a second fix Ticket K7 before the Verifier, with the record and spec wording fixed directly; (b) run the Verifier now and fix afterwards. Recommended (a). **Answer**: (a). → D-prevent-overengineering.18 rewritten (wording)

### Full audit (2026-11-30)
- After Verifier round 2 passed with three more contradictions, the user asked why the rest of the skills had never been audited and told the agent to map every change needed instead of fixing one class of problem per round. The agent read every file under `skills/` and `agents/` in its current state (the three `tdd` files, `grilling`, `grill-with-docs`, `domain-modeling` and its two formats, `codebase-design` and its two references, `improve-codebase-architecture`, `diagnosing-bugs`, the three `prototype` files, `setup-spec-driven`, `code-review`, `spec-review`, `research`, `resolving-merge-conflicts`, the spec-driven `SKILL.md` and all sixteen references), plus `README.md`, `CONTEXT.md`, the older record `grill-in-spec-driven.md`, and the user-facing strings of the scripts, `install.sh` and `render-adapters.js`; `caveman` and `escrita-natural` were searched for workflow terms and hold none. It checked each against D-prevent-overengineering.1 to .39.
- **Contradictions found** (file:line, Decision):
  1. Scope preset to Small, against .19: `diagnosing-bugs/SKILL.md:116,118,148-150,167`; `spec-driven/SKILL.md:36`; `tdd/SKILL.md:10`; `README.md:122,190`; and D-grill-in-spec-driven.26, which must be rewritten in place.
  2. Grill depth tied to a scope that is set only at the end, against .19: `spec-driven/SKILL.md:61-64` ("Short grill"); `specify.md:74,103,205`.
  3. Test coverage by code layer beyond the Scenarios, against .18, .2, .34: `tasks.md:67,76,97-107,113-114`; `implement.md:169-172`; `validate.md:136,305`.
  4. Design must flag and mitigate every concern found in existing code, against .1, .2: `design.md:53-61` and the Risks & Concerns template.
  5. The Change Reviewer's bug hunt and Production Risk list lack the concrete-case and accepted-risk rule the Spec Reviewer has, against .34, .11: `change-reviewer.md:44,69-72`.
  6. The Spec Reviewer raises un-asked branches and "gray areas nobody raised", against .6: `spec-reviewer.md:41-42`.
  7. `codebase-design`: `DESIGN-IT-TWICE.md:26` briefs a sub-agent to "Maximise flexibility" (against .4, .22); `DEEPENING.md:13-15` tests a database through a local stand-in with no port while .18 fakes the database; `DEEPENING.md:30` and `SKILL.md:62` allow internal seams "used by its own tests" (against .18).
  8. Two design vocabularies: `codebase-design/SKILL.md:12-28`, `improve-codebase-architecture/SKILL.md:13` and `HTML-REPORT.md:110-112` forbid "component" and "boundary", while `design.md` (D-.14, .15) uses modules, components and connectors, core and periphery; `tdd/SKILL.md:51` sends Execute to `codebase-design` for vocabulary.
  9. `tdd/mocking.md:39` fakes an HTTP client with a real client on a `MockTransport`, while line 7 and .38 say HTTP clients are faked through a `Protocol`.
  10. Restated rules that can drift, against .32, .37: `design.md:65` (grilling rules); `grill-with-docs/SKILL.md:22-34` and `improve-codebase-architecture/SKILL.md:66,72` (record and glossary steps, "walk the decision tree").
  11. Stale escape wording, against .6: `grilling/SKILL.md:60`, `specify.md:456` ("keep a trivial branch cheap").
  12. D-.33 not fully carried: `design.md` does not say modules and public functions use the glossary's terms; no reviewer or Verifier check that the Problem Statement states the purpose and the core or that the glossary was kept; `CONTEXT.md` lacks Collaborator and Runtime facility (settled in SR3 and not written); `CONTEXT-FORMAT.md` has no place for relationships, invariants or lifecycles.
  13. Older record: D-grill-in-spec-driven.26 (Small Specify) and .28 ("Medium's `design.md` holds components") are stale.
  14. This record: the Consequences line "faked through structural `Protocol`s" ignores .38; D-.35 lacks the outbound-message exception; the spec's Out of Scope row says `codebase-design`, `grill-with-docs` and `improve-codebase-architecture` need no change.
  15. `README.md:75-92,104-106,121-122,183-190` describes the flow without the purpose-first, domain-driven grill, the user-set scope, Middle Out, the Simplicity dimension or the test rule.
  16. Leftover wording: `implement.md:179,209` (call-count assertions without the outbound exception); `design.md:71` ("no alternative scopes"); `tasks.md:157,306,321,347` (interface-first example Tasks, "Handles error cases from design"); `validate_scenarios.py:132` (message offers only back-fill or drop); `coding-principles.md:3`; `lessons.md:96` against `design.md:33`.
- **Not covered by a Decision, pulling the same way**: `design.md:71-74` (approach question always asked at Large and Complex); `tasks.md:210-217` (mandatory question on tools for each Task); `coding-principles.md:9-12` ("If uncertain, ask"); `specify.md:142,347-387` (P2 and P3 story placeholders); `standards.md:37` (Repeated Switches fixed by polymorphism); `diagnosing-bugs/SKILL.md:167` ("neighbouring cases"); `improve-codebase-architecture` candidates need not state what they remove; `GRILLING-RECORD-FORMAT.md` has no line for the purpose.
- **Unrelated to this feature**: `prototype/LOGIC.md:24,33,58` and `UI.md:100-103` say to fold prototype code into the real code, which `prototype/SKILL.md:26-34` overrides with a note; `sub-agents.md:9` describes phases as Foundation, Core, Integration while Tickets are vertical slices.
- **Checked, nothing to change**: `decisions.md`, `memory.md`, `context-limits.md`, `code-analysis.md`, `review.md`, `tickets.md`, `finding-format.md`, `setup-spec-driven` (all files), `code-review`, `spec-review`, `research`, `resolving-merge-conflicts`, `install.sh`, `render-adapters.js`, the `openai.yaml` descriptors, `caveman`, `escrita-natural`.

- **Audit question 1, what sets how many tests a feature gets** (audit item 3). Options: (a) the Scenarios and nothing else: every Scenario gets its test, no test exists without one, and the Test Coverage Matrix keeps only the mechanics per layer (test type, location, run command); the depth targets ("all branches", "error paths for every route", standalone repository tests, "may exceed the repo's depth") are deleted; (b) the Scenarios plus the old layer targets for the core only; (c) leave the layer targets. Recommended (a): it is D-prevent-overengineering.18 applied to the coverage rules. **Answer**: (a). → D-prevent-overengineering.40

- **Audit question 2, what a test runs when the behaviour includes a database query** (audit item 7). D-prevent-overengineering.18's examples always fake the database, while `codebase-design/DEEPENING.md:13-15` runs a local stand-in. Example: a Scenario says only active contracts are invoiced, and "active" is decided by the SQL inside `ContractRepository`; a fake repository would never run that rule. Options: (a) the Scenario draws the line here too: when the behaviour includes the query, the test runs the real repository against a local stand-in database (in-memory SQLite, PGLite), otherwise the repository is faked; (b) always fake the repository, so rules must live in core code and not in queries; (c) always run a local stand-in database for anything touching persistence. Recommended (a). **Answer**: (a). → D-prevent-overengineering.18 rewritten

- **Audit question 3, which design vocabulary wins** (audit item 8). `design.md` (D-prevent-overengineering.14, .15) uses modules, components and connectors, allocation, core and periphery; `codebase-design/SKILL.md:12` uses module, interface, depth, seam, adapter, leverage and locality and forbids "component", "service", "API" and "boundary"; `tdd/SKILL.md:51` sends Execute to `codebase-design`. Options: (a) one vocabulary with `design.md`'s as the base: `codebase-design` keeps depth, leverage, locality, seam and adapter as extra terms with the mapping stated once (a seam is a connector where a `Protocol` sits; an adapter is what satisfies it), and drops the ban on "component"; `improve-codebase-architecture` and its report follow; (b) `codebase-design`'s vocabulary is the base and `design.md` is reworded, changing D-prevent-overengineering.14; (c) keep both apart: `codebase-design`'s words apply only inside architecture reviews and `tdd` stops pointing to it. Recommended (a). **Answer**: (a). → D-prevent-overengineering.41

- **Audit question 4, how a third-party client is faked** (audit item 9). `tdd/mocking.md:7` says HTTP clients are faked through a `Protocol`; its example at line 39 passes a real `httpx.AsyncClient` built on `httpx.MockTransport`. The user asked for the question in clearer words; the agent restated it with the two ways side by side. Options: (a) a third-party client is passed in real, with the library's own test double when it ships one, and nothing extra is written; `Protocol` fakes are for collaborators the project owns and for libraries without a test helper; (b) every collaborator goes through a project-written `Protocol` and fake. Recommended (a): less code, and more real code runs in the test. **Answer**: (a). → D-prevent-overengineering.38 rewritten

- **Audit question 5, where the domain model is written** (audit item 11). The grill now asks what terms mean, how they relate, which rules always hold and how things change over time (D-prevent-overengineering.33), but `CONTEXT.md` is "a glossary and nothing else" (`domain-modeling/SKILL.md:69`) and its format holds only term definitions, so relationships, rules and lifecycles end up scattered across feature specs and records. Options: (a) in `CONTEXT.md`, in two short sections after the terms, "Relationships" and "Rules" (always-true rules and lifecycles), one line each, written only when the grill settles it, with no implementation details; (b) nowhere new: they stay as Decisions and acceptance criteria; (c) a separate file next to `CONTEXT.md`. Recommended (a): one place every grill already reads first. **Answer**: (a). → D-prevent-overengineering.42

- **Shared-understanding check for the audit**. The agent summarised the five audit decisions, listed the fixes that follow existing Decisions (section A of the map), and listed its defaults for what no Decision covers: the approach question in Design is asked only when real alternatives exist, at every scope; the agent picks each Task's tools with no mandatory question; during Execute the agent asks only when the doubt bears on the purpose or is hard to reverse; "should have" and "nice to have" story slots are written only when the grill settled such stories; Repeated Switches prefers one shared lookup table, with polymorphism only in the core; the "neighbouring cases" line leaves `diagnosing-bugs`; architecture-review candidates state what they remove; both reviewers check that the purpose and the core are stated, that names use the domain's terms and that settled terms reached `CONTEXT.md`; a Grilling Record's Context states the purpose; the old contradictions in `prototype/LOGIC.md`, `prototype/UI.md` and `sub-agents.md` are cleaned up; the mutation-testing tiers in `validate.md` and the message at `validate_scenarios.py:132` stay as they are. **Answer**: "Yes". The user confirmed the map, the defaults and the rewrite of D-grill-in-spec-driven.26 and .28. → D-prevent-overengineering.43 to .48; .25, .27 and .35 rewritten

- **K8 worker blocker (2026-11-30)**. The K8 worker finished T28 and stopped before T29, as instructed, on a contradiction no Task covered: `spec-driven/SKILL.md:63` ties the approach question to Large scope (against D-prevent-overengineering.43). It also reported three lines covered by a criterion but not named by their Task: `implement.md:159,202,440` (per-layer depth and "Repo depth is a floor", against .40), `design.md:9-10` (the approach question "is always asked" at Large and Complex, against .43), and `GRILLING-RECORD-FORMAT.md:88` (Related lists only glossary terms, while `CONTEXT.md` also holds relationships and rules under .42). Options: (a) widen T29, T35, T38 and T44 to name these lines and add the phrases to the criteria checks, then resume K8 at T29; (b) stop and review the plan change first. Recommended (a). **Answer**: (a).

- **K9 worker blocker (2026-11-30)**. The K9 worker finished T37 to T41 and stopped before T42: `tdd/SKILL.md:45-49` defines a seam as "the public boundary you test at", the original meaning `codebase-design` also uses, while D-prevent-overengineering.41 mapped a seam to "a connector where a `Protocol` sits", which would make every tested interface need a `Protocol` (against .20). Options: (a) keep the narrow meaning and reword `tdd` to "the public interfaces `design.md` names", amend FIX-12 and reword `codebase-design`; (b) use the original meaning: a seam is where a module's public interface lives, where callers and tests meet it, and a `Protocol` sits at a seam only when a test must fake what is behind it; rewrite D-prevent-overengineering.41's sentence and leave `tdd` and `codebase-design` as they say it. Recommended (b). The agent also said it would fix two spec checks that follow existing Decisions: FIX-04.S1 (a third-party client with its library's test double is the exception to `Protocol` fakes, D-prevent-overengineering.38) and AUD-03.S1 ("All branches" in the mutation-sensor tier kept by D-prevent-overengineering.48 is not a coverage target). **Answer**: (b). → D-prevent-overengineering.41 rewritten

- **K10 worker report (2026-11-30)**. The worker noted that D-prevent-overengineering.41's sentence, carried into `codebase-design/SKILL.md:22`, allowed a `Protocol` at a seam only for a test fake, while D-prevent-overengineering.20 also allows one toward an outside system or volatile periphery; and that `improve-codebase-architecture/HTML-REPORT.md` lacks the "Removes" field T48 added to the candidate card. The agent asked whether to fix them; the user said to use common sense for trivial things instead of asking. The agent fixed D-prevent-overengineering.41's wording and the AUD-08 and AUD-21 checks, and added T58 and T59 to K11.

- **K11 worker report (2026-11-30)**. The worker finished T50 to T59 with no contradiction in the skills, and reported three loose ends, which the agent settled without asking: `tasks.md` held a second, stale copy of the Execution Plan and Task Breakdown, caused by the agent's own T43 tick script (the copy was identical and was removed); `design.md` still said "T28 to T57" and its K11 row lacked the files of T58 and T59; and the Spec Reviewer's legacy-plan paragraph did not exempt legacy plans from the new Problem Statement and settled-entry checks, which older rules did not ask for (T60 added).

### Verifier round 3 follow-up (2026-11-30)
- The final Verifier passed all 73 Scenarios and, checking every skill, agent and doc file against D-prevent-overengineering.1 to .48, listed ten contradictions and a few gaps, none falsifying a Then step: `codebase-design` forbids a single-adapter port that D-prevent-overengineering.20 allows; the reviewers' Production Risk checks never send an unaddressed risk to a grill question (.34); the Change Reviewer wants every `SPEC_DEVIATION` confirmed by a human (.45); `sub-agents.md` and `SKILL.md` describe mechanical phases as horizontal layers (.48); `DEEPENING.md` deletes old tests without the removal rule (.35); `mocking.md` drops "volatile periphery" from the `Protocol` cases (.20); this record's Consequences and the FIX-04 and TST-02 criterion texts omit the library test double (.38); `codebase-design` ties the test count to methods (.40); D-grill-in-spec-driven.2 and .20 were never rewritten (.6); `CONTEXT.md` has no Relationships or Rules section (.42); `grilling` names no exception to purpose-first for the Redundant Feature question; `tdd` calls a seam a "boundary", a word `codebase-design` avoids; and the Out of Scope row, the Consequences and the README were out of date. Following the user's instruction to settle trivial things without asking, the agent fixed the records and spec wording directly and planned one fix Ticket, K12, for the skill files, with no new decision.
- While executing K12, the agent found the same layer example in the gate table of `implement.md` ("No tests (config, entities, etc)"), widened FIX-19 to cover it and added T74, with no new decision.

### Verifier round 4 follow-up (2026-11-30)
- The round 4 Verifier passed all 85 Scenarios and found the 14 round-3 gaps closed at the lines they named. It listed four gaps, none falsifying a Then step: two more layer examples for a Task without tests (`implement.md:100`, `tasks.md:115`) and the `none` case missing from `implement.md`'s gate table; two answers for a core module that uses a third-party client whose library ships a test double (`design.md:102` and `DEEPENING.md:29` against `DEEPENING.md:25` and `mocking.md:7`); "another core service" in `mocking.md:14` and `CONTEXT.md:140`, a word `codebase-design` avoids (D-prevent-overengineering.41); and plan records that lag K12. The agent fixed the plan records directly, asked the one question below, and planned fix Ticket K13 for the rest.
- **Question: a core module and a third-party client with a library test double** (gap 2). D-prevent-overengineering.20 gives the core a `Protocol` toward an outside system; D-prevent-overengineering.38 passes a client whose library ships a test double in real, with no `Protocol`. Options: (a) the core depends on a small `Protocol` that its tests fake, and only the peripheral adapter takes the real client, tested with the library's double, so the library-double rule applies to periphery code; (b) any code, the core included, takes the real client and its tests use the library's double, and an outside-system `Protocol` is written only for clients with no double. Recommended (a): it keeps the dependency direction of D-prevent-overengineering.15 and .20, and costs one `Protocol` that the core's tests need anyway. **Answer**: (a). D-prevent-overengineering.38 is rewritten in place.

### Verifier round 5 follow-up (2026-11-30)
- The round 5 Verifier passed all 88 Scenarios and found the four round-4 gaps closed. It listed six gaps, none falsifying a Then step: the test rule says every test proves "core functionality" while K13 describes periphery tests and `CONTEXT.md` defines the Core as the part that answers the purpose; `implement.md`'s gate table gives the Build gate of a Task without tests "Build + lint only" while `tasks.md` runs all tests (older than this feature); `memory.md`'s Handoff example "implement repository layer" is a horizontal layer; "another core service" survives in D-prevent-overengineering.17, TST-01, FIX-04 and `design.md`; plan bookkeeping lags K13; and two files of the vendored `caveman` skill disagree, which is outside this feature and left alone. Because this is past the three fix rounds of `validate.md`, the agent asked the user, who chose to continue. The agent fixed the plan texts directly, asked the one question below, and planned fix Ticket K14.
- **Question: can a Scenario's behaviour be periphery code with its own test?** (gap 1). Options: (a) yes, when a Scenario names it: a test proves the behaviour one Scenario names, which is usually in the Core and may be periphery code such as downloading rates from an outside API; periphery code no Scenario names gets no test of its own, and the rule stops saying "core functionality" so that Core keeps the one meaning `CONTEXT.md` gives it; (b) no: Scenarios describe Core behaviour only, periphery code has no test, and the library test double rule goes away because the real adapter never runs in a test. Recommended (a): it keeps the user's earlier choice of the library's test double meaningful, and the need test still keeps periphery tests out unless a Scenario asks for one. **Answer**: (a). D-prevent-overengineering.18 is rewritten in place, and D-prevent-overengineering.17 gets the wording fix.

## Decisions

### D-prevent-overengineering.1 · Simplicity by default, with a need test instead of a mode
- **Choice**: spec-driven has no complexity class or prototype mode. Every phase starts from the smallest plan that meets the stated need, and every addition to the plan (a requirement, a type, a guard, a Scenario, a review Finding that adds something) must name the need it serves.
- **Reason**: a mode doubles the rules each phase must carry and lets a "Production" label switch the full process back on; a need test applies at every scope and blocks additions justified only by rigor.
- **Trade-off**: there is no single switch the user can flip to say "this is throwaway"; leanness depends on the need test being applied well at each step.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.2 · What counts as a need
- **Choice**: a need is something the user stated, or something an existing Acceptance Criterion, Repo Standard or active Decision already requires. A need the agent suspects but nobody stated is put to the user as a question; the agent never adds it to the plan as a default.
- **Reason**: rules already decided keep their force, and the agent can still surface a real risk, but only the user turns it into scope.
- **Trade-off**: a real production risk the agent does not think to ask about stays out of the plan; nothing adds it automatically.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.3 · The agent proposes simplifying patterns
- **Choice**: the agent raises, as questions, design patterns that would simplify a part of the job in the feature at hand. The need test cuts additions; this rule looks for ways to remove work.
- **Reason**: the user wants the skill to look actively for simpler ways to do the job, not only to stop adding things.
- **Trade-off**: each such proposal costs a question turn.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.4 · A simplifying pattern must name what it removes
- **Choice**: the agent proposes a pattern only when it removes something compared with the direct approach: lines, files, concepts or cases to handle. The proposal states concretely what it removes. A pattern that adds a layer to gain flexibility never qualifies.
- **Reason**: "design pattern" is the usual route by which Strategy classes, Repositories and Factories enter small code; requiring a named removal keeps only real simplifications.
- **Trade-off**: a pattern whose benefit is clarity rather than less code (for example naming a concept) is not proposed under this rule.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.5 · The sweep becomes a private risk check
- **Choice**: the implicit-requirement dimensions become a private checklist the agent reads the feature against at every scope. The agent asks about a dimension only when it can name a concrete case (who or what triggers it, what goes wrong); the question offers "handle it" with the simplest handling and "accept the risk". Only "handle it" becomes a criterion; "accept the risk" becomes a Decision; a skipped dimension leaves no trace. The spec has no sweep table and no `N/A` rows, the `SKILL.md` scope table loses its sweep column, and the Spec Reviewer no longer re-checks `N/A`s.
- **Reason**: the dimensions are a useful memory aid, but as a form they turned every dimension into a question and every row into a requirement.
- **Trade-off**: nothing on disk proves the check ran; a dimension skipped carelessly leaves no row, so the reviewer must find the risk on its own merits.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.6 · The grill asks only questions that matter
- **Choice**: the grill asks three kinds of question: questions that directly affect the purpose (D-prevent-overengineering.8), hard-to-reverse decisions, and ideas for improvement. Menial details are not asked: the agent settles them with the simplest rule and lists those defaults, one line each, at the shared-understanding check for the user to override. "Challenge vagueness" applies only to vagueness that bears on one of the three kinds. There is no numeric question cap.
- **Reason**: the waste was turns spent on details that did not matter, while what mattered got little attention; a filter anchored on the purpose targets that directly, where a cap would be arbitrary.
- **Trade-off**: the agent judges what is menial; a branch it wrongly judges menial surfaces only as a one-line default the user must notice.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-11-29 by prevent-overengineering (Specify Q7): the filter was "changes what is built, what it outputs, or what the user will decide from it"; it is now anchored on the purpose, plus hard-to-reverse decisions and ideas for improvement.

### D-prevent-overengineering.7 · The filter lives in the grilling skill
- **Choice**: the result-changing filter of D-prevent-overengineering.6 is written into `skills/grilling/SKILL.md`, replacing "relentlessly about every aspect", so it holds for every grill (`/grill-with-docs`, spec-driven Specify and Design, and the other skills that call `grilling`). Outside a spec, "the result" means the plan, decision or idea being grilled. `specify.md` states no override of its own.
- **Reason**: the user finds that grills in general spend turns on unimportant matters and too little on what matters; the fix belongs where the interview rules live.
- **Trade-off**: `/grill-with-docs` and the other grills become less exhaustive; a branch the agent wrongly judges minor is settled as a default there too.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.8 · The grill starts from the purpose
- **Choice**: before anything else, the grill makes the purpose clear: why the thing is being built. When the purpose is not clear from the request and what the agent found, the first questions clarify it, and no other question is asked until it is clear. Every later question is judged against that purpose.
- **Reason**: without a clear why, the agent cannot tell what matters from what is menial, so it asks about everything.
- **Trade-off**: a request whose purpose seems obvious to the user may still cost a clarifying turn or two up front.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.9 · Ideas for improvement cost the same or less
- **Choice**: an idea for improvement the grill may raise serves the stated purpose better at the same or lower cost: a simpler approach, dropping a requirement that does not serve the purpose, or a cheaper way to the same answer. An idea that adds a capability is mentioned in one line as deferred (an Out of Scope row) and is never grilled.
- **Reason**: improvement ideas are welcome, but "while we're here" capabilities are the main way scope grows.
- **Trade-off**: a genuinely valuable new capability is only noted, never discussed, in this grill; the user has to start it as its own feature.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.10 · Simplicity is a review dimension
- **Choice**: both the Spec Reviewer and the Change Reviewer judge a ninth dimension, Simplicity, which every report marks `assessed` (or `not assessable` with a reason). It raises a Finding for any type, parameter, module, abstraction, guard, Scenario or process step that serves no need (D-prevent-overengineering.2), and for any option chosen for being "more rigorous" when no need called for it. Its recommendation removes or merges something, or applies a design pattern or refactoring that simplifies the design or removes more code than it adds.
- **Reason**: a check buried in a broad dimension gets skipped, as Speculative Generality under Engineering Craft was; a dimension of its own forces the reviewer to look in every run, and reviews must be able to shrink a plan, not only grow it.
- **Trade-off**: every report gets one more dimension to assess, and the review takes longer.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.11 · Additive Findings must cite a need
- **Choice**: a Finding in any dimension whose recommendation adds something (a requirement, Scenario, test, guard, type or step) cites the need it serves (D-prevent-overengineering.2) or a concrete failure case, with who or what triggers it and what goes wrong. When a Finding can be resolved either by adding or by removing, its recommendation offers the removal as an option.
- **Reason**: in the other session every Finding was "missing rule, missing Scenario, missing test", and each review cycle made the plan bigger.
- **Trade-off**: a reviewer's real but hard-to-articulate concern may go unraised because it cannot name a concrete case.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.12 · Change Review refactorings stay inside the Change
- **Choice**: in a Change Review, Simplicity recommends refactoring only code the Change adds or modifies. A larger refactoring of existing code that would simplify the Change is reported in one line as a deferred idea and is not a Finding to fix now. In a Spec Review the whole plan is in scope.
- **Reason**: it keeps D-prevent-overengineering.10 consistent with Surgical Changes in `coding-principles.md`; a fix Ticket should shrink the Change, not open a cleanup of the codebase.
- **Trade-off**: a refactoring of neighbouring code that would remove a lot waits for its own feature, even when the Change shows it is needed.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.13 · Static typing is not overengineering
- **Choice**: Design writes typed signatures, and the code uses type hints and static typing. The need test (D-prevent-overengineering.2) and the Simplicity dimension (D-prevent-overengineering.10) never count type annotations as something to remove.
- **Reason**: the user holds that static typing gives a project stability and confidence; types describe the code that exists rather than adding code.
- **Trade-off**: typed signatures cost some writing in throwaway code, and the line between a type annotation and a new type definition still has to be drawn.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.14 · Design thinks in modules, components, connectors and allocations
- **Choice**: Design describes the feature through the three architectural structures of the user's reference: the module structure (units of code, packages, functional responsibilities), the component-connector structure (the parts that behave at run time and how they communicate), and the allocation structure (where the software meets non-software: environments, build, tests, deployment). This replaces the current template's sections as the frame of `design.md`.
- **Reason**: the user considers thinking in these structures good practice and wants the skill to behave like their architecture reference, rather than dropping structure altogether.
- **Trade-off**: every Design must say something about three structures, even when one of them is trivial for the feature.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.15 · Middle Out: the core gets the architecture, the periphery stays simple
- **Choice**: the core is the part of the feature that answers its purpose, named in the domain's terms; every feature has one, and when the feature touches the business's core domain the core usually lies there. The grill names it for every spec, Small included, and Design maps it to modules, confirming the mapping with the user as one grill question. The core gets typed public interfaces, explicit connectors and a deliberate coupling direction. Peripheral parts (I/O, glue, CRUD, adapters) get one typed line per module or function, wired the simplest way. For core and periphery alike, `design.md` records only the public side of each element; private implementation details are not design.
- **Reason**: the reference deck's Middle Out puts architectural effort where the purpose is and nowhere else; the other session spent core-level structure on peripheral parts and designed internals.
- **Trade-off**: a peripheral part that later turns out to matter more gets its structure only when a later feature revisits it.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-11-29 by prevent-overengineering (spec-review-1 SR1-F6): the core is named by the grill, not first by Design; Design maps it to modules.
- **Changed**: 2026-11-29 by prevent-overengineering (spec-review-2 SR2-F4): the core is the part of the feature that answers its purpose, in the domain's terms, not necessarily the business's core domain.

### D-prevent-overengineering.16 · Follow Postel's law
- **Choice**: designs and code follow Postel's law at connectors to the outside (external systems, files, user input). Outputs follow their contract exactly. Inputs tolerate what costs no extra code: unknown fields are ignored, documented optional fields may be absent, whitespace and field order do not matter. No handling is built for input variants nobody has seen; that needs a stated need (D-prevent-overengineering.2). Calls between the project's own modules stay strict and type-checked (D-prevent-overengineering.13).
- **Reason**: the user asked for it as part of their architecture reference; bounding "liberal" to zero-cost tolerance keeps the law's benefit (a provider adding a field breaks nothing) without parsers and fallbacks for imagined variants.
- **Trade-off**: an input variant that does turn up in practice (a second date format) fails until a feature handles it.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-11-29 by prevent-overengineering (Specify Q13): the scope of "liberal in what you accept", left open at Q12, is now bounded to outside connectors and zero-cost tolerance.

### D-prevent-overengineering.17 · Inject real dependencies, never test hooks
- **Choice**: a function receives as a typed parameter each dependency it really uses (a repository, an HTTP client, a payment gateway, other core functionality) instead of building it internally. It never receives a parameter that exists only for tests (`sleep=`, `clock=`, `transport=`, `now=`). Which of those dependencies a test replaces is decided by D-prevent-overengineering.18. The SDK-style wrapper section of `skills/tdd/mocking.md` is removed.
- **Reason**: the user likes dependency injection but saw it done badly: the function built its own client and took hooks instead. Injecting the real dependency keeps the seam honest, lets a test hand in a fake for what lies outside the functionality under test, and adds no test-only surface.
- **Trade-off**: some boundaries (time, sleep) can only be faked by patching, which ties the test to where the call is made.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-11-29 by prevent-overengineering (spec-review-2 SR2-F2): the "three placements" for a test double (at the wire, inside the real object, a patch) were dropped; what a test replaces now follows D-prevent-overengineering.18.
- **Changed**: 2026-11-30 by prevent-overengineering (Verifier round 5 follow-up): wording only, "another core service" became "other core functionality" (D-prevent-overengineering.41).

### D-prevent-overengineering.18 · Tests check a Scenario's behaviour through real code
- **Choice**: every test proves the behaviour one Scenario names, and the Scenario draws the line of what is under test. That behaviour is usually in the Core, and it may be periphery code, such as downloading rates from an outside API, when the grill gave that code a Scenario; periphery code that no Scenario names gets no test of its own. Everything that behaviour includes runs for real, including other core code when the Scenario describes a flow across it. Everything outside it is faked: repositories, gateways and clients, other core functionality the Scenario is not about, and runtime facilities such as the clock, each by the mechanism D-prevent-overengineering.38 gives. When the behaviour itself includes a database query (the rule lives in the query, such as "only active contracts" decided by the SQL in `ContractRepository`), the test runs the real repository against a local stand-in database (in-memory SQLite, PGLite or similar), so the real query runs and only the database server is replaced. For example, a test that `GenerateInvoices` creates one invoice per active contract runs the real `GenerateInvoices` with a fake `ContractRepository` and a fake `MakePayment`, so nobody is paid; a Scenario that generating invoices charges each one runs both for real and fakes only the database and the payment gateway. The test asserts what the functionality produces. It asserts what a fake received only when that is the behaviour, a message sent outside the system (a charge sent to the gateway, an email sent). Coverage is wanted, but only from such tests: a test never asserts a configuration value on its own and never exists only to call a mock. `skills/tdd/mocking.md`, `skills/spec-driven/references/standards.md` and `skills/spec-driven/references/implement.md` state this one rule.
- **Reason**: what may be faked depends on what is tested (the user's `GenerateInvoices` and `MakePayment` examples); tying every test to one core behaviour keeps coverage meaningful, and letting the Scenario draw the line keeps flows across core functionality testable.
- **Trade-off**: a peripheral piece such as a repository query is tested only when a Scenario's behaviour includes it; a flow is tested together only when a Scenario describes the flow.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-11-29 by prevent-overengineering (spec-review-1 SR1-F8): broadened from "outcomes, not what a double received" to the full behaviour-through-real-code rule, and extended to `implement.md`.
- **Changed**: 2026-11-29 by prevent-overengineering (spec-review-2 SR2-F2): the Scenario now defines the functionality under test; everything outside it, other core functionality included, is faked.
- **Changed**: 2026-11-29 by prevent-overengineering (K6 worker follow-up): clocks are faked by the mechanism of D-prevent-overengineering.38 (mocked with the test framework), not listed among the `Protocol` fakes.
- **Changed**: 2026-11-30 by prevent-overengineering (full audit, question 2): when the behaviour includes a database query, the real repository runs against a local stand-in database instead of being faked.
- **Changed**: 2026-11-30 by prevent-overengineering (Verifier round 5 follow-up): a test proves the behaviour one Scenario names, which may be periphery code when a Scenario names it, instead of "one piece of core functionality"; the title changed to match, so Core keeps the one meaning `CONTEXT.md` gives it.

### D-prevent-overengineering.19 · The user sets the scope
- **Choice**: the agent proposes a scope (Small, Medium, Large, Complex) with one line of reasoning tied to the purpose and the domain model, as the last question before the shared-understanding check, and the user confirms or corrects it. The grill's order is: the Redundant Feature question when one exists, then the purpose, then the domain and other questions, then the scope. After the user confirms or corrects the scope, the agent never changes it on its own, up or down; every change is put to the user as a question.
- **Reason**: scope decides how much process the feature gets, and in the other session the agent's own early "Large" label switched on the full process. With the sweep gone, nothing inside the grill uses the scope, so it can be sized once the domain is modeled.
- **Trade-off**: the user sees no scope until the end of the grill, and a feature that turns out smaller than planned keeps its heavier process until the user agrees to lower it.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-11-29 by prevent-overengineering (spec-review-1 SR1-F5): the scope is proposed at the end of the grill instead of at its start, after the Redundant Feature question, the purpose and the domain questions.

### D-prevent-overengineering.20 · Coupling is stated for the core, in words
- **Choice**: Design states, for each connector that touches the core, the kinds of coupling it creates (operational, development, semantic, functional) and the direction of dependency: the periphery depends on the core, never the reverse. An abstraction is added in exactly two cases: where the core would otherwise depend on an outside system or on volatile periphery, and where a Scenario's test must fake a dependency (D-prevent-overengineering.18). In both cases it is a small structural `Protocol` that lists only the methods the caller uses, satisfied by the real class and the fake without inheritance. Nowhere else. The Simplicity dimension raises Findings for incidental coupling (parts that must change together for no good reason) and for abstractions that decouple parts that never change separately and that no test fakes. No coupling metric is computed.
- **Reason**: over-decoupling is overengineering and ignoring coupling lets the core depend on volatile periphery; with static typing (D-prevent-overengineering.13), a fake can satisfy a typed parameter only through such a `Protocol`, so a test that must fake a dependency is a real need for one.
- **Trade-off**: coupling problems a reader of the design does not notice go unmeasured, and each faked dependency costs a few lines of `Protocol`.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-11-29 by prevent-overengineering (spec-review-2 SR2-F2): abstractions are also allowed, as structural `Protocol`s, for a dependency a Scenario's test must fake.

### D-prevent-overengineering.21 · This change is Medium scope
- **Choice**: the `prevent-overengineering` feature is planned at Medium scope: a clear feature of prompt edits across `skills/spec-driven/`, `skills/grilling/`, `skills/tdd/` and `agents/`, with a `design.md`.
- **Reason**: about a dozen prose files change, the behaviour is well understood after the grill, and no new script is needed.
- **Trade-off**: the approach question in Design is asked only if real alternatives appear.
- **Binds**: feature · **Decided by**: user

### D-prevent-overengineering.22 · Recommend the simplest option
- **Choice**: `grilling` gains a rule: the recommended option is the simplest one that meets the stated need; a more complex option is recommended only when it names the need it serves. "More rigorous", "more robust", "best practice", "future-proof" and "reusable later" are never the agent's justification for an option. When the user uses one of these words, the agent asks for the concrete case they mean ("robust against what?"), and the answer is the need.
- **Reason**: it applies D-prevent-overengineering.1 and .2 at the point where the other session went wrong, its recommendations, without overruling what the user states.
- **Trade-off**: the user has to ask for the more thorough option when they want it, and a vague word from the user costs one clarifying question.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-11-29 by prevent-overengineering (spec-review-1 SR1-F7): the words are barred only as the agent's justification; when the user says them, the agent asks for the concrete case. Now decided by the user.

### D-prevent-overengineering.23 · Binds defaults to feature (no longer applies)
- **Choice**: this Decision no longer applies. The Binds test stays the one in `skills/spec-driven/references/decisions.md` section 5 and D-grill-in-spec-driven.10: a Decision binds the project when the next feature could break or contradict it without knowing it.
- **Reason**: a "named future feature" test would mark project-wide conventions such as "money is stored as integer cents" as `feature`, and the read rule would hide them from later features. The other session's problem was a misapplication of the existing test, not a gap in it.
- **Trade-off**: nothing new guards against marking one-off choices `project`; the existing test, applied as written, has to.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-11-29 by prevent-overengineering (spec-review-1 SR1-F2): the "named future feature" default was dropped; the existing Binds test stands.

### D-prevent-overengineering.24 · The purpose and the core live in the Problem Statement
- **Choice**: the spec's Problem Statement states the purpose settled by the grill (D-prevent-overengineering.8) and names the core, the part of the feature that answers the purpose, in the glossary's terms (D-prevent-overengineering.15). Design maps that core to modules.
- **Reason**: the spec already has the section, and every spec, Small included, then has a core that Design and the checks can use.
- **Trade-off**: every spec, Small ones included, must name a core, and the grill may spend a question settling it.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-11-29 by prevent-overengineering (spec-review-1 SR1-F6): the Problem Statement also names the core.
- **Changed**: 2026-11-29 by prevent-overengineering (spec-review-2 SR2-F4): the core is the part of the feature that answers its purpose, and the trade-off now states its cost.

### D-prevent-overengineering.25 · Optional spec sections only with content
- **Choice**: the sections `validate_spec.py` requires stay in the spec template. Goals, Success Criteria, Edge Cases and References appear only when they have content, and the "should have" (P2) and "nice to have" (P3) story slots are written only when the grill settled such stories.
- **Reason**: an empty template section or story slot looks like a gap and pulls the agent to fill it, the same effect D-prevent-overengineering.14 and .15 remove from Design.
- **Trade-off**: a reader cannot tell a deliberately omitted section from a forgotten one.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-11-30 by prevent-overengineering (full audit): the P2 and P3 story slots follow the same rule.

### D-prevent-overengineering.26 · The closure gate stays, with a narrower ambiguity rule
- **Choice**: the Requirement Closure Gate in `specify.md` stays tiered by scope. Its first check asks the user about an ambiguous criterion only when the ambiguity bears on the purpose; otherwise the agent picks the reading and logs it as an assumption.
- **Reason**: the gate only clarifies existing criteria and logs assumptions, so it was not a source of overengineering, but asking about every ambiguity contradicted the grill's filter (D-prevent-overengineering.6).
- **Trade-off**: Large and Complex specs still pay for the full gate, and an ambiguity judged minor is settled by the agent.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-11-29 by prevent-overengineering (spec-review-2 SR2-F3): records the narrowed ambiguity rule that spec-review-1 SR1-F3 introduced (SPC-07).

### D-prevent-overengineering.27 · Type-adding smells are judged only in the core
- **Choice**: the Smell Baseline's Data Clumps and Primitive Obsession, whose fixes add a type, are judged only in the core named by the spec (D-prevent-overengineering.15, .24). In the periphery they are not raised, and when no spec names a core (a `--no-spec` Change Review) they are not raised at all. Repeated Switches is fixed first by one shared lookup table; polymorphism, which adds types, is offered only in the core.
- **Reason**: their fixes create the small types, dataclasses and class hierarchies that bloated the other session's periphery.
- **Trade-off**: a periphery, or a Change without a spec, that grows real data clumps is not flagged.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-11-29 by prevent-overengineering (spec-review-1 SR1-F6): states what holds when no spec names a core.
- **Changed**: 2026-11-30 by prevent-overengineering (full audit): Repeated Switches prefers a shared lookup table, with polymorphism only in the core.

### D-prevent-overengineering.28 · Coding principles are loaded at Design
- **Choice**: Design reads the Simplicity section of `coding-principles.md` before its first design choice, as Execute already does.
- **Reason**: the simplicity rules existed but were read only after the plan was already large.
- **Trade-off**: Design loads one more short reference.
- **Binds**: project · **Decided by**: agent

### D-prevent-overengineering.29 · Rules live inline, plus one Critical Rule
- **Choice**: these Decisions are written as edits to the files they govern, plus one Critical Rule in `skills/spec-driven/SKILL.md` stating the need test. No new reference file is created.
- **Reason**: a separate "complexity budget" file would itself be extra process; each phase reads its own file.
- **Trade-off**: the simplicity rules are spread over several files instead of one place.
- **Binds**: project · **Decided by**: agent

### D-prevent-overengineering.30 · Nine review dimensions
- **Choice**: the dimension table in `finding-format.md`, `agents/spec-reviewer.md` and `agents/change-reviewer.md` gains Simplicity as a ninth row; the Spec Reviewer's Speculative Generality clause moves from Engineering Craft into Simplicity. Review reports written with eight dimensions stay valid and are not rewritten.
- **Reason**: it implements D-prevent-overengineering.10 where the dimensions are defined; no script holds the list.
- **Trade-off**: reports before and after the change have different tables.
- **Binds**: project · **Decided by**: agent

## Design

### D-prevent-overengineering.31 · Execute does not run the installer
- **Choice**: Execute edits the repository only. It does not run `./install.sh`, so the installed copies under `~/.claude/` and the opencode config keep the old rules until the user runs the installer.
- **Reason**: the installer writes outside the repository into the user's harness configuration; Execution Approval authorizes local implementation and commits, not changes to the user's tools.
- **Trade-off**: the new rules take effect only after the user runs `./install.sh` themselves.
- **Binds**: feature · **Decided by**: agent

## Review

### D-prevent-overengineering.32 · Specify runs grilling as its core
- **Choice**: Specify runs the interview by `skills/grilling/SKILL.md`, and the two share one core: purpose first, what is asked, recommendations, escapes, record and glossary duties. `specify.md` does not restate or extend the interview rules; it adds only spec-specific steps (the private risk check, scope, what a spec must settle, how answers become `spec.md`). `grilling` may leave out steps that only make sense for code, because it also serves non-coding sessions.
- **Reason**: `integrate-skills` meant to unify them, but `specify.md` kept its own copy of the rules, and the copies drifted (spec-review-1 SR1-F3 lists nine divergences).
- **Trade-off**: a rule that must differ for specs has to be written as a spec-specific addition, not as a local variant of a grilling rule.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.33 · Planning is domain-driven
- **Choice**: strategic domain-driven design drives the grill and the plan. The grill reads `CONTEXT.md` (and `CONTEXT-MAP.md`) before the first question and states the purpose in the glossary's terms. Its questions model the domain: which concepts the feature involves, what each means, how they relate, which invariants hold and how they change over time. Each term is written to the glossary as soon as it is settled. The core (D-prevent-overengineering.15) is the part of the feature that answers its purpose, named in the glossary's terms; when the feature touches the business's core domain, the core usually lies there. Every criterion, Scenario, module name and test name uses the glossary's terms. Tactical patterns (Aggregates, Value Objects, Repositories, Domain Events, Factories) appear only when a stated need calls for them (D-prevent-overengineering.2), never by default.
- **Reason**: the user finds that agents forget the domain-modeling rules and the glossary during grills; making the domain model the subject of the grill, rather than a side duty, ties the whole plan to it.
- **Trade-off**: every grill spends its first turns on the domain model, even when the user mainly wants to talk about behaviour.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-11-29 by prevent-overengineering (spec-review-2 SR2-F4): the core is the part of the feature that answers its purpose, not the business's core domain as such.

### D-prevent-overengineering.34 · Failure-mode checks consult the Grilling Records
- **Choice**: the failure-mode rules in `specify.md`, `standards.md`, both reviewer agents and `finding-format.md` stay, and each first reads the feature's Grilling Records. A risk the grill decided to accept is not raised. A risk the grill decided to handle must have a Scenario that covers it, and a missing one is a Major Finding. A risk that applies to the feature and that no record addresses is flagged as a question for the user to grill (a Thought Partnership Finding naming the concrete case), never as a Scenario to add. The spec template's failure placeholder is used only for a risk the grill decided to handle.
- **Reason**: the user wants the checks kept as a safety net, but they must respect what the grill already decided and send open risks back to the user instead of growing the plan by themselves.
- **Trade-off**: the reviewers read the Grilling Records for every failure-mode check, and an unaddressed risk costs the user a grill question.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.35 · Broken tests that break the rules are removed
- **Choice**: when a Change breaks a test that does not follow D-prevent-overengineering.18 (it only asserts a configuration value, only calls a mock, or asserts what a fake received when the behaviour is not a message sent outside the system), the test is removed, not repaired and not claimed by a back-filled Scenario. The removal is recorded as a Claim in the commit body (`Removed test: <file>::<name> - <what it asserted>`), as `standards.md` already requires. When the behaviour the test touched is part of a Scenario, that Scenario is proven by a new test that follows the rules.
- **Reason**: the user does not want rule-breaking tests kept alive; repairing them preserves implementation-coupled coverage.
- **Trade-off**: some coverage numbers drop when such tests go, until real behaviour tests replace the ones a Scenario needs.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-11-30 by prevent-overengineering (full audit): the wording carries the outbound-message exception of D-prevent-overengineering.18.

### D-prevent-overengineering.36 · What-to-build improvements in Specify, how-to-build in Design
- **Choice**: Specify raises only improvements that change what is built: dropping a requirement that does not serve the purpose, a cheaper source or approach to the same result, an existing capability that already does the job. Design patterns, libraries and code structure, which are how it is built, are raised in Design, which runs the same `grilling` core. `specify.md` keeps its rule that architecture, library and code-structure questions belong to Design, as a spec-specific ordering rule that states this reason.
- **Reason**: choosing how to build before the domain and the behaviour are settled is guessing, while only Specify can remove a requirement; the core rule of proposing improvements stays the same in both phases (D-prevent-overengineering.32).
- **Trade-off**: a pattern that would have simplified the spec itself is noticed only in Design.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.37 · grilling decides what to ask, domain-modeling what is written
- **Choice**: `skills/grilling/SKILL.md` decides what the grill asks, including the domain questions of D-prevent-overengineering.33. `skills/domain-modeling/SKILL.md` decides what is written and how: the glossary, the Grilling Record, and writing each term as soon as it is settled; `grilling` points to it and does not restate those duties. `domain-modeling`'s "Discuss concrete scenarios" habit is bounded by the same filter: a concrete scenario tests a concept's boundary only when that boundary bears on the purpose or a hard-to-reverse decision, and any other boundary is settled with the simplest rule as a one-line default.
- **Reason**: `domain-modeling` is loaded beside `grilling`, not through it, so its own scenario rule escaped the filter, and the glossary duty was about to be duplicated (spec-review-2 SR2-F1).
- **Trade-off**: a concept boundary that seems minor but later matters surfaces only as a one-line default the user must notice.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.38 · Collaborators are passed in, runtime facilities are mocked
- **Choice**: everything outside the behaviour a Scenario describes is faked (D-prevent-overengineering.18), by one of two mechanisms chosen by what the thing is. Collaborators, objects the project or a third party provides with behaviour of their own (repositories, gateways, HTTP clients, other core functionality such as `MakePayment`), are passed in as typed dependencies. A collaborator the project owns is faked through a structural `Protocol` (D-prevent-overengineering.17, .20). A third-party client whose library ships its own test double (for example `httpx.MockTransport`) is passed in real, configured with that double, and no `Protocol` or fake class is written for it; a third-party client without one is faked through a `Protocol`. This applies to code that holds the client, which is the periphery: a core module never takes a third-party client, but reaches the outside system through a structural `Protocol` (D-prevent-overengineering.20) that its tests fake, and the peripheral adapter that implements it takes the real client. Runtime facilities, part of the language itself (the clock, sleeping, randomness, environment variables), are read directly in the code and mocked with the test framework (for example `unittest.mock.patch` or `freezegun`); they are never parameters and need no `Protocol`. The ban on `sleep=`, `clock=`, `transport=` and `now=` parameters stands.
- **Reason**: the user wants time mocked and the rule consistent; one question, "an object with its own behaviour, or part of the runtime?", decides the mechanism for every case and keeps dependency injection for what matters.
- **Trade-off**: a test that mocks a runtime facility is tied to where the code reads it, for example the module path given to `patch`.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-11-29 by prevent-overengineering (spec-review-3 SR3-F1): reversed from a passed-in `Clock` `Protocol`, which came from the agent misreading the user's answer; then widened from time alone to all runtime facilities, split from collaborators.
- **Changed**: 2026-11-30 by prevent-overengineering (full audit, question 4): a third-party client uses its library's own test double when one exists, instead of a project-written `Protocol` and fake.
- **Changed**: 2026-11-30 by prevent-overengineering (Verifier round 4 follow-up): the library's test double applies to periphery code; a core module reaches an outside system through a `Protocol` its tests fake, as D-prevent-overengineering.20 says. "Other core services" became "other core functionality" (D-prevent-overengineering.41).

### D-prevent-overengineering.39 · "The scope" means the size
- **Choice**: "the scope", as a noun on its own, means the Small, Medium, Large or Complex size of a feature. What a feature includes and excludes is its boundary; `specify.md`'s "Keep the scope fixed" becomes "Keep the feature's boundary fixed". Established phrases keep their everyday meaning: "in scope", "out of scope", the spec section "Out of Scope", "scope creep" and "Scope Guardrail".
- **Reason**: the bare word "scope" meant two things in `specify.md`; the established phrases are standard English that nobody misreads, and renaming them would be churn.
- **Trade-off**: "scope" still appears in boundary phrases, so a reader has to tell "the scope" apart from "in scope".
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-11-29 by prevent-overengineering (spec-review-3 SR3-F2): narrowed from every use of "scope" in the skills to the bare noun; now decided by the user.

### D-prevent-overengineering.40 · The Scenarios set the tests
- **Choice**: a feature gets one test per `test` Scenario and no test without a Scenario. The Test Coverage Matrix in `tasks.md` keeps only the mechanics for each layer: the test type, where the tests live and the command that runs them. The depth targets by code layer are deleted from `tasks.md`, `implement.md` and `validate.md`: "all branches", error and failure paths for every route, standalone repository tests, and the statement that the default may exceed the repository's depth.
- **Reason**: the layer targets demanded tests that no Scenario asks for, the same way the sweep demanded requirements; D-prevent-overengineering.18 already says a test exists to prove one behaviour a Scenario names. An error path or a query that matters gets a Scenario through the grill or the risk check, and then a test.
- **Trade-off**: branch and error-path coverage that no Scenario names is no longer written, so a gap in the Scenarios is a gap in the tests.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.41 · One design vocabulary
- **Choice**: the design vocabulary of `design.md` (modules, components and connectors, allocation, core, periphery, `Protocol`) is used in every skill. `codebase-design` keeps its own ideas as extra terms on top of it: depth, leverage, locality, seam and adapter. It states the mapping once: a seam is where a module's public interface lives, where callers and tests meet it; a `Protocol` sits at a seam only in the two cases D-prevent-overengineering.20 allows: toward an outside system or volatile periphery, or where a test must fake what is behind it; an adapter is whatever satisfies the interface at a seam, the real class or a test's fake. It no longer forbids "component". `improve-codebase-architecture` and its HTML report use the same vocabulary.
- **Reason**: two skills described design in different words and one forbade the other's, while `tdd` sent Execute to the second; the three-structure frame is the one the user chose, and the deep-module ideas add depth and locality to it.
- **Trade-off**: `codebase-design` and the architecture report drift from their upstream wording, and readers learn two layers of terms.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-11-30 by prevent-overengineering (K9 worker blocker): a seam keeps its original meaning, where a module's public interface lives; a `Protocol` sits there only when a test must fake what is behind it.
- **Changed**: 2026-11-30 by prevent-overengineering (K10 worker report): the `Protocol` sentence names both cases D-prevent-overengineering.20 allows, not only the test case.

### D-prevent-overengineering.42 · CONTEXT.md holds the domain model
- **Choice**: `CONTEXT.md` holds the domain model, not only a glossary. After the term definitions it has two short sections: "Relationships" (how the terms relate, for example "a Contract has many Invoices; an Invoice belongs to exactly one Contract") and "Rules" (rules that always hold and lifecycles, for example "an Invoice's total never changes after it is issued" and "an Invoice goes Draft, Issued, Paid, and never backwards"). Each entry is one line, is written when the grill settles it and never invented, and holds no implementation details. Every grill reads the whole file before its first question and keeps it current. `domain-modeling` owns the format.
- **Reason**: the domain-driven grill (D-prevent-overengineering.33) settles relationships, rules and lifecycles, but only term definitions had a home, so the rest was scattered across feature specs and records that later features do not open.
- **Trade-off**: a rule may appear both in `CONTEXT.md` and as an acceptance criterion of the feature that built it, and the two have to be kept in step.
- **Binds**: project · **Decided by**: user

### D-prevent-overengineering.43 · The approach question needs real alternatives
- **Choice**: Design asks the approach question only when real alternatives exist, at every scope. When one approach is plainly right, Design takes it and records it as a Decision with `Decided by: agent`.
- **Reason**: "always ask" at Large and Complex forced two or three alternatives to be invented, against D-prevent-overengineering.6.
- **Trade-off**: at Large and Complex scope the user no longer sees alternatives the agent judged not real.
- **Binds**: project · **Decided by**: agent

### D-prevent-overengineering.44 · The agent picks each Task's tools
- **Choice**: Tasks has no mandatory question about which MCPs and skills each Task uses. The agent picks them and names them in the Task only when the Task needs one; the user overrides them when reviewing `tasks.md`.
- **Reason**: the question was asked for every feature and was menial, against D-prevent-overengineering.6.
- **Trade-off**: a wrong tool choice is caught only when the user reads `tasks.md`.
- **Binds**: project · **Decided by**: agent

### D-prevent-overengineering.45 · During Execute, ask only what matters
- **Choice**: while building, the agent asks the user only when a doubt bears on the purpose or is hard to reverse. Any other doubt is settled with the simplest reading, noted in the commit body or as a `SPEC_DEVIATION`.
- **Reason**: `coding-principles.md` told the agent to ask whenever it was uncertain and to present every interpretation, the behaviour D-prevent-overengineering.6 removed from the grill.
- **Trade-off**: a doubt the agent wrongly judges minor is seen only in a commit body.
- **Binds**: project · **Decided by**: agent

### D-prevent-overengineering.46 · The reviewers guard the domain rules
- **Choice**: the Spec Reviewer checks that the Problem Statement states the purpose and names the core, that criteria, Scenarios and module names use the terms of `CONTEXT.md`, and that every term, relationship and rule the Session path settled was written to `CONTEXT.md`. The Change Reviewer checks that module, function and test names use those terms. Both read `CONTEXT.md` first.
- **Reason**: the user reports that agents keep forgetting the domain-modeling rules, and nothing checked them; that report is the need this check serves (D-prevent-overengineering.2).
- **Trade-off**: every review reads the glossary and spends effort on naming.
- **Binds**: project · **Decided by**: agent

### D-prevent-overengineering.47 · A record's Context states the purpose
- **Choice**: the Context of every Grilling Record states the purpose the grill settled, in one line. For a feature it repeats the spec's Problem Statement; a grill without a spec has no other place for it.
- **Reason**: D-prevent-overengineering.8 makes the purpose the anchor of every grill, and D-prevent-overengineering.24 gave it a home only in specs.
- **Trade-off**: one more required line in each record.
- **Binds**: project · **Decided by**: agent

### D-prevent-overengineering.48 · Older contradictions are cleaned up in this feature
- **Choice**: this feature also removes two contradictions it did not cause: `prototype/LOGIC.md` and `prototype/UI.md` stop telling the agent to lift or fold prototype code into the real code, so `prototype/SKILL.md` no longer needs its override note; and `sub-agents.md` describes a phase as one Ticket. The mutation-testing tiers in `validate.md` and the message at `validate_scenarios.py:132` stay as they are.
- **Reason**: the user wants the skills to stop contradicting each other, and each of these is a removal.
- **Trade-off**: the feature grows by four small Tasks.
- **Binds**: feature · **Decided by**: agent

## Consequences

- Every grill is domain-driven: it reads `CONTEXT.md` first, states the purpose in the glossary's terms, models the domain, and writes each settled term to the glossary at once. `specify.md` runs `grilling` as its core and adds only spec-specific steps; patterns, libraries and code structure wait for Design (spec-review-1).
- `skills/spec-driven/references/implement.md`, `standards.md`, `coding-principles.md`, `SKILL.md` and `tdd/mocking.md` state one test rule: every test proves the behaviour one Scenario names, in the Core or in periphery code a Scenario names, the Scenario draws the line and sets how many tests exist, everything outside it is faked by the mechanism of D-prevent-overengineering.38, no config-only or mock-only tests, and broken tests that break the rule are removed (spec-review-1, spec-review-2, full audit).
- `skills/domain-modeling/SKILL.md` owns what is written and puts its scenario habit under the grill's filter; `grilling` owns what is asked (spec-review-2).
- Failure-mode checks in the reviewers and `standards.md` read the Grilling Records first: accepted risks are not raised, unaddressed ones are sent back to the user to grill (spec-review-1).
- `skills/grilling/SKILL.md` stops asking "relentlessly about every aspect": every grill starts from the purpose, asks only about the purpose, hard-to-reverse decisions and same-or-lower-cost improvements, settles menial branches as one-line defaults, and recommends the simplest option meeting the need. This changes `/grill-with-docs` and every other skill that loads `grilling`.
- `skills/spec-driven/references/specify.md` loses the implicit-requirement sweep as a form: no sweep table, no `N/A` rows, no one-question-per-dimension rule. The dimensions stay as a private risk check. The agent proposes the scope and the user confirms it; every later change is asked.
- `skills/spec-driven/references/design.md` is reframed around modules, component-connector and allocation, with Middle Out weighting, typed public interfaces for the core, one typed line per peripheral part, only the public side recorded, coupling stated for the core, and Postel's law at outside connectors. The 3+-things split tip and "Interfaces first" go.
- Everything outside a Scenario's behaviour is faked: collaborators (repositories, gateways, HTTP clients, other core functionality) are passed in, those the project owns faked through a structural `Protocol` and third-party clients in the periphery configured with their library's own test double, while the core reaches an outside system only through a `Protocol`; runtime facilities (the clock, sleeping, randomness, environment variables) are read directly and mocked with the test framework (D-prevent-overengineering.38). Test-only parameters stay banned.
- "The scope" on its own means the Small, Medium, Large or Complex size; what a feature includes is its boundary; established phrases such as "scope creep" keep their meaning (D-prevent-overengineering.39).
- Both reviewers judge a ninth dimension, Simplicity, which can remove, merge or simplify; every additive Finding must cite a need or a concrete case.
- `skills/spec-driven/SKILL.md` gains a Critical Rule stating the need test, and its scope table loses the sweep column.
- Off-limits from now on: recommending an option because it is more rigorous; adding a requirement, type, guard or Scenario without a named need; test-only parameters; core-level structure in the periphery; changing a confirmed scope without asking.
- After the full audit: one design vocabulary across `design.md`, `codebase-design` and `improve-codebase-architecture` (D-prevent-overengineering.41); `CONTEXT.md` holds terms, relationships and rules (D-prevent-overengineering.42); no file presets the scope to Small; the layer-based coverage targets are gone from `tasks.md`, `implement.md` and `validate.md` (D-prevent-overengineering.40); both reviewers guard the domain rules (D-prevent-overengineering.46).
- Unchanged: Tickets and the Execute flow. `tasks.md` loses its coverage depth targets and its mandatory tools question; `validate.md` loses its layer coverage rows; `lessons.md` loads confirmed lessons at every Design; `sub-agents.md` describes a phase as one Ticket and a mechanical batch as periphery work, and `SKILL.md`'s model tier note, the Task-without-tests wording of `implement.md` and `tasks.md`, and `memory.md`'s Handoff example drop the same layer examples. The closure gate keeps its structure but asks about an ambiguity only when it bears on the purpose, and Execute's test rules in `implement.md` follow D-prevent-overengineering.18 and .35.
- Deferred: voiding Execution Approval when the plan is edited after approval; fitness functions and coupling metrics; a prototype mode.

## Related

- Spec: `.specs/features/prevent-overengineering/spec.md`
- Reviews: `.specs/features/prevent-overengineering/spec-review-1.md` (SR1; changed D-prevent-overengineering.15, .18, .19, .22, .23, .24, .27 and added .32 to .36), `.specs/features/prevent-overengineering/spec-review-2.md` (SR2; changed .15, .17, .18, .20, .24, .26, .33 and added .37), `.specs/features/prevent-overengineering/validation.md` (Verifier round 1 gaps; added .38 and .39), `.specs/features/prevent-overengineering/spec-review-3.md` (SR3; changed .38 and .39); the full audit of 2026-11-30 changed .18, .25, .27, .35 and .38 and added .40 to .48; Verifier round 3 changed D-grill-in-spec-driven.2 and .20
- Terms, relationships and rules added or changed in `CONTEXT.md`: terms Need (changed by SR1-F7), Core, Periphery, Collaborator and Runtime facility (full audit), Grandfathered Test (changed by SR3-F3); the Relationships section (Ticket and Task, Core and Periphery, test and Scenario) and the Rules section (the need rule, what a test fakes, the order of the flow), added by K12; the Collaborator term reworded by K13
- Verifier follow-ups that rewrote Decisions: round 4 rewrote D-prevent-overengineering.38 (the library's test double stays in the periphery); round 5 rewrote .18 (a test proves the behaviour one Scenario names, Core or periphery) and reworded .17.
- Other records and legacy decision sources this one builds on or changes: `.specs/decisions/grill-in-spec-driven.md`: D-grill-in-spec-driven.29 (the sweep closes the grill) and the sweep clause of D-grill-in-spec-driven.14 were rewritten in place by spec-review-1 SR1-F1, and D-grill-in-spec-driven.26 and .28 by the full audit; its other Decisions stand, including the Binds test D-grill-in-spec-driven.10; `docs/adr/0001-only-execution-approval-authorizes-building.md` (unchanged); `docs/adr/0002-scenarios-not-tests-are-the-contract.md` (D-prevent-overengineering.18 builds on it; D-prevent-overengineering.35 narrows its claim-or-drop rule for touched tests that break the test rule)
