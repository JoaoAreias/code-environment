# Audit of `skills/tdd/SKILL.md`

- **Words**: 1554 · **Lines**: 67
- **What the file is for**: The red → green loop that spec-driven Execute runs for each `test` Scenario of a Task, plus what makes a test worth keeping.
- **Files read completely besides this one**: `skills/tdd/tests.md`, `skills/tdd/mocking.md`, `skills/spec-driven/references/decisions.md`, `skills/spec-driven/references/implement.md`, `skills/spec-driven/references/standards.md`, `skills/spec-driven/references/design.md`, `skills/codebase-design/SKILL.md`, `skills/codebase-design/DEEPENING.md`, `skills/diagnosing-bugs/SKILL.md`. I also read the "Test Integrity" section of `skills/spec-driven/references/coding-principles.md` (L37-L46).

## Summary

More than half of this file repeats rules that live somewhere else. The section "Before the first test of a Task" (L14-L33, ~400 words) summarizes `decisions.md`, copies its worked example, and adds three more examples. The file itself calls `decisions.md` "the one source of the rule", and `implement.md` L15 already makes Execute run that rule before any code is written. The anti-patterns and the "good test" text (L37-L41, L57-L59) repeat `tests.md`, `standards.md` section 3 and `implement.md` step 4. On the other side, `implement.md` step 4 (L75-L81) restates this file's loop rules almost word for word, so the loop has two homes. That duplication has already produced a contradiction about what counts as a valid red run (see section 2). L12 says that every section applies on every cycle, which contradicts L16. The file could lose about 1040 words and keep ~515.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L10 | 79 | 48 | "It is not a way to build on its own. A feature, and a bug fix too, starts in spec-driven…" | It never runs on its own. Work starts in spec-driven: Specify writes the Scenarios, the human runs `/spec-review` and gives Execution Approval, then Execute runs this loop. Asked to build or fix something test-first with no approved Task, say it goes through spec-driven and start its Specify phase. |
| L49 | 56 | 29 | "**Test only at agreed seams.** The seams are agreed during planning, not in this loop…" | **Test only at agreed seams.** The Task's Scenarios and `design.md` name the interfaces under test, and the human approved both: do not ask the user to confirm them again. |
| L51 | 65 | 39 | "Ask the user only about an interface that neither the Scenarios nor the Design names…" | Ask the user only about an interface neither the Scenarios nor the Design names: one question ("I would test this through `X`. Is that right?"), then wait. Write no test at a seam that is neither planned nor confirmed. |
| L63 | 85 | 64 | "**Red before green.** For each `test` Scenario of the Task: write its test, run it…" | **Red before green.** For each `test` Scenario: write its test, run it, and report the failing run (command and failure) before editing any production file. Then write only enough code to pass it, rerun it, and report the passing run. A test that passes before the code exists proves nothing: fix the test, or surface that the behavior exists. Add nothing for future tests. |
| L8 | 53 | 37 | "This skill is the test-first loop that spec-driven's Execute phase runs for each Task…" | spec-driven's Execute loads this skill by name. For each Scenario of a Task whose proof type is `test`, it runs one red → green cycle: write the test, see it fail, write the code that passes it. |

