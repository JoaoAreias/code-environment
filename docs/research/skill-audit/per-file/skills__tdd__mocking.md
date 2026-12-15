# Audit of `skills/tdd/mocking.md`

- **Words**: 1054 · **Lines**: 86
- **What the file is for**: It tells the `tdd` loop what a Scenario's test runs for real, what it fakes and how the fake gets in (typed parameter, structural `Protocol`, library test double, or framework patch), and what the test asserts.
- **Files read completely besides this one**: `skills/tdd/SKILL.md`, `skills/tdd/tests.md`, `skills/codebase-design/SKILL.md`, `skills/codebase-design/DEEPENING.md`, `skills/spec-driven/references/standards.md`, `skills/spec-driven/references/design.md`, `skills/spec-driven/references/implement.md`

## Summary

The rule set is sound and this file is the right single home for it. Its main problem is repetition. The same few rules (which client gets a `Protocol`, when a library test double is used instead, runtime facilities are patched and are never parameters, assert a fake's input only for outbound messages) appear two or three times inside the file (L7, L39, L43, L8/L39, L10/L85). `standards.md` L68 and `implement.md` L88 also restate almost all of it in full. L10 says the second Scenario "fakes … the database", but L5 says the repository is faked. L14 tells every function to take "other core functionality" as a parameter, and that clashes with codebase-design's deep-module guidance. The file could lose about 310 words, about 30%.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L10 | 118 | 68 | "Example: `GenerateInvoices` reads contracts through a `ContractRepository` and charges each invoice through `MakePayment`, which is also core functionality." | Example: `GenerateInvoices` reads contracts through `ContractRepository` and charges each invoice through `MakePayment`, also core. Scenario "one invoice per active contract": real `GenerateInvoices`, fake `ContractRepository` and fake `MakePayment`, so nobody is paid. Scenario "each invoice is charged": real `GenerateInvoices` and `MakePayment`; fake `ContractRepository` and payment gateway. Scenario "a cancelled contract is not invoiced", where the SQL in `ContractRepository` picks the active contracts: real `ContractRepository` against a local stand-in database. |
| L5 | 74 | 44 | "Everything the Scenario's behaviour includes runs for real. When the Scenario describes a flow across several pieces of functionality, all of them run for real." | Everything the Scenario's behaviour includes runs for real. When that includes a database query, the real repository runs against a local stand-in database (in-memory SQLite, PGLite or similar), so only the server is replaced; otherwise the repository is outside the line and is faked. |
| L7 (up to "…is written for it.") | 95 | 75 | "**Collaborators** are objects the project or a third party provides with behaviour of their own: repositories and databases, gateways and HTTP clients…" | **Collaborators** have behaviour of their own: repositories, databases, gateways, HTTP clients, and core functionality the Scenario is not about, such as `MakePayment`. They are passed in as typed dependencies. Fake one the project owns, or a third-party client whose library ships no test double, through a small structural `Protocol`. A third-party client whose library ships a test double (such as `httpx.MockTransport`) is passed in real with that double; write no `Protocol` or fake for it. |
| L3 | 59 | 41 | "Every test proves the behaviour one Scenario names. That behaviour is usually in the Core, and it may be periphery code…" | Every test proves the behaviour one Scenario names, usually in the Core. Periphery code (such as downloading rates from an outside API) gets a test only when a Scenario names it. The Scenario draws the line of what is under test. |

Three smaller passages would save about 28 words together: L14 (56 to 44 words, by folding the rationale sentence into the rule), L27 (by cutting "Such a parameter is a test hook, not a dependency" down to one clause) and L86 (by merging "Coverage is wanted, but only from…" into the preceding sentence).

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L10 vs L5 (same file) | L10: "its test runs `GenerateInvoices` and `MakePayment` for real and fakes only the database and the payment gateway" | `skills/tdd/mocking.md` L5 | "When it does not, the repository lies outside the line and is faked." | L5 and the first Scenario of L10 fake the repository (`ContractRepository`) when the query is not the behaviour. The second Scenario says the database is faked. A reader can take that to mean an in-memory database stand-in, which L5 reserves for Scenarios whose behaviour includes the query. | L5: write "fakes only `ContractRepository` and the payment gateway" in L10. | medium |
| L14 | "A function receives each dependency it really uses as a typed parameter: a repository, an HTTP client, a payment gateway, other core functionality." | `skills/codebase-design/SKILL.md` L62, L95 (also `skills/spec-driven/references/design.md` L96) | "A deep module can be internally composed of small, swappable parts; they just aren't part of the interface." / "fewer params make test setup simpler" | Read literally, L14 makes every core function that a function calls into a parameter, which puts its internal parts on its interface. codebase-design keeps internal parts off the interface, and design.md leaves helper functions to Execute. L7 already narrows the rule to "core functionality the Scenario is not about". L14 drops that limit. | codebase-design. Narrow L14 to the collaborators of L7 (I/O, and core functionality a Scenario's test must replace). | low |
| L27 | "A function never takes a parameter that exists only for tests, such as `sleep=`, `clock=`, `transport=` or `now=`." | `skills/codebase-design/DEEPENING.md` L19 | "The deep module owns the logic; the transport is injected as an **adapter**. Tests use an in-memory adapter." | DEEPENING tells the reader to inject a transport so tests can swap it. mocking.md names `transport=` as a forbidden test hook. The two most likely mean different things (a port with an adapter, versus an `httpx` transport keyword), but a small model reading both gets opposite instructions about "transport". | mocking.md's rule. Change DEEPENING's wording to "the remote service is reached through a port, with a production and an in-memory adapter". | low |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L7 (last two sentences, 42 words) | "Only periphery code holds a third-party client. A core module never takes one: it reaches the outside system through a small structural `Protocol`…" | `skills/codebase-design/DEEPENING.md` L25, `skills/spec-driven/references/standards.md` L68, `skills/spec-driven/references/implement.md` L88; design.md L102 implies it | paraphrase | `skills/spec-driven/references/design.md` step 5, where the core's dependencies are decided. It is a design rule and this file already cites step 5 for it. Keep a one-clause pointer here. |
| L43 (last sentence, 28 words) | "Design allows such a `Protocol` in exactly two cases: toward an outside system or volatile periphery, and for a dependency a Scenario's test must fake…" | `skills/spec-driven/references/design.md` L102; also `skills/codebase-design/SKILL.md` L22 | paraphrase | `skills/spec-driven/references/design.md` L102 |
| L39 (last sentence, 32 words) | "When behaviour depends on the time, a sleep, randomness or an environment variable, the code reads it directly and the test patches it…" | `skills/tdd/mocking.md` L8 | paraphrase | `skills/tdd/mocking.md` L8 |
| L85 (second sentence, 25 words) | "In the charging Scenario above, the test runs the real `MakePayment` and asserts the charges the fake gateway received, because sending them is the behaviour." | `skills/tdd/mocking.md` L10 | paraphrase | `skills/tdd/mocking.md` L85 first sentence (the rule). Drop the restatement of L10. |
| L43 (second sentence, 23 words) | "Such fakes are for collaborators the project owns, such as `ContractRepository` and `MakePayment`, and for third-party clients whose library ships no test double." | `skills/tdd/mocking.md` L7 | paraphrase | `skills/tdd/mocking.md` L7 |
| L39 (16 words) | "`httpx` ships `MockTransport` as its own test double, so no `Protocol` or fake client is written." | `skills/tdd/mocking.md` L7 | paraphrase | `skills/tdd/mocking.md` L7 |
| L3-L8 (the whole rule, ~390 words) | "Every test proves the behaviour one Scenario names… Everything outside it is replaced by a simple fake." | `skills/spec-driven/references/standards.md` L68; `skills/spec-driven/references/implement.md` L88 | summary (each restates nearly every sentence, about 190 words each) | `skills/tdd/mocking.md`. standards.md already says this file "holds the full rule". standards.md L68 and implement.md L88 should shrink to one pointer sentence. No words go from this file. |
| L84-L86 | "It asserts what a fake received only when that is the behaviour: a message sent outside the system…" / "A test never asserts only a configuration value…" | `skills/spec-driven/references/standards.md` L70-L71; `skills/spec-driven/references/implement.md` L88, L186, L193; `skills/spec-driven/SKILL.md` L31; `skills/spec-driven/references/coding-principles.md` L44; `skills/tdd/tests.md` L55 | paraphrase | `skills/tdd/mocking.md`. This is the file the loop reads while writing the test. The removal rule for broken tests is a separate rule and stays in standards.md section 3. No words go from this file. |
| L14-L25 | "A function receives each dependency it really uses as a typed parameter… It never builds that dependency inside itself." | `skills/codebase-design/SKILL.md` L71-L80 ("Accept dependencies, don't create them.") | paraphrase | `skills/tdd/mocking.md`, which Execute loads on every Task. codebase-design is consulted only when an interface's shape is in question. No words go from this file. |
| L3 | "Periphery code that no Scenario names gets no test of its own." | `skills/spec-driven/references/tasks.md` L119 | identical | `skills/tdd/mocking.md`, where the test is written. tasks.md decides it at planning time too, so both stay. No words go from this file. |

Words that could go from this file: 42 + 28 + 32 + 25 + 23 + 16 = 166.

## 4. Serves no purpose

None found. Every passage supports useful tests (5), low coupling (2), design conformance (3) or reuse of library test doubles (4).

## Totals

- Words now: 1054
- Words saved by shortening: 146 (118 in the table, 28 in the smaller passages)
- Words that are covered elsewhere and could go from this file: 166
- Words that serve no purpose: 0
- Estimated words left: 742
