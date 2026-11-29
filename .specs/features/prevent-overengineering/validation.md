# prevent-overengineering Validation

## Validation: prevent-overengineering - PASS ✅

**Date**: 2026-11-29
**Spec**: `.specs/features/prevent-overengineering/spec.md`
**Diff range**: `7e0cb73..HEAD` (14 commits, `6c3a48c` to `5d48e13`, one per Task T1 to T14)
**Verifier**: independent sub-agent (author ≠ verifier)

Every Scenario of this feature is `**Proof**: inspect`. Each row below was re-derived from the Scenario's Then steps and checked against the final file at HEAD. Every "no longer appears" step was checked with `rg` and found nothing. The decisive phrases of all 35 rows are also encoded as 150 literal checks in a re-runnable script (see Discrimination Sensor), which passes on the real tree.

---

## Task Completion

| Task | Status | Notes |
| ---- | ------ | ----- |
| T1 | ✅ Done | `6c3a48c` grilling |
| T2 | ✅ Done | `95ff4c0` grill-with-docs |
| T3 | ✅ Done | `368723c` domain-modeling |
| T4 | ✅ Done | `0c0a202` spec-driven SKILL.md |
| T5 | ✅ Done | `236bedf` specify.md |
| T6 | ✅ Done | `b64c44b` design.md |
| T7 | ✅ Done | `dbbf598` standards.md smells |
| T8 | ✅ Done | `45cfa58` tdd/mocking.md |
| T9 | ✅ Done | `8f89cef` standards.md tests + failure modes |
| T10 | ✅ Done | `c6b68bb` implement.md |
| T11 | ✅ Done | `e4380bf` coding-principles.md |
| T12 | ✅ Done | `b811159` finding-format.md |
| T13 | ✅ Done | `f81f1e0` spec-reviewer |
| T14 | ✅ Done | `5d48e13` change-reviewer |

`tasks.md` has no unchecked `- [ ]` box.

---

## Scenario-Anchored Check

One row per Scenario. Each `inspect` row cites the `file:line` read and a one-sentence reason in place of a test assertion.

