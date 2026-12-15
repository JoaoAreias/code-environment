# Audit of `skills/codebase-design/DEEPENING.md`

- **Words**: 563 · **Lines**: 37
- **What the file is for**: Tell an agent how to deepen a cluster of shallow modules: classify its dependencies into four categories, place seams, and replace the old tests with tests at the new interface.
- **Files read completely besides this one**: `skills/codebase-design/SKILL.md`, `skills/codebase-design/DESIGN-IT-TWICE.md`, `skills/tdd/mocking.md`, `skills/spec-driven/references/design.md`, `skills/spec-driven/references/standards.md`. Read in part: `skills/tdd/SKILL.md` L25-L50, `skills/tdd/tests.md` L1-L60, `skills/improve-codebase-architecture/HTML-REPORT.md` L47 and L120, `skills/improve-codebase-architecture/SKILL.md` L13.

## Summary

About half of the file repeats rules whose home is elsewhere. The category 4 paragraph (L25) restates `tdd/mocking.md` L7 almost word for word. The seam bullets (L29-L30) repeat `SKILL.md` L62 and L65, which the reader has already loaded. The test bullets (L34-L37) repeat `standards.md` section 3, `SKILL.md` L64 and `tdd/tests.md`. What only this file says is the four-category classification, the ports-and-adapters recommendation, and "a test that proves a Scenario is rewritten at the new interface". There is one real conflict: L7 says the dependency category decides how the module is tested, but `mocking.md` says the Scenario does. The heading "(Mock)" also clashes with the body and with `mocking.md`'s terms. The file could lose about 318 of its 563 words.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L19-L21 | 75 | 51 | "Your own services across a network boundary … Recommendation shape: *\"Define a port at the seam, implement an HTTP adapter …\"*" | "Your own services across a network boundary (microservices, internal APIs). Recommend a **port** at the seam: the deep module owns the logic, and the transport is an injected **adapter**, HTTP/gRPC/queue in production and in-memory in tests, so the logic sits in one deep module though it is deployed across a network." (L21 repeats L19 as a quoted sentence. The merged version keeps both the rule and the wording to recommend.) |

No smaller passages. L15, L25 and L29-L37 could be cut further, but they are counted under section 3 so that no word is counted twice.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L7, L11, L19 | "The category determines how the deepened module is tested across its seam." / L11 "test through the new interface directly. No adapter needed." / L19 "Tests use an in-memory adapter." | `skills/tdd/mocking.md` L3, L7 | "The Scenario draws the line of what is under test." / "other core functionality the Scenario is not about, such as `MakePayment` … is faked through a small structural `Protocol`." | The two files give different answers to what decides the test setup. Here the dependency category decides it: in-process dependencies are never faked, and owned remote dependencies always are. `mocking.md` decides by the Scenario: in-process core functionality outside the Scenario's line is faked, and anything inside the line runs for real. L15 of this same file already follows the Scenario rule, so the file also disagrees with itself. | `mocking.md`. L7 should say the category tells you which stand-in or adapter can exist, and the Scenario decides whether a test uses it. | medium |
| L23 (heading) | "### 4. True external (Mock)" | `skills/tdd/mocking.md` L7-L8 (and L25 of this file) | "a third-party client whose library ships no test double, is faked through a small structural `Protocol`" / "**Runtime facilities** … the test mocks them with the test framework" | `mocking.md` keeps "mock" for runtime facilities patched with the test framework, and uses "fake" for third-party clients, which go through a `Protocol` fake or the library's own test double. The heading calls the third-party category "Mock", and its own body describes faking. A small model can read the heading as permission to `mock.patch` the Stripe client. `improve-codebase-architecture/HTML-REPORT.md` L47 uses the same `mock` tag. | `mocking.md`'s terms. Rename the category (for example "True external (port + fake)") and the HTML-REPORT tag together. | medium |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L25 | "A deepened module in the core never takes the third-party client: it reaches the service through a port … `httpx.MockTransport` …" | `skills/tdd/mocking.md` L7; also `skills/spec-driven/references/standards.md` L68 | paraphrase (nearly identical sentence by sentence) | `skills/tdd/mocking.md`. Keep about 30 words here: "Third-party services (Stripe, Twilio) you don't control. Treat their clients as mocking.md says: the core reaches them through a faked port, and only the peripheral adapter holds the real client." About 79 words removable. |
| L29 | "**One adapter means a hypothetical seam. Two adapters means a real one.** Don't introduce a port unless …" | `skills/codebase-design/SKILL.md` L65 | paraphrase (same bolded sentence and the same `design.md` step 5 exception) | `skills/codebase-design/SKILL.md`, which this file assumes the reader has loaded (L3). 68 words removable. |
| L35-L37 | "Write new tests at the deepened module's interface. The **interface is the test surface**. … it's testing past the interface." | `skills/codebase-design/SKILL.md` L64; `skills/tdd/SKILL.md` L37; `skills/tdd/tests.md` L28; `skills/spec-driven/references/standards.md` L84-L89 | paraphrase | `skills/spec-driven/references/standards.md` section 3 (Behavior Test), with `SKILL.md` L64 for the principle. 54 words removable. |
| L15 | "The Scenario draws the line of what a test runs, as [mocking.md] says. When the Scenario's behaviour includes the query, …" | `skills/tdd/mocking.md` L5 | paraphrase | `skills/tdd/mocking.md`. Keep: "Whether a test uses it follows the Scenario line in mocking.md." About 34 words removable. |
| L30 | "A deep module can have internal seams (private to its implementation) as well as the external seam at its interface. Tests go through the external seam" | `skills/codebase-design/SKILL.md` L62 | paraphrase | `skills/codebase-design/SKILL.md`. Keep only the new rule here: "An internal seam is never exposed through the interface for a test." About 33 words removable. |
| L34 | "Old unit tests on shallow modules that prove no Scenario are claimed by a back-filled Scenario or removed, and each removal is recorded …" | `skills/spec-driven/references/standards.md` L111-L120 | summary (points to section 3) | `skills/spec-driven/references/standards.md` section 3. Keep: "Old unit tests on shallow modules: a test that proves a Scenario is rewritten at the deepened module's interface, not deleted; any other follows standards.md section 3." About 26 words removable. |

## 4. Serves no purpose

None found. The category names are read by `DESIGN-IT-TWICE.md` L14, L23 and L37 and by `improve-codebase-architecture/HTML-REPORT.md` L47. The recommendation wording at L21 has a matching phrase in `HTML-REPORT.md` L120.

## Totals

- Words now: 563
- Words saved by shortening: 24
- Words that are covered elsewhere and could go from this file: 294
- Words that serve no purpose: 0
- Estimated words left: 245
