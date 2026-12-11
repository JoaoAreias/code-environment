# Standards

One rule list, read by everyone who writes or judges code: Specify, Design, Execute, the Verifier, the Spec Reviewer and the Change Reviewer. The author applies it while building; the reviewers check the same list.

`<skill-dir>` below is the `spec-driven` skill directory.

---

## 1. Repo Standards: discover, record, obey

A **Repo Standard** is a rule the codebase documents about how its code must be written. Look in:

- Agent rule files: `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/`, `.claude/rules/`, `.github/copilot-instructions.md`
- Rule files of other planning tools: `.kiro/steering/` (Kiro's steering files) and `openspec/config.yaml` (OpenSpec's project context and rules). A teammate who plans with one of these tools wrote rules there that bind work in the same repository.
- Contributor docs: `CONTRIBUTING.md`, `CODING_STANDARDS.md`, `STYLEGUIDE.md`, `docs/` pages on standards, style, conventions or guidelines
- Tool config: linter, formatter and type-checker settings (`eslint`, `biome`, `ruff`/`pyproject.toml`, `golangci`, `rubocop`, `tsconfig.json` strictness, `.editorconfig`)
- Active Decisions that bind the project: every Decision with `Binds: project` in an `active` Grilling Record whose Areas overlap the paths this feature touches (or are `*`). Find them with the read rule in [decisions.md](decisions.md): run its discovery first, then read `summary.md` and open the records that apply. The legacy decision sources that file lists (`docs/adr/`, an old `## Decisions` log in `.specs/STATE.md`) count the same way where they set a convention.

Do not rely on this list of names alone. The discovery listing in [decisions.md](decisions.md) section 0 shows the rule files and standards documents this repository really has, including ones from other tools; read what it shows.

Rules a tool already enforces are not re-checked by hand. Flag only code that switches a rule off (`eslint-disable`, `# noqa`, `# type: ignore`, `@ts-ignore`, `//nolint`) without a stated reason.

**Record** them in the Spec's `## Standards` section: each source file, then one line per rule that touches this feature. `none found - Smell Baseline only` is a valid entry.

**Precedence:** a Repo Standard always beats the Smell Baseline. When a Repo Standard endorses a pattern the baseline would flag, the smell is suppressed.

---

## 2. Smell Baseline

Design smells checked in every codebase (Fowler, *Refactoring*, ch. 3, plus two agent-specific ones). Each is a **judgment call**: write "possible Feature Envy", say why, never call it a violation. Each entry reads *what it is* → *how to fix*.

- **Mysterious Name**: a name that does not reveal what the thing does or holds. → Rename; if no honest name comes, the design is murky.
- **Duplicated Code**: the same logic shape in more than one place in the change. → Extract the shared shape and call it from both.
- **Feature Envy**: a function that works on another object's data more than its own. → Move it to the data it envies.
- **Data Clumps**: the same few fields or parameters keep travelling together. → Bundle them into one type. Judged only in the core named by the spec, because its fix adds a type; not raised in the periphery, and not raised at all when no spec names a core.
- **Primitive Obsession**: a primitive or string standing in for a domain concept. → Give the concept its own small type. Judged only in the core named by the spec, because its fix adds a type; not raised in the periphery, and not raised at all when no spec names a core.
- **Repeated Switches**: the same `switch`/`if` cascade on the same type recurs. → First, one lookup table both sites share. Polymorphism, which adds types, is offered only in the core named by the spec.
- **Shotgun Surgery**: one logical change forces scattered edits across many files. → Gather what changes together into one module.
- **Divergent Change**: one module is edited for several unrelated reasons. → Split it so each module changes for one reason.
- **Speculative Generality**: abstractions, parameters or hooks for needs the Spec does not have. → Delete them; inline until a real need shows.
- **Message Chains**: long `a.b().c().d()` navigation the caller should not depend on. → Hide the walk behind one method.
- **Middle Man**: a class or function that mostly delegates onward. → Cut it; call the real target.
- **Refused Bequest**: a subclass that ignores or overrides most of what it inherits. → Drop the inheritance; use composition.
- **Legacy Path**: an older implementation kept beside its replacement only because a test still exercises it. → Delete the old path; claim or drop the test (section 3).
- **Semantic Duplicate**: new code that re-implements behavior existing code already provides, under different names. → Reuse or extend the existing code (section 4).

---

## 3. Tests

**Scenarios are the contract; tests are disposable proofs of them.** Every test proves exactly one Scenario and carries the Scenario's ID and its Given/When/Then text, copied verbatim from the Spec, in a docstring or comment:

```python
def test_rejects_expired_card():
    """
    Scenario: PAY-01.S2
      Given a card that expired last month
      When the customer pays
      Then the payment is declined with "card_expired"
    """
```

`python3 <skill-dir>/scripts/validate_scenarios.py <feature>` enforces the mechanics: unknown IDs, drifted text, missing proofs, tests that claim more than one Scenario, and (with `--since <base>`) Unclaimed Tests the Change touched.

### What a test runs and asserts