| Scenario | Spec-defined outcome (Then) | `file:line` + assertion | Result |
| -------- | --------------------------- | ----------------------- | ------ |
| GRL-01.S1 | grill first makes clear why the thing is built; no other question until the purpose is clear | `skills/grilling/SKILL.md:18` - "Then make the purpose clear: why the thing is being built ... your first questions clarify it. Ask no other question until the purpose is clear." (`:16` only reads the glossary, which is not a question) | ✅ PASS |
| GRL-02.S1 | three kinds of question; vagueness challenged only where it bears on them; menial branches settled with the simplest rule; defaults listed one line each at the check; no relentless/every-aspect promise in either file | `skills/grilling/SKILL.md:28-32` - "Ask three kinds of question:" purpose, hard-to-reverse decisions, ideas for improvement; `:34` - "Challenge a vague answer only where the vagueness bears on one of these three kinds ... settle it yourself with the simplest rule that works. List those defaults, one line each, at the shared-understanding check"; `:78` repeats the listing; `rg -n -i "relentless" / "every aspect"` over `skills/grilling/SKILL.md` and `skills/grill-with-docs/SKILL.md:3` finds nothing | ✅ PASS |
| GRL-03.S1 | recommendation is the simplest option meeting the stated need; five words never the agent's justification; user's use of them is asked about, answer is the need | `skills/grilling/SKILL.md:38` - "Your recommendation is the simplest option that meets the stated need ... "More rigorous", "more robust", "best practice", "future-proof" and "reusable later" are never your justification ... ask for the concrete case I mean ... My answer is the need." | ✅ PASS |
| GRL-05.S1 | improvement costs the same or less; capability-adding idea deferred in one line, not grilled | `skills/grilling/SKILL.md:42` - "serves the purpose at the same or lower cost ... An idea that adds a capability is not grilled. Note it in one line as deferred (in a spec, as an Out of Scope row)" | ✅ PASS |
| GRL-06.S1 | pattern proposal states what it removes vs the direct approach; flexibility layer does not qualify | `skills/grilling/SKILL.md:44` - "only when it removes something compared with the direct approach ... The proposal states concretely what it removes ... A pattern that adds a layer for flexibility never qualifies." | ✅ PASS |
| GRL-07.S1 | glossary read before the first question, purpose in its terms; questions model concepts, meaning, relations, invariants, lifecycles; recording deferred to domain-modeling without restating it; tactical patterns only on a stated need | `skills/grilling/SKILL.md:16` - read `CONTEXT.md` (and `CONTEXT-MAP.md`) "before the first question"; `:18` - "State the purpose in the glossary's terms"; `:22` - "which concepts it involves, what each one means, how they relate, which invariants hold, and how they change over time (their lifecycles) ... Record each term and each Decision as `domain-modeling` says" (no format rule restated); `:24` - tactical patterns "appear only when a stated need calls for them, never by default" | ✅ PASS |
| GRL-08.S1 | grilling decides what is asked, domain-modeling what is written; scenario tests a boundary only when it bears on purpose/hard-to-reverse; other boundaries one-line simplest-rule defaults; old phrase gone; write-term-as-settled rule still here | `skills/domain-modeling/SKILL.md:47` - "`grilling` decides what is asked. This skill decides what is written and how."; `:59` - "use a concrete scenario to test a concept's boundary only when that boundary bears on the purpose or on a hard-to-reverse decision. Settle any other boundary yourself with the simplest rule, as a one-line default"; `:67` - "When a term is resolved, update `CONTEXT.md` right there. Don't batch these up"; `rg -n "Invent scenarios that probe edge cases" skills/ agents/` finds nothing | ✅ PASS |
| SPC-01.S1 | a Critical Rule defines a need as user-stated or required by a criterion, Repo Standard or active Decision; suspected need is asked | `skills/spec-driven/SKILL.md:41` - Critical Rule 13 "A need is something the user stated, or something an existing Acceptance Criterion, Repo Standard or active Decision already requires. A need you only suspect is put to the user as a question; it is never added as a default." | ✅ PASS |
| SPC-02.S1 | ask about a dimension only when naming who/what triggers it and what goes wrong; "handle it" -> criterion, "accept the risk" -> Decision; no per-dimension question or N/A rule | `skills/spec-driven/references/specify.md:106` - "Ask about a dimension only when you can name a concrete case in this feature: who or what triggers it, and what goes wrong ... a dimension you skip leaves no trace, no row and no `N/A`"; `:108` - "handle it" "becomes an acceptance criterion"; `:109` - "accept the risk" "becomes a Decision in the Grilling Record"; `:18` - "no dimension becomes a question or a row by itself"; `rg -i "per dimension" / "each dimension" / "every dimension"` finds nothing and the only `N/A` hit is `:106` | ✅ PASS |
| SPC-03.S1 | neither spec template has an "Implicit-requirement sweep" table; no Auto-Sizing row mentions a sweep | `skills/spec-driven/references/specify.md:211-258` and `:262-452` - the two templates hold only Decisions, Assumptions, Out of Scope and Traceability tables; `skills/spec-driven/SKILL.md:59-64` - Auto-Sizing columns are Scope, What, Specify, Design, Tasks, Execute; `rg -n -i sweep` over both files finds nothing | ✅ PASS |
| SPC-04.S1 | order Redundant Feature, purpose, domain/other, scope; scope last before the check, user confirms or corrects; never changed without asking | `skills/spec-driven/references/specify.md:81-84` - numbered order "The Redundant Feature question", "The purpose", "The domain and the other questions", "The scope, as the last question before the shared-understanding check ... the user confirms or corrects it. After that, never raise or lower the scope without asking"; `:113` - check comes "right after the scope question"; `skills/spec-driven/SKILL.md:57` - "The user confirms or corrects it. After that you never raise or lower the scope on your own" | ✅ PASS |
| SPC-05.S1 | Problem Statement placeholder in both templates asks for the purpose and the core in the glossary's terms | `skills/spec-driven/references/specify.md:224` (Small) - "the purpose settled by the grill, and the core, the part of the feature that answers it, named in the glossary's terms"; `:275` (Medium+) - "the purpose settled by the grill (why this is being built), and the core, the part of the feature that answers the purpose, named in the glossary's terms" | ✅ PASS |
| SPC-06.S1 | Goals, Success Criteria, Edge Cases, References each marked written only with content | `skills/spec-driven/references/specify.md:287` Goals, `:401` Edge Cases, `:440` Success Criteria, `:451` References - each placeholder opens "Only when it has content ... Leave the section out otherwise" | ✅ PASS |
| SPC-07.S1 | points to grilling instead of restating; three old phrases gone; no branch table; foreign-plan step asks only concrete-case gaps; closure gate asks ambiguity only when it bears on the purpose, else logs an assumption | `skills/spec-driven/references/specify.md:7-12` - grilling owns the interview, "This file does not restate or extend those rules"; `:74` - "Run the interview by the `grilling` rules ... They are not restated here."; `rg -n -i "Never accept fuzzy answers" / "every piece of user-visible behavior" / "Edge cases matter" / "branches to look for"` finds nothing (the old "Branches to look for" table at `7e0cb73:specify.md:89` is gone; the remaining tables are dimensions `:20` and EARS `:156`); `:120` - "Ask only about the gaps you can name a concrete case for"; `:199` - "put to the user only when the ambiguity bears on the purpose; otherwise pick the reading yourself and log it as an explicit assumption" | ✅ PASS |
| SPC-08.S1 | names dropping a requirement, a cheaper approach, an existing capability; patterns/libraries/structure are Design's because how-to-build waits for domain and behaviour | `skills/spec-driven/references/specify.md:92` - "dropping a requirement that does not serve the purpose, a cheaper source or approach to the same result, or an existing capability ... Do not raise design patterns, libraries or code structure ... How to build waits for the domain and the behavior" | ✅ PASS |
| SPC-09.S1 | failure Scenario required only for a risk the record handles; unaddressed risk becomes a grill question; template failure placeholder marked handled-only | `skills/spec-driven/references/specify.md:189` - "A risk the record says to handle has at least one Scenario ... A risk the record accepts gets no Scenario. An applicable risk the record does not address gets no Scenario either: it becomes a grill question"; `:340` - FEAT-02 failure placeholder "(only for a risk the Grilling Record says to handle)"; `:401` - Edge Cases failure criterion "only for a risk the Grilling Record says to handle" | ✅ PASS |
| DES-01.S1 | template has modules, components-and-connectors and allocation sections; no Error Handling Strategy table, no Purpose/Location/Interfaces/Dependencies block | `skills/spec-driven/references/design.md:152` `## Modules`, `:170` `## Components and Connectors`, `:185` `## Allocation`; `rg -n -i "Error Handling Strategy" / "\*\*Purpose\*\*" / "\*\*Location\*\*" / "\*\*Interfaces\*\*" / "\*\*Dependencies\*\*"` finds nothing | ✅ PASS |
| DES-02.S1 | agent maps the spec's core to modules and asks the user to confirm; core gets typed public interfaces, explicit connectors, dependency direction; periphery one typed line | `skills/spec-driven/references/design.md:67` - "Map it to modules ... and put the mapping to the user as one grill question"; `:90` - "Core modules get typed public interfaces. Each peripheral module or function gets one typed line"; `:91` - "The connectors touching the core are explicit"; `:100` - "the periphery depends on the core, never the reverse"; template `:165` - "One typed line per module or function" | ✅ PASS |
| DES-03.S1 | only the public side is recorded; private implementation details are not design | `skills/spec-driven/references/design.md:94` - "Record only the public side of each element ... Private implementation details (helper functions, internal state, the algorithm inside a function) are not design" | ✅ PASS |
| DES-04.S1 | kinds of coupling and direction per core connector; abstraction only toward outside/volatile periphery or for a faked dependency; small structural Protocol of used methods | `skills/spec-driven/references/design.md:100` - "state the kinds of coupling it creates (operational, development, semantic, functional) and the dependency direction ... Add an abstraction in exactly two cases: where the core would otherwise depend on an outside system or on volatile periphery, and where a Scenario's test must fake the dependency ... a small structural `Protocol` that lists only the methods the caller uses"; template table `:179-181` | ✅ PASS |
| DES-05.S1 | Postel's law bounded to outside connectors and zero-cost tolerance; internal calls strict and type-checked | `skills/spec-driven/references/design.md:102` - "At connectors to the outside ... outputs follow their contract exactly. Inputs tolerate only what costs no extra code ... Design no handling for input variants nobody has seen ... Calls between the project's own modules stay strict and type-checked." | ✅ PASS |
| DES-06.S1 | template signatures typed; Tips lack "Interfaces first" and the 3+-things rule; split only for reuse, a Scenario testing it alone, or unrelated reasons to change | `skills/spec-driven/references/design.md:96` - "Every signature carries types"; `:160-161`, `:167-168` typed template signatures; `:227` - "split a part only when it is reused elsewhere, a Scenario must test it alone, or its parts change for unrelated reasons"; `rg -n -i "Interfaces first" / "3\+ things" skills/ agents/` finds nothing | ✅ PASS |
| DES-07.S1 | Load Context includes reading the Simplicity section of coding-principles.md | `skills/spec-driven/references/design.md:37` - step 1.5 "Read the Simplicity section of [coding-principles.md](coding-principles.md) before the first design choice." | ✅ PASS |
| DES-08.S1 | Data Clumps and Primitive Obsession each judged only in the spec's core and not raised when no spec names one | `skills/spec-driven/references/standards.md:35` (Data Clumps) and `:36` (Primitive Obsession) - each "Judged only in the core named by the spec ... not raised at all when no spec names a core." | ✅ PASS |
| TST-01.S1 | function receives the dependency it uses (repository, client); test-only params sleep=, clock=, transport=, now= forbidden | `skills/tdd/mocking.md:12` - "A function receives each dependency it really uses as a typed parameter: a repository, an HTTP client, a payment gateway, another core service"; `:25` - "A function never takes a parameter that exists only for tests, such as `sleep=`, `clock=`, `transport=` or `now=`." | ✅ PASS |
| TST-02.S1 | Scenario's behaviour runs for real; everything outside it, core included, is a simple fake; GenerateInvoices example with fake ContractRepository and fake MakePayment; Protocol-typed fakes; no SDK-wrapper section | `skills/tdd/mocking.md:5` - "Everything the Scenario's behaviour includes runs for real."; `:6` - "Everything outside it is replaced by a simple fake ... and other core functionality the Scenario is not about."; `:8` - "a fake `ContractRepository` and a fake `MakePayment`, so nobody is paid"; `:41` - "typed by a small structural `Protocol`"; `rg -n -i "SDK" / "wrapper" / "per endpoint" / "one function per"` finds nothing | ✅ PASS |
| TST-03.S1 | all three: one piece of core functionality run for real, assert what it produces; no config-only or mock-only tests; fake-received asserts only for outbound messages; implement.md drops "may both be needed" | `skills/tdd/mocking.md:3,5,82` - one piece of core functionality, runs for real, "asserts what the functionality produces"; `:83` outbound-only; `:84` no config-only / mock-only. `skills/spec-driven/references/standards.md:67` - "by running that functionality for real and asserting what it produces"; `:69` outbound-only; `:70` no config-only / mock-only. `skills/spec-driven/references/implement.md:88` - same three rules; `:186` - "Assert the resulting state. Assert a call only when the outcome is a message sent outside the system"; `rg -n -i "may both be needed"` finds nothing | ✅ PASS |
| TST-04.S1 | each of the four files: removed, not repaired, not claimed (or points to standards.md s3); standards+implement record a "Removed test:" Claim and re-prove the Scenario with a new rule-following test | `skills/spec-driven/references/standards.md:110` - "is removed. It is not repaired, and it is not claimed by a back-filled Scenario ... `Removed test: <file>::<name> - breaks the test rule` ... a new test that follows the rule proves that Scenario"; `skills/spec-driven/references/implement.md:96` - same, "write a new test that follows rule 4 and proves that Scenario"; `skills/spec-driven/SKILL.md:31` - "is removed: not repaired and not claimed ([standards.md] section 3)"; `skills/spec-driven/references/coding-principles.md:44` - "is removed, never repaired and never claimed ([standards.md] section 3)" | ✅ PASS |
| REV-01.S1 | nine dimensions, Simplicity among them, in the template and both reviewers | `skills/spec-driven/references/finding-format.md:18-26` - nine rows ending `Simplicity`; `:74` - "Nine dimensions ... Simplicity included"; `agents/spec-reviewer.md:33` - Functional Correctness not assessable, "Assess the other eight" (`:35,39,43,48,49,52,59,64`, Simplicity at `:64`); `agents/change-reviewer.md:42,45,51,52,58,61,67,68,72` - nine dimensions, Simplicity at `:72` | ✅ PASS |
| REV-02.S1 | Simplicity lists types, parameters, modules, abstractions, guards, Scenarios, process steps serving no need; recommendation removes/merges or a net-removing pattern; Speculative Generality under Simplicity, not Engineering Craft | `agents/spec-reviewer.md:65` - "a type, parameter, module, abstraction, guard, Scenario or process step that no need asks for. This includes **Speculative Generality**"; `:70` - "removes or merges something, or applies a design pattern or refactoring that removes more code than it adds"; `:48` Engineering Craft no longer names it; `agents/change-reviewer.md:73` and `:78` - same list and recommendation rule | ✅ PASS |
| REV-03.S1 | additive recommendation cites a need or concrete failure case; removable Finding offers the removal | `skills/spec-driven/references/finding-format.md:64` - "A recommendation that adds something ... cites the need it serves or a concrete failure case ... When the Finding can also be resolved by removing something, the recommendation offers the removal." | ✅ PASS |
| REV-04.S1 | refactoring limited to code the Change adds or modifies; larger refactoring is one deferred line | `agents/change-reviewer.md:72` - "Judge only code the Change adds or modifies."; `:78` - "it refactors only code the Change adds or modifies. A larger refactoring of existing code ... is reported as one deferred line after the Findings, not as a Finding." | ✅ PASS |
| REV-05.S1 | names incidental coupling and abstractions decoupling parts that never change separately; type annotations never a Simplicity Finding | `agents/spec-reviewer.md:68-69` and `agents/change-reviewer.md:76-77` - "incidental coupling ... and abstractions that decouple parts that never change separately"; "Type annotations are never a Simplicity Finding." | ✅ PASS |
| REV-06.S1 | no line re-checks "N/A because"; Production Risk Finding needs a concrete failure case | `agents/spec-reviewer.md:59-63` - Production Risk ends "Raise a Production Risk Finding only with a concrete failure case: who or what triggers it and what goes wrong."; `rg -n "N/A because" agents/ skills/` finds nothing | ✅ PASS |
| REV-07.S1 | each of four files reads the Grilling Records first; accepted risk not raised; handled-but-uncovered risk Major; unaddressed risk a Thought Partnership Finding asking to grill it, not a Scenario | `skills/spec-driven/references/standards.md:95-99` - "follow the feature's Grilling Records, so read them first" / accepted "is not raised" / "A missing one is a Major Finding" / "Thought Partnership Finding ... asks the user to grill it"; `skills/spec-driven/references/finding-format.md:65`; `agents/spec-reviewer.md:46`; `agents/change-reviewer.md:55` - each states the same four rules, ending "never a Scenario to add" | ✅ PASS |