There is 1 smaller passage: L16, "A test written without them can encode a choice the project already decided otherwise." (14 words of rationale). Together the five rows above and this passage save 135 words.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L63 | "write its test, run it, and see it fail before you edit any production file" | `skills/spec-driven/references/implement.md` L77 | "run it, and see it fail for the reason the Scenario describes" | The two files set different conditions for a valid red run. Under this file, a test that fails on an import error or a typo counts as red. Under `implement.md`, it does not. Both files claim to describe the same loop (`implement.md` L75: "steps 4 and 4b are that loop"). | `implement.md`'s stricter condition. Put it in this file and make `implement.md` point here. | medium |
| L12 | "Every section applies on every cycle: consult them before and during the loop, not after." | `skills/tdd/SKILL.md` L14-L16 (same file) | "## Before the first test of a Task … Do these reads before you write the Task's first test." | L12 says every section applies on every cycle. The section at L14 applies once per Task, before the first test. A reader who follows L12 would redo the Decision discovery (two `fd` listings, the ADR probe) on every Scenario. | L14-L16, once per Task. Delete L12. | high |
| L53 | "call the Skill tool with \"codebase-design\"" | `skills/spec-driven/references/implement.md` L75 (same pattern in `specify.md` L66 and `design.md` L32) | "Load the `tdd` skill by name with your harness's skill tool (the Skill tool in Claude Code, the `skill` tool in opencode)… If the harness offers no such tool… read" | The two files load a sibling skill in different ways. This file names a Claude Code tool and gives no fallback. spec-driven's files are written for any harness and say to read the file when no tool can load it. In opencode, this file's instruction cannot be followed literally. | `implement.md`'s wording, which works in any harness. | low |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L19-L25 | "Follow the read rule in spec-driven's `references/decisions.md`… In short, for the paths the Task touches…" | `skills/spec-driven/references/decisions.md` L11-L98; also `implement.md` L15, which already makes Execute run the rule before it writes any code | summary | `decisions.md`, reached from `implement.md` L15. Keep only a one-line pointer here (~19 words). The summary also leaves out the header fallback for a broken or missing `summary.md` (`decisions.md` L61-L75), so a reader who relies on it misses that step. |
| L28-L33 | "Four examples of step 2: … `summary.md` lists `billing-rules.md` (project, Areas `src/billing/`, active)…" | `skills/spec-driven/references/decisions.md` L55 (the first example, nearly word for word) and L90-L98 (the ADR and `context.md` cases) | identical (L30), paraphrase (L31-L33) | `decisions.md` |
| L26 | "Every active Decision that binds the project, and every active legacy decision that sets a rule for the code, is a rule…" | `skills/spec-driven/references/decisions.md` L57, L100; `implement.md` L15 | paraphrase | `decisions.md` |
| L59 | "**Horizontal slicing**: writing all tests first, then all implementation. Bulk tests verify _imagined_ behavior…" | `skills/tdd/SKILL.md` L64 ("One Scenario, one test, one minimal implementation per cycle"), L8; `implement.md` L75 ("one Scenario at a time") | paraphrase plus rationale | L64 of this file |
| L57 | "**Implementation-coupled**: fakes the behaviour the Scenario names instead of running it, tests private methods…" | `skills/spec-driven/references/standards.md` L91-L97; `skills/tdd/tests.md` L52-L75; `skills/tdd/mocking.md` | paraphrase | `standards.md` section 3, with `tests.md` (already linked at L43) for the examples |
| L58 | "**Tautological**: the assertion recomputes the expected value the way the code does…" | `skills/tdd/tests.md` L77-L91; `standards.md` L99; `implement.md` L87 ("never what the code currently does") | paraphrase | `skills/tdd/tests.md` |
| L41 | "A property-based test is an allowed `test` proof when the Scenario's Given ranges over many inputs. Four conditions apply…" | `skills/spec-driven/references/standards.md` L73-L80 | summary (the file itself says standards "holds the rule") | `standards.md` section 3. Keep a ~7-word pointer here. |
| L37 | "Tests verify behavior through public interfaces, not implementation details. Code can change entirely; tests shouldn't…" | `skills/spec-driven/references/standards.md` L84-L89; `skills/tdd/tests.md` L9, L24-L30 | paraphrase | `standards.md` section 3 |
| L53 (one sentence) | "The design vocabulary is the one `design.md` uses… `codebase-design` adds its terms on top of it: depth, leverage, locality, seam and adapter." | `skills/codebase-design/SKILL.md` L12; `skills/improve-codebase-architecture/SKILL.md` L13 | identical | `skills/codebase-design/SKILL.md` |
| L39 | "Inside Execute, each test proves exactly one Scenario and asserts the outcome that Scenario's Then steps name…" | `skills/spec-driven/references/implement.md` L85-L87; `standards.md` L52 | paraphrase | `implement.md` step 4, which also holds the verbatim-docstring rule and the spec-precision gap rule |
| L66 | "**`inspect` Scenarios have no cycle.** A Scenario whose proof type is `inspect`… gets no test. The Verifier checks it after the last Task." | `skills/spec-driven/references/implement.md` L85, L100; this file L8 ("every Scenario of the Task whose proof type is `test`") | paraphrase | `implement.md` step 4 |
| L63-L65 | "**Red before green.** … **One slice at a time.** … **Refactor small, inside the cycle.**" | `skills/spec-driven/references/implement.md` L77-L79 (and L474) | paraphrase | **this file**. `implement.md` L75 already says that steps 4 and 4b *are* the `tdd` loop, so it should point here instead of restating it. Not counted below as words this file can lose. |
| L49-L51 | "The seams are agreed during planning, not in this loop… Ask the user only about an interface that neither…" | `skills/spec-driven/references/implement.md` L81 | paraphrase | **this file**. `implement.md` L81 should go. Not counted below. |

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |
| L12 | 51 | "The rest of this file is the reference that makes the loop produce tests worth keeping: what to read first…" | The first sentence (36 words) is a table of contents for a 67-line file whose headings already say the same. The second sentence is wrong (see the L12 contradiction). No step, script or person uses what L12 says. |

## Totals

- Words now: 1554
- Words saved by shortening: 135
- Words that are covered elsewhere and could go from this file: ~853. This is L19-L25 minus a 19-word pointer, plus L26, L28-L33, L37, L39, L41 minus a 7-word pointer, the L53 vocabulary sentence, and L57, L58, L59 and L66.
- Words that serve no purpose: 51
- Estimated words left: ~515
