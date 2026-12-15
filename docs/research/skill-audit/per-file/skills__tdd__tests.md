# Audit of `skills/tdd/tests.md`

- **Words**: 464 · **Lines**: 91 (the inventory says 92; `wc -l` gives 91)
- **What the file is for**: worked examples (TypeScript/Jest) of good and bad tests, linked from `tdd/SKILL.md` L43 "for examples", so the tdd loop writes Behavior Tests rather than implementation-coupled or tautological ones.
- **Files read completely besides this one**: `skills/tdd/SKILL.md`, `skills/tdd/mocking.md`, `skills/spec-driven/references/standards.md` section 3 (L50-L122, the section that holds the same rules), `skills/spec-driven/scripts/validate_scenarios.py` (docstring), `skills/spec-driven/scripts/scenarios_lib.py` (test-detection regexes L40-L80), `skills/spec-driven/references/specify.md` step 3.5 (L172-L195). Only `tdd/SKILL.md` names this file.

## Summary

The file is short and its code examples are tight; no passage is verbose in the brief's sense. Its problems are elsewhere. Every example labelled GOOD omits the Scenario ID and Given/When/Then comment that `standards.md` L52 requires of every test and that `validate_scenarios.py` checks, so a model that copies a GOOD example writes a test the gate rejects as unclaimed. "One logical assertion per test" (L30) conflicts with a test asserting every Then/And step of its Scenario. It calls the anti-pattern "Implementation-detail tests" where every other file uses the defined term "Implementation-Coupled". The two prose lists (L24-L29, L52-L59) restate `standards.md` and `tdd/SKILL.md`. About 129 words (28%) could go.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |

None found. The code comments are already one line each, and each example illustrates a different rule (fake outside the Scenario; assert an outbound message; faking the behaviour itself; a mock-call-only test; a side-channel check; a tautology). The prose lists are redundant, not wordy, so they are reported in section 3. Smaller passages: 0.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L8-L21, L69-L74, L87-L90 | `// GOOD: runs the real checkout…` / `test("user can checkout with valid cart", async () => {` (no Scenario comment in any GOOD test) | `skills/spec-driven/references/standards.md` L52; `skills/spec-driven/scripts/validate_scenarios.py` L5-L6, L27-L28; `skills/tdd/SKILL.md` L39 | "Every test proves exactly one Scenario and carries the Scenario's ID and its Given/When/Then text, copied verbatim from the Spec" / "ERROR - with --since: a test added or modified since REF claims no Scenario" | The examples are labelled GOOD but break the rule every test must follow. `scenarios_lib.py` L56 recognises `test("…")` in JS/TS, so a copy of these tests in a Change fails the gate as an Unclaimed Test. The file the loop reads "for examples" models the wrong shape. | `standards.md`: give at least the first GOOD example its `// Scenario: <ID>` and Given/When/Then comment. | medium (examples are illustrations, but smaller models copy them) |
| L30 | "One logical assertion per test" | `skills/tdd/SKILL.md` L39; `skills/spec-driven/references/specify.md` L180-L184 | "asserts the outcome that Scenario's Then steps name" / "Then the payment is declined with "card_expired" / And no charge is created" | The workflow's unit is one Scenario per test, asserting every Then/And step. The canonical Scenario has two outcomes, so its test needs two assertions. "One logical assertion" can be read as forbidding that, or as needing a second test for the same Scenario (which `validate_scenarios.py` warns about). | `tdd/SKILL.md` L39: one Scenario per test, asserting every Then step. | medium |
| L34 | "**Implementation-detail tests**: Coupled to internal structure." | `skills/spec-driven/references/standards.md` L82, L91; `skills/tdd/SKILL.md` L57; `skills/spec-driven/references/implement.md` L88 | "**Implementation-Coupled**" / "Red flags for Implementation-Coupled Tests:" / "**Implementation-coupled**: fakes the behaviour the Scenario names" | Two names for one defined term. Reviewers and implement.md use "Implementation-Coupled". | `standards.md`: "Implementation-Coupled tests". | high |
| L59 | "Verifying through external means instead of interface" | `skills/spec-driven/references/standards.md` L95 | "Verifies through a side door (a raw DB query, a log line) when the public interface can show the outcome." | This file makes the rule absolute and drops the condition. When the public interface cannot show the outcome, standards allows the outside check and this file forbids it. | `standards.md` (keep the condition). | low (an edge case; L55 of this file already lets outbound messages be asserted) |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L52-L59 | "Red flags: - Faking the behaviour the Scenario names instead of running it - Asserting a call on a fake…" | `skills/spec-driven/references/standards.md` L91-L97; `skills/tdd/SKILL.md` L57; also repeats this file's own example comments L37, L44, L62 | paraphrase (near item-for-item match of standards' list) | `standards.md` section 3 (the rule implement.md L88 and the reviewers cite); `tdd/SKILL.md` L57 already summarises it for the loop |
| L5 | "Run the behaviour the Scenario names for real, and fake only what lies outside it. [mocking.md](mocking.md) says what a test fakes and how." | `skills/tdd/SKILL.md` L57; `skills/tdd/mocking.md` L3-L6 | identical in meaning to SKILL.md L57's last sentence, which links to mocking.md the same way | `mocking.md` L3-L6 (keep only the bold label here as a caption) |
| L24-L29 | "Characteristics: - Tests behavior users/callers care about - Uses public API only - Survives internal refactors - Describes WHAT, not HOW" | `skills/tdd/SKILL.md` L37; `skills/spec-driven/references/standards.md` L84, L103 | paraphrase | `tdd/SKILL.md` L37 ("What a good test is"), which the loop reads before this file |
| L77 | "Expected value restates the implementation, so the test passes by construction." | `skills/tdd/SKILL.md` L58 | paraphrase | `tdd/SKILL.md` L58 for the definition; this file keeps the example pair L79-L90 |
| L16-L21 | "the charge sent to the payment gateway is the behaviour, so the test asserts what the fake received" | `skills/tdd/mocking.md` L85 | paraphrase (prose there, code here) | this file for the code example; mocking.md L85 could point here. Not counted as removable. |
| L61-L75 | "// BAD: Bypasses interface to verify … db.query("SELECT * FROM users…" | `skills/tdd/SKILL.md` L57 ("querying the database instead of using the interface"); `standards.md` L95 | summary (prose there, code here) | this file for the code example. Not counted as removable. |

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |

None found. Every example serves outcome 5 (useful tests), and `tdd/SKILL.md` L43 sends the loop here.

Side note (not a category above): every other test example in the workflow (`mocking.md`, `standards.md`, the validator docstring, the `Protocol` rule) is Python. This file alone is TypeScript/Jest, so its fake (`new FakeGateway(...)`) cannot show the structural-`Protocol` rule mocking.md L41-L80 requires. If the examples move to Python, they could share mocking.md's `GenerateInvoices` vocabulary. Confidence that this matters to smaller models: medium.

## Totals

- Words now: 464
- Words saved by shortening: 0
- Words that are covered elsewhere and could go from this file: 129 (L52-L59 68, L5 27, L24-L29 21, L77 13)
- Words that serve no purpose: 0
- Estimated words left: 335