`validate_scenarios.py prevent-overengineering --root .` and `--root . --since 7e0cb73` (run after this table was written): 0 errors, exit 0.

**Status**: ✅ All Scenarios proven (35/35)

---

## Cross-file consistency

The rules the spec relies on are owned by one file and pointed to by the others; no contradiction makes a Then step false.

- **Test rule.** `skills/tdd/mocking.md` owns it; `skills/spec-driven/references/standards.md:67` points to it; `implement.md:88` points to both; `coding-principles.md:44` and `SKILL.md:31` point to `standards.md` section 3 for the removal rule. The removal rule (`standards.md:110`, `implement.md:96`) is a stated exception to "Touch it, claim it or drop it" (`standards.md:103-108`, `implement.md:95`) and does not contradict it.
- **Interview rules.** `skills/grilling/SKILL.md` owns them; `specify.md:7-12,74`, `design.md:35,65`, `grill-with-docs/SKILL.md:17-19` and `domain-modeling/SKILL.md:47` point to it. `specify.md:92` narrows ideas for improvement to what-to-build, which SPC-08 requires.
- **Protocol abstraction.** `design.md:100` and `mocking.md:41` give the same two cases.

Non-blocking inconsistencies found are listed under Ranked gaps.

---

## Discrimination Sensor