Every test proves the behaviour one Scenario names, in the Core or in periphery code a Scenario names, by running it for real and asserting what it produces. The Scenario draws the line. Everything its behaviour includes runs for real; when that includes a database query, the real repository runs against a local stand-in database. Everything outside it is replaced by a simple fake. Collaborators (repositories, gateways, HTTP clients, other core functionality the Scenario is not about) are passed in. A collaborator the project owns, or a third-party client whose library ships no test double, is faked through a small structural `Protocol`. A third-party client whose library ships a test double (such as `httpx.MockTransport`) is passed in real with that double, and no `Protocol` or fake class is written for it. Only periphery code holds a third-party client: a core module never takes one, but reaches the outside system through a `Protocol` its tests fake, and the peripheral adapter that implements that `Protocol` takes the real client. Runtime facilities (the clock, sleeping, randomness, environment variables) are read directly in the code and mocked with the test framework; they are never parameters. `<skill-dir>/../tdd/mocking.md` holds the full rule and the `GenerateInvoices` example.

- A test asserts what a fake received only when the behaviour is a message sent outside the system, such as a charge sent to the payment gateway or an email sent.
- No test only asserts a configuration value, and no test exists only to call a mock.

### Property-based tests

A property-based test is an allowed `test` proof for a Scenario whose Given ranges over many inputs ("Given any order total between 0.01 and 9999.99"), because it checks the rule over the whole range where one example checks a single point. Its proof type stays `test`, and it counts only under four conditions:

1. **One Scenario per test.** It proves exactly one Scenario, like any other test.
2. **A fixed seed.** It runs with a fixed seed, so every run generates the same inputs and a failure can be reproduced.
3. **The Scenario text in its docstring.** It carries the Scenario's ID and Given/When/Then text verbatim, as above.
4. **The project's own library.** It uses the property-testing library the project already has. A project without one proves the Scenario with example tests; no dependency is added for this.

### Behavior Test or Implementation-Coupled Test

A **Behavior Test** exercises the public interface, asserts the outcome the Scenario names, and survives any refactor that keeps that outcome. Two questions decide it:

1. Would the test still pass under a plausible *wrong* implementation? Then it is shallow.
2. Would the test fail under a refactor that changes no behavior? Then it is **Implementation-Coupled**.

A useful test fails in case 1 and passes in case 2.

Red flags for Implementation-Coupled Tests:

- Fakes code the Scenario's behaviour includes, or asserts call counts or call order on a fake when the behaviour is not a message sent outside the system.
- Calls private methods or reads private state.
- Verifies through a side door (a raw DB query, a log line) when the public interface can show the outcome.
- Its name or Scenario describes *how* ("calls paymentService.process"), not *what* ("payment is declined").
- Asserts on structure (snapshot of internals, exact SQL text) rather than on the result.

Shallow-test red flags: no assertion, tautologies, "does not throw" as the only check (unless not throwing is the behavior), happy path only when the Spec lists failure modes.

### Scenario quality (proposed tests, judged at planning)

A Scenario is a good proposed test when it uses concrete values, names one observable outcome reachable through the public interface, and describes behavior a user or caller cares about.

Failure modes (partial failure, rollback, retries and idempotency, concurrency, external-dependency failure) follow the feature's Grilling Records, so read them first:

- A risk the grill decided to accept needs no Scenario and is not raised.
- A risk the grill decided to handle needs at least one Scenario that covers its failure mode. A missing one is a Major Finding.
- A risk that applies to the feature and that no record addresses is not a Scenario to add. Raise it as a Thought Partnership Finding that names the concrete case and asks the user to grill it.

### Touch it, claim it or drop it

Tests written before Scenarios existed are **Grandfathered** while no Change touches them. When a Change modifies or breaks one, it must either:

- be claimed by a Scenario back-filled into the Spec (it becomes contract), or
- be rewritten or removed as an **Unclaimed Test**.

Never keep old production code alive to satisfy an unclaimed test. Record each removal as a Claim in the commit body: `Removed test: <file>::<name> - unclaimed; asserted <what it checked>`.

A test that a Change modifies or breaks and that does not follow "What a test runs and asserts" (it only asserts a configuration value, only calls a mock, or asserts what a fake received when the behaviour is not an outbound message) is removed. It is not repaired, and it is not claimed by a back-filled Scenario. Record the removal as a Claim in the commit body: `Removed test: <file>::<name> - breaks the test rule; asserted <what it checked>`. When the behaviour it touched is part of a Scenario, a new test that follows the rule proves that Scenario.

---

## 4. Search before you add

Before adding a capability (Specify), a component (Design), or any new exported function, class or module (Execute), look for an existing equivalent:

1. `graphify update .` (incremental; cheap after the first build). If `graphify` is missing, stop and tell the user: duplicate detection has no evidence without it.
2. `python3 <skill-dir>/scripts/graph_queries.py symbols --match <concept words and synonyms>`. Search by concept ("money,amount,cents,parse,decimal"), not only by the name you planned.
3. `graphify query "<question>"` and `graphify explain "<candidate>"` to see how a candidate is used.
4. `rg` for literal domain terms the graph cannot see (string keys, config names, SQL).
5. Read the candidates. Reuse or extend an equivalent; build new only when none fits.

Record what you searched:

- Specify: `## Existing Capabilities` (queries, findings, and why this is not a Redundant Feature)
- Design: the reuse table in `design.md`
- Execute: one line in the commit body, `Searched: <terms> -> reused <symbol>` or `Searched: <terms> -> none equivalent`

Reviewers treat these records as Claims and re-check them.

**Keep the graph cache.** `graphify-out/` holds the code graph these searches read. It may be gitignored or listed in `.git/info/exclude`; ignored does not mean disposable. `graphify-out/` is never deleted: do not remove it, clean it up, move it or remove any file inside it, in any phase, including with `git clean -x` or to make a tree look clean. Refresh it with `graphify update .` and nothing else.
