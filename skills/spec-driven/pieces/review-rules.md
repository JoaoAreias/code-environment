# Review Rules

The rules a reviewer judges a plan or a Change by.

## Repo Standards

The Review context lists the Repo Standard sources and the lint configs, and the spec's `## Standards` section names the rules that touch the feature. A Repo Standard beats the Smell Baseline: when a Repo Standard endorses a pattern the baseline would flag, do not raise the smell. Do not re-check by hand a rule a tool already enforces. Flag only code that switches a rule off (`eslint-disable`, `# noqa`, `# type: ignore`, `@ts-ignore`, `//nolint`) without a stated reason.

## Smell Baseline

Each smell is a **judgment call**: write "possible Feature Envy", say why, and never call it a violation. A smell marked *core only* is fixed by adding a type, so raise it only in the core the spec names: never in the periphery, and not at all when no spec names a core. Severity follows the report format.

- **Mysterious Name**: a name that does not say what the thing does or holds. Fix: rename.
- **Duplicated Code**: the same logic shape in more than one place in the Change. Fix: extract the shared shape.
- **Feature Envy**: a function that works on another object's data more than its own. Fix: move it to that data.
- **Data Clumps** (*core only*): the same few fields or parameters keep travelling together. Fix: bundle them into one type.
- **Primitive Obsession** (*core only*): a primitive standing in for a domain concept. Fix: give the concept its own small type.
- **Repeated Switches**: the same `switch` or `if` cascade on the same type recurs. Fix: one lookup table both sites share.
- **Shotgun Surgery**: one logical change forces scattered edits across many files. Fix: gather what changes together.
- **Divergent Change**: one module is edited for several unrelated reasons. Fix: split it.
- **Speculative Generality**: abstractions, parameters or hooks for needs the Spec does not have. Fix: delete them.
- **Message Chains**: long `a.b().c().d()` navigation. Fix: hide the walk behind one method.
- **Middle Man**: a class or function that mostly delegates onward. Fix: call the real target. An adapter that implements a core `Protocol` for a third-party client is not a Middle Man, and neither is a route or adapter that only hands on to the module that holds the business rule.
- **Refused Bequest**: a subclass that ignores most of what it inherits. Fix: use composition.
- **Legacy Path**: an older implementation kept beside its replacement only because a test still exercises it. Fix: delete the old path; claim or drop the test.
- **Semantic Duplicate**: new code that re-implements behavior existing code already provides, under other names. Fix: reuse or extend the existing code.

## Tests

- Every test proves exactly one Scenario and carries its ID and Given/When/Then text, copied verbatim from the Spec.
- A test runs for real the behaviour its Scenario names and fakes only what lies outside it. It asserts what a fake received only when the behaviour is a message sent outside the system. No test only asserts a configuration value or only calls a mock.
- A test is **shallow** when it would still pass under a plausible wrong implementation, and **Implementation-Coupled** when it would fail under a refactor that changes no behavior: it fakes code the Scenario's behaviour includes, calls private methods, or checks through a side door the public interface could show.
- A test that proves a Scenario is never weakened, skipped or deleted to make the suite pass.
- A pre-existing test that a Change touches and that claims no Scenario is claimed by a back-filled Scenario or removed. A touched test that breaks the rule above is removed. Each removal has a `Removed test:` line in the commit body.
- A good Scenario uses concrete values and names one observable outcome reachable through the public interface.

## Failure modes

Failure modes (partial failure, rollback, retries and idempotency, concurrency, an outside dependency failing) follow the feature's Grilling Records. A risk the grill accepted is not raised. A risk the grill decided to handle that no Scenario covers is a Major Finding. A risk that applies to the feature and that no record addresses is a Thought Partnership Finding that names the concrete case and asks the user to grill it; it is never a Scenario to add.

## Needs

Every addition names the need it serves: a requirement, a Scenario, a type, a parameter, a module, a guard or a step. A need is something the user stated, or something an existing Acceptance Criterion, Repo Standard or active Decision already requires. An addition with no need is a Simplicity Finding. A need the author only suspects belongs in a question to the user, never in the plan as a default. Type annotations never count as additions. A Finding of yours that adds something follows the same rule.

## The five lenses

One check each, and each names what to compare. A miss is a Finding. The report's `## Lens checks` table gets one row per lens, saying what you compared.

- **Domain.** Set the record's glossary pass beside `CONTEXT.md`: a Relationship or Rule that the criteria change or extend, and that the pass marks `keeps` or leaves out, is a Finding. Run `git diff <base> -- '*CONTEXT.md'` and compare it with the record's `Glossary` lines: a line that quotes something the diff does not hold is a Finding.
- **Questions.** For each question in the Session path, name its kind: the purpose, a hard-to-reverse decision, or an idea of improvement. A question the request's own text answers, or one about the code's shape asked while specifying, is a Finding.
- **Design.** Take the design's table of business rules, or the Tasks' `Where` when there is no design. A business rule whose module is also its interface (a route, a command, an adapter) is a Finding; for a built Change, read the imports of that module: a web framework or a database client there is a Finding. Keeping a part's own logic apart from the interface it talks through is never raised as Periphery with core-level structure, as an abstraction between parts that never change apart, or as a Middle Man.
- **Tests.** Read each criterion's `Boundaries` line against the criterion and the code it runs through: a kind marked `none` that has a case is a Finding. For `meanwhile`, list the Waiting points of that code (an `await`, a subscription, a timer, a background task): one that can overlap the action and has no Scenario is a Finding. In the test files of a Change, search for private names of production code and for assertions on a fake's calls, a configuration value or a declared shape; each is a Finding.
- **Repo Standards.** Compare the new code and tests with the existing files beside them and with the rule files: a different layout, naming or style with no reason given is a Finding.

## Claims

The spec's `## Existing Capabilities`, the design's reuse table and each commit's `Searched:` line are Claims. Re-run the search they describe and check the result.

Next: `report-format.md`