All Scenarios are `inspect`, so no test proves them and the unit suite cannot see prose. The instrument that proves them is the Verifier's inspection, made re-runnable as `/tmp/claude-1000/-home-joaoareias-code-environment/4a68b2c8-8808-4768-a908-81fc27cb0635/scratchpad/evidence_check.py` (150 literal must-exist / must-not-exist checks over the 35 Scenarios, one or more per Then step), plus `validate_scenarios.py` for the `validation.md` mechanics. Each mutation was injected into a temporary `git worktree` at HEAD under the scratchpad, never into the real tree, and the scratch was removed afterwards.

| Mutation | File:line | Description | Killed? |
| -------- | --------- | ----------- | ------- |
| 1 | `skills/grilling/SKILL.md:18` | Deleted "Ask no other question until the purpose is clear." (GRL-01.S1) | ✅ Killed by evidence check (1 failing); build gate still exit 0 |
| 2 | `skills/spec-driven/references/design.md:227` | Replaced the "Split for a reason" tip with "Interfaces first" (DES-06.S1) | ✅ Killed by evidence check (2 failing); build gate still exit 0 |
| 3 | `agents/spec-reviewer.md:63` | Replaced the concrete-failure-case rule with a "re-check every N/A because entry" line (REV-06.S1) | ✅ Killed by evidence check (2 failing); build gate still exit 0 |
| 4 | `skills/spec-driven/references/standards.md:110` | Changed "is removed. It is not repaired ..." to "is repaired or claimed" (TST-04.S1) | ✅ Killed by evidence check (1 failing); build gate still exit 0 |
| 5 | `validation.md` row REV-04.S1 | Flipped Result from PASS to GAP | ✅ Killed: `validate_scenarios.py` exit 1, "REV-04.S1 (inspect) is not proven" |
| 6 | `validation.md` row GRL-08.S1 | Deleted the row | ✅ Killed: `validate_scenarios.py` exit 1, "GRL-08.S1 (inspect) has no row" |
| 7 | `validation.md` verdict line | Set the verdict to FAIL | ✅ Killed: `validate_state.py` exit 1, "verdict is FAIL" |

The first draft of this report also gave an unplanned check of the mechanics. Six rows had `\|` inside backticked `rg` patterns, which the table parser splits as cell borders. `validate_scenarios.py` rejected exactly those six rows (exit 1) until the pipes were removed.

The deterministic build gate (unit tests, `validate_spec.py`, `validate_tasks.py`) passed under every prose mutation (1-4). That is expected: the suite covers the unchanged scripts, not prose, which is why these Scenarios are `inspect`. A prose regression is caught by the Verifier's inspection, here made re-runnable.

**Isolation**: the real tree's `git status --porcelain` before the sensor was `?? .specs/features/prevent-overengineering/validation.md`. It was identical after `git worktree remove --force` and `git worktree prune` (`diff` empty). No `git stash` was used, and the stash list is empty.

**Sensor depth**: lightweight (prose feature; 4 content mutations + 3 mechanics mutations)
**Sensor outcome**: 7/7 killed - PASS ✅

---

## Code Quality

| Principle | Status |
| --------- | ------ |
| Minimum code | ✅ prose-only edits; 15 files, +350/-302 |
| Surgical changes | ✅ only the files the spec names, plus spec.md/tasks.md bookkeeping |
| No scope creep | ⚠️ `improve-codebase-architecture` and `codebase-design` are untouched. `grill-with-docs` changed one line beyond its description (`grill-with-docs/SKILL.md:19`). The commit body says so, and the change is harmless (Ranked gap 5) |
| Matches patterns | ✅ |
| Spec-anchored outcome check | ✅ every row cites the decisive words |
| Per-layer Coverage Expectation met | ✅ every `inspect` Scenario has exactly one PASS row (coverage matrix in `tasks.md`) |
| Every test proves exactly one Scenario - no Unclaimed Tests touched | ✅ no test file in the diff (`git diff --stat 7e0cb73..HEAD -- tests` is empty) |
| Behavior Tests, not Implementation-Coupled | ✅ n/a: no tests added |
| Repo Standards + Smell Baseline: active Decisions `D-grill-in-spec-driven.*`, legacy ADRs 0001-0003 | ✅ no installer run, no adapter edited by hand |

---

## Edge Cases

The spec has no Edge Cases section (SPC-06: written only with content).

---

## Gate Check

- **Gate command**: Build gate from `tasks.md:40` (`bash -n install.sh && node --check render-adapters.js && python3 -m py_compile skills/spec-driven/scripts/*.py && python3 -m unittest discover -s tests -v && validate_spec.py && validate_tasks.py`)
- **Gate exit**: 0
- `python3 -m unittest discover -s tests`: 33 passed, 0 failed, 0 skipped (exit 0)
- `python3 skills/spec-driven/scripts/validate_spec.py prevent-overengineering --root .`: 0 errors, 0 warnings (exit 0)
- `python3 skills/spec-driven/scripts/validate_tasks.py prevent-overengineering --root .`: 0 errors, 0 warnings (exit 0)
- `python3 skills/spec-driven/scripts/validate_scenarios.py prevent-overengineering --root .`: 0 errors (exit 0)
- `python3 skills/spec-driven/scripts/validate_state.py prevent-overengineering --root .`: 0 errors across [prevent-overengineering] (exit 0), run after this report was written
- **Test count before feature**: 33 (no file under `tests/` changed in `7e0cb73..HEAD`)
- **Test count after feature**: 33
- **Delta**: +0
- **Skipped tests**: none
- **Failures**: none

---

## Ranked gaps

None blocks a Scenario. All are non-blocking inconsistencies with files the spec relies on.

1. **Minor - the TDD skill still calls faking internal collaborators an anti-pattern.** `skills/tdd/SKILL.md:55` ("mocks internal collaborators") and `skills/tdd/tests.md:5,40` ("not mocks of internal parts", "Mocking internal collaborators") contradict `skills/tdd/mocking.md:6,8`, `standards.md:67` and `implement.md:88`, which fake "other core functionality the Scenario is not about", such as `MakePayment`. `tests.md:43` ("Asserting on call counts/order") also has no outbound-message exception, while `mocking.md:83` allows one. Execute runs the `tdd` skill, so an implementer gets both rules. Neither file is in this feature's diff or its Out of Scope table. Fix: reword `tdd/SKILL.md:55` and `tests.md:40,43` to "fakes code the Scenario's behaviour includes" and point them to `mocking.md`.
2. **Minor - clocks are listed as Protocol-typed fakes, but no clock parameter is allowed.** `standards.md:67`, `implement.md:88` and `mocking.md:6` list clocks among the dependencies "replaced by a simple fake typed by a small structural `Protocol`". `mocking.md:25` forbids a `clock=` parameter, and `mocking.md:37` says to patch the time with the test framework. A clock that no real dependency carries therefore cannot be a Protocol-typed fake handed in. The spec's TST-02 text has the same tension. Fix: in `standards.md:67` and `implement.md:88`, note that time is patched by the framework (`mocking.md:37`) unless a real dependency carries it.
3. **Cosmetic - the Auto-Sizing Design cell still describes the old template.** `skills/spec-driven/SKILL.md:62` (Medium: "components, reuse table, links to its Decisions") and `:63` (Large: "architecture + components") do not mention the core or the three structures, which `design.md:9` now requires. `finding-format.md:34`'s example also still cites a `design.md "Components"` section, which the template no longer has.
4. **Cosmetic - "scope" means two things in `specify.md`.** `specify.md:104` "**Keep the scope fixed.**" (the feature's boundary, no added capabilities) sits next to `:84`, where "the scope" is Small/Medium/Large/Complex, set by the user. A reader can take `:104` as a rule about the size tier. Fix: rename `:104` to something like "Keep the feature's boundary fixed".

5. **Cosmetic - `grill-with-docs` changed one line beyond its description.** `skills/grill-with-docs/SKILL.md:19` now adds "what is asked and in what order" to the list of what `grilling` provides. The spec's Out of Scope row excludes "Changes to `grill-with-docs` beyond its description", and T2's What names only the description. The edit is accurate and the commit `95ff4c0` says so in its body. No fix is needed beyond acknowledging it.

**Outside the repository (not a gap in this Change):** the installed copies of the skills still show the old `grilling` description ("Grill the user relentlessly"), because `./install.sh` has not been run. D-prevent-overengineering.31 leaves the installer to the user.

---

## Requirement Traceability Update

| Requirement | Previous Status | New Status |
| ----------- | --------------- | ---------- |
| GRL-01, GRL-02, GRL-03, GRL-05, GRL-06, GRL-07, GRL-08 | Implementing | ✅ Verified |
| SPC-01 to SPC-09 | Implementing | ✅ Verified |
| DES-01 to DES-08 | Implementing | ✅ Verified |
| TST-01 to TST-04 | Implementing | ✅ Verified |
| REV-01 to REV-07 | Implementing | ✅ Verified |

(The Verifier edits only this file; the orchestrator updates `spec.md`.)

---

## Summary

**Overall**: ✅ Ready

**Spec-anchored check**: 35/35 Scenarios PASS, 0 spec-precision gaps
**Sensor**: 7 mutations injected, 7 killed, 0 survived
**Gate**: build gate exit 0; 33 unit tests passed; validate_spec, validate_tasks and validate_scenarios 0 errors

**What works**: every rule the five stories name is stated in the file that owns it, and the other files point to it. Every phrase the spec says must be gone is gone.

**Issues found**: five non-blocking inconsistencies (Ranked gaps 1-5). Gaps 1 and 2 are worth a small follow-up, because Execute reads `tdd/SKILL.md` and `tests.md` beside `mocking.md`.

**Next steps**: the orchestrator tells the human that `/code-review` is available. The ranked gaps go to the human; they need no fix round for this verdict.
