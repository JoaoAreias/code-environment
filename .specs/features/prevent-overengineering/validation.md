# prevent-overengineering Validation

## Validation: prevent-overengineering - PASS ✅

**Date**: 2026-11-29
**Spec**: `.specs/features/prevent-overengineering/spec.md`
**Diff range**: `7e0cb73..HEAD` (32 commits, `6c3a48c` to `b14720e`: Tasks T1 to T27 plus plan and review commits under `.specs/`)
**Verifier**: independent sub-agent (author ≠ verifier), round 2. This report replaces the round-1 report, which covered T1 to T14 only.

Every Scenario of this feature is `**Proof**: inspect`. Each row below was re-derived from the Scenario's Then steps and checked against the final file at HEAD. Every "no longer appears" step was checked with `rg -F` and found nothing. The decisive phrases of all 47 rows are also encoded as 190 literal must-exist / must-not-exist checks in a re-runnable script (see Discrimination Sensor), which passes on the real tree (0 failing).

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
| T9 | ✅ Done | `8f89cef` standards.md tests and failure modes |
| T10 | ✅ Done | `c6b68bb` implement.md |
| T11 | ✅ Done | `e4380bf` coding-principles.md |
| T12 | ✅ Done | `b811159` finding-format.md |
| T13 | ✅ Done | `f81f1e0` spec-reviewer |
| T14 | ✅ Done | `5d48e13` change-reviewer |
| T15 | ✅ Done | `b933717` tdd/SKILL.md anti-patterns |
| T16 | ✅ Done | `3da4c73` tdd/tests.md |
| T17 | ✅ Done | `68ba451` change-reviewer removed tests and dimensions |
| T18 | ✅ Done | `8c6f5b7` mocking.md collaborators vs runtime facilities |
| T19 | ✅ Done | `4f97472` standards.md split |
| T20 | ✅ Done | `1b4af0d` implement.md split and removal label |
| T21 | ✅ Done | `04a2498` specify.md scope wording, record pointer |
| T22 | ✅ Done | `8632fb5` SKILL.md Auto-Sizing Design column |
| T23 | ✅ Done | `1c62a11` finding-format.md example report |
| T24 | ✅ Done | `318e879` CONTEXT.md Grandfathered Test |
| T25 | ✅ Done | `5ae1b5c` implement.md rewrite vs remove |
| T26 | ✅ Done | `7c60af0` specify.md record finishing |
| T27 | ✅ Done | `b14720e` tdd/SKILL.md seam rule |

`tasks.md` has no unchecked `- [ ]` box. Each fix commit touches exactly the one skill file its Task names, plus `.specs/` bookkeeping.

---

## Scenario-Anchored Check

One row per Scenario. Each `inspect` row cites the `file:line` read and a one-sentence reason in place of a test assertion.

| Scenario | Spec-defined outcome (Then) | `file:line` + assertion | Result |
| -------- | --------------------------- | ----------------------- | ------ |
| GRL-01.S1 | grill first makes the purpose clear; no other question until it is clear | `skills/grilling/SKILL.md:18` - "make the purpose clear: why the thing is being built ... Ask no other question until the purpose is clear." | ✅ PASS |
| GRL-02.S1 | three kinds of question; vagueness challenged only where it bears on one; menial branches settled with the simplest rule and listed one line each; no relentless every-aspect promise | `skills/grilling/SKILL.md:28-34` - "Ask three kinds of question" (purpose, hard-to-reverse, improvement), "Challenge a vague answer only where the vagueness bears on one of these three kinds", "settle it yourself with the simplest rule that works. List those defaults, one line each, at the shared-understanding check"; `rg -F relentless` and `rg -F "every aspect"` over `grilling/SKILL.md` and `grill-with-docs/SKILL.md` find nothing | ✅ PASS |
| GRL-03.S1 | recommendation is the simplest option meeting the need; the five words never the agent's justification; user's use triggers a concrete-case question whose answer is the need | `skills/grilling/SKILL.md:38` - "Your recommendation is the simplest option that meets the stated need ... are never your justification for an option. When I use one of these words, ask for the concrete case I mean ... My answer is the need." | ✅ PASS |
| GRL-05.S1 | improvement costs the same or less; capability ideas noted as deferred in one line, not grilled | `skills/grilling/SKILL.md:42` - "serves the purpose at the same or lower cost ... An idea that adds a capability is not grilled. Note it in one line as deferred" | ✅ PASS |
| GRL-06.S1 | pattern proposal states what it removes vs the direct approach; flexibility layers never qualify | `skills/grilling/SKILL.md:44` - "only when it removes something compared with the direct approach ... The proposal states concretely what it removes ... A pattern that adds a layer for flexibility never qualifies." | ✅ PASS |
| GRL-07.S1 | glossary read before the first question, purpose in its terms; questions model concepts, meaning, relations, invariants, lifecycles; recording points to domain-modeling; tactical patterns only on a stated need | `skills/grilling/SKILL.md:16` - "read `CONTEXT.md` (and `CONTEXT-MAP.md` ...) before the first question"; `:18` "State the purpose in the glossary's terms"; `:22` "which concepts ... what each one means, how they relate, which invariants hold, and how they change over time (their lifecycles) ... Record each term and each Decision as `domain-modeling` says"; `:24` "appear only when a stated need calls for them, never by default" | ✅ PASS |
| GRL-08.S1 | grilling decides what is asked, domain-modeling what is written; boundary scenarios only when they bear on purpose or hard-to-reverse decision; other boundaries a one-line default; old phrase gone; write-each-term rule kept | `skills/domain-modeling/SKILL.md:47` - "`grilling` decides what is asked. This skill decides what is written and how."; `:59` "only when that boundary bears on the purpose or on a hard-to-reverse decision. Settle any other boundary yourself with the simplest rule, as a one-line default"; `:67` "When a term is resolved, update `CONTEXT.md` right there. Don't batch these up"; `rg -F "Invent scenarios that probe edge cases"` finds nothing | ✅ PASS |
| SPC-01.S1 | a Critical Rule defines a need as user-stated or required by a criterion, Repo Standard or active Decision; a suspected need is a question | `skills/spec-driven/SKILL.md:41` - Critical Rule 13: "A need is something the user stated, or something an existing Acceptance Criterion, Repo Standard or active Decision already requires. A need you only suspect is put to the user as a question" | ✅ PASS |
| SPC-02.S1 | ask a dimension only when naming who/what triggers it and what goes wrong; "handle it" → criterion, "accept the risk" → Decision; no per-dimension question or N/A rule | `skills/spec-driven/references/specify.md:103` - "Ask about a dimension only when you can name a concrete case in this feature: who or what triggers it, and what goes wrong ... no row and no `N/A`"; `:105` "handle it ... becomes an acceptance criterion"; `:106` "accept the risk ... becomes a Decision"; `:18` "no dimension becomes a question or a row by itself"; `rg -F "per dimension"` / `"each dimension"` find nothing | ✅ PASS |
| SPC-03.S1 | no "Implicit-requirement sweep" table in either template; no Auto-Sizing row mentions a sweep | `skills/spec-driven/references/specify.md:203-444` templates have no sweep table; `skills/spec-driven/SKILL.md:59-64` Auto-Sizing rows; `rg -i -F sweep` over both files finds nothing | ✅ PASS |
| SPC-04.S1 | order: Redundant Feature, purpose, domain and other questions, scope; scope last before shared-understanding check, user confirms or corrects; never changed without asking | `skills/spec-driven/references/specify.md:81-84` - numbered order 1-4, "**The scope**, as the last question before the shared-understanding check ... the user confirms or corrects it. After that, never raise or lower the scope without asking"; `skills/spec-driven/SKILL.md:57` "The user confirms or corrects it. After that you never raise or lower the scope on your own: every later change is put to the user as a question" | ✅ PASS |
| SPC-05.S1 | Problem Statement placeholder asks for the purpose and the core in the glossary's terms, in both templates | `skills/spec-driven/references/specify.md:216` - "the purpose settled by the grill, and the core, the part of the feature that answers it, named in the glossary's terms"; `:267` the same for the Medium+ template | ✅ PASS |
| SPC-06.S1 | Goals, Success Criteria, Edge Cases, References each marked written only with content | `skills/spec-driven/references/specify.md:279` (Goals), `:393` (Edge Cases), `:432` (Success Criteria), `:443` (References) - each "[Only when it has content ... Leave the section out otherwise.]" | ✅ PASS |
| SPC-07.S1 | points to grilling instead of restating; three old phrases gone; no branch table; foreign-plan step asks only gaps with a concrete case; closure gate asks an ambiguity only when it bears on the purpose, else logs an assumption | `skills/spec-driven/references/specify.md:9,12,74` - "`grilling` owns the interview ... This file does not restate or extend those rules ... They are not restated here."; `:117` "Ask only about the gaps you can name a concrete case for"; `:191` "put to the user only when the ambiguity bears on the purpose; otherwise pick the reading yourself and log it as an explicit assumption"; `rg -F` for the three phrases and "branches to look for" finds nothing; the only tables are the risk dimensions, EARS patterns and templates | ✅ PASS |
| SPC-08.S1 | names dropping a requirement, a cheaper approach, an existing capability; patterns, libraries, code structure are Design's because how to build waits for domain and behaviour | `skills/spec-driven/references/specify.md:92` - "dropping a requirement that does not serve the purpose, a cheaper source or approach to the same result, or an existing capability ... Do not raise design patterns, libraries or code structure ... How to build waits for the domain and the behavior" | ✅ PASS |
| SPC-09.S1 | failure Scenario only for a risk the record handles; unaddressed risk becomes a grill question; template failure placeholder for handled risks only | `skills/spec-driven/references/specify.md:181` - "A risk the record says to handle has at least one Scenario ... A risk the record accepts gets no Scenario ... it becomes a grill question"; `:332` "(only for a risk the Grilling Record says to handle)"; `:393` "A failure criterion here is written only for a risk the Grilling Record says to handle" | ✅ PASS |
| DES-01.S1 | sections for modules, components and connectors, allocation; no Error Handling Strategy table, no Purpose/Location/Interfaces/Dependencies block | `skills/spec-driven/references/design.md:152` "## Modules", `:170` "## Components and Connectors", `:185` "## Allocation"; `rg -F` "Error Handling", "**Purpose**", "**Location**", "**Interfaces**", "Dependencies" find nothing | ✅ PASS |
| DES-02.S1 | agent maps the spec's core to modules and asks the user to confirm; core gets typed public interfaces, explicit connectors, a dependency direction; each peripheral part one typed line | `skills/spec-driven/references/design.md:67` - "Map it to modules ... and put the mapping to the user as one grill question"; `:90` "Core modules get typed public interfaces. Each peripheral module or function gets one typed line"; `:91` "The connectors touching the core are explicit"; `:100` "the dependency direction: the periphery depends on the core" | ✅ PASS |
| DES-03.S1 | only the public side is recorded; private details are not design | `skills/spec-driven/references/design.md:94` - "Record only the public side of each element ... Private implementation details ... are not design" | ✅ PASS |
| DES-04.S1 | kinds of coupling and direction per core connector; abstraction only toward outside/volatile periphery or for a faked dependency; a small structural Protocol of the caller's methods | `skills/spec-driven/references/design.md:100` - "state the kinds of coupling it creates (operational, development, semantic, functional) and the dependency direction ... exactly two cases ... a small structural `Protocol` that lists only the methods the caller uses"; template `:179-181` | ✅ PASS |
| DES-05.S1 | Postel's law bounded to outside connectors and zero-cost tolerance; internal calls strict and type-checked | `skills/spec-driven/references/design.md:102` - "At connectors to the outside ... Inputs tolerate only what costs no extra code ... Calls between the project's own modules stay strict and type-checked." | ✅ PASS |
| DES-06.S1 | template signatures carry types; Tips lack "Interfaces first" and the 3+ rule; split only for reuse, a Scenario testing it alone, or unrelated change reasons | `skills/spec-driven/references/design.md:160,161,167,168` - typed signatures (`(strategy: Strategy, rates: pd.DataFrame) -> BacktestResult`); `:227` "split a part only when it is reused elsewhere, a Scenario must test it alone, or its parts change for unrelated reasons"; `rg -F` "Interfaces first" / "3+ things" find nothing | ✅ PASS |
| DES-07.S1 | Load Context reads the Simplicity section of coding-principles.md | `skills/spec-driven/references/design.md:37` - "**1.5 Read the Simplicity rules.** Read the Simplicity section of [coding-principles.md] before the first design choice." | ✅ PASS |
| DES-08.S1 | Data Clumps and Primitive Obsession each judged only in the spec's core, not raised without one | `skills/spec-driven/references/standards.md:35,36` - each ends "Judged only in the core named by the spec ... not raised at all when no spec names a core." | ✅ PASS |
| TST-01.S1 | function receives the dependency it uses (repository, client); test-only parameters sleep=, clock=, transport=, now= forbidden | `skills/tdd/mocking.md:14` - "A function receives each dependency it really uses as a typed parameter: a repository, an HTTP client"; `:27` "never takes a parameter that exists only for tests, such as `sleep=`, `clock=`, `transport=` or `now=`" | ✅ PASS |
| TST-02.S1 | Scenario's behaviour runs for real; everything outside, other core functionality included, is a simple fake; GenerateInvoices example with fake ContractRepository and MakePayment; fakes typed by a small structural Protocol; no wrapper-per-endpoint section | `skills/tdd/mocking.md:5` "Everything the Scenario's behaviour includes runs for real."; `:6-7` "Everything outside it is replaced by a simple fake ... other core functionality the Scenario is not about, such as `MakePayment`"; `:10` "a fake `ContractRepository` and a fake `MakePayment`, so nobody is paid"; `:43` "typed by a small structural `Protocol`"; `rg -F` "SDK", "wrapper", "endpoint" find nothing | ✅ PASS |
| TST-03.S1 | all three: one piece of core functionality run for real, assert what it produces; no config-only or mock-only tests; fake-received assertions only for outbound messages; "may both be needed" gone | `skills/tdd/mocking.md:3,5,84,85,86`; `skills/spec-driven/references/standards.md:67,69,70`; `skills/spec-driven/references/implement.md:88` - "proves one piece of core functionality ... running it for real and asserting what it produces ... Never write a test that only asserts a configuration value or only calls a mock. Assert what a fake received only when the behaviour is a message sent outside the system"; `implement.md:186` same outbound rule; `rg -F "may both be needed"` finds nothing | ✅ PASS |
| TST-04.S1 | each file removes a touched rule-breaking test (or points to standards.md §3); standards and implement record a "Removed test:" Claim and re-prove the Scenario with a new test | `skills/spec-driven/references/standards.md:110` - "is removed. It is not repaired, and it is not claimed ... `Removed test: ... - breaks the test rule` ... a new test that follows the rule proves that Scenario"; `implement.md:96` same three parts; `skills/spec-driven/SKILL.md:31` "is removed: not repaired and not claimed ([standards.md] section 3)"; `coding-principles.md:44` "is removed, never repaired and never claimed ([standards.md] section 3)" | ✅ PASS |
| REV-01.S1 | nine dimensions, Simplicity among them, in the template and both reviewers | `skills/spec-driven/references/finding-format.md:18-26` nine rows, the last "Simplicity, assessed, 1", `:76` "**Nine dimensions.**"; `agents/spec-reviewer.md:33` Functional Correctness + "the other eight" (`:35,39,43,48,49,52,59,64`); `agents/change-reviewer.md:42,45,52,53,59,62,68,69,73` nine bullets | ✅ PASS |
| REV-02.S1 | Simplicity lists types, parameters, modules, abstractions, guards, Scenarios, process steps serving no need; recommendation removes/merges or applies a code-removing pattern; Speculative Generality under Simplicity, not Engineering Craft | `agents/spec-reviewer.md:65` - "a type, parameter, module, abstraction, guard, Scenario or process step that no need asks for. This includes **Speculative Generality**"; `:70` "removes or merges something, or applies a design pattern or refactoring that removes more code than it adds"; `:48` Engineering Craft has no Speculative Generality; `agents/change-reviewer.md:74,79` same | ✅ PASS |
| REV-03.S1 | additive recommendation cites a need or concrete failure case; removable Finding offers the removal | `skills/spec-driven/references/finding-format.md:66` - "**A recommendation that adds something** ... cites the need it serves or a concrete failure case ... the recommendation offers the removal." | ✅ PASS |
| REV-04.S1 | refactoring limited to code the Change adds or modifies; larger refactoring one deferred line | `agents/change-reviewer.md:73` "Judge only code the Change adds or modifies."; `:79` "refactors only code the Change adds or modifies. A larger refactoring of existing code ... is reported as one deferred line after the Findings, not as a Finding." | ✅ PASS |
| REV-05.S1 | both name incidental coupling and abstractions decoupling parts that never change separately; type annotations never a Simplicity Finding | `agents/spec-reviewer.md:68,69`; `agents/change-reviewer.md:77,78` - "incidental coupling ... and abstractions that decouple parts that never change separately"; "Type annotations are never a Simplicity Finding." | ✅ PASS |
| REV-06.S1 | no line re-checks "N/A because"; Production Risk Finding needs a concrete failure case | `agents/spec-reviewer.md:63` - "Raise a Production Risk Finding only with a concrete failure case: who or what triggers it and what goes wrong."; `rg -F "N/A"` over the file finds nothing | ✅ PASS |
| REV-07.S1 | each reads the Grilling Records first; accepted risk not raised; handled risk without Scenario is Major; unaddressed risk is a Thought Partnership Finding asking to grill it | `skills/spec-driven/references/standards.md:95-99`; `finding-format.md:67`; `agents/spec-reviewer.md:46`; `agents/change-reviewer.md:56` - each "first read what the feature's Grilling Records decided ... A risk the grill accepted is not raised ... no Scenario covers is a Major Finding ... a Thought Partnership Finding that names the concrete case and asks the user to grill it, never a Scenario to add" | ✅ PASS |
| FIX-01.S1 | anti-patterns no longer call mocking internal collaborators an anti-pattern; a test fakes what lies outside the Scenario's behaviour, pointing to mocking.md | `skills/tdd/SKILL.md:55` - "fakes the behaviour the Scenario names instead of running it ... A test fakes what lies outside the Scenario's behaviour and never the behaviour itself; [mocking.md] says what a test fakes and how."; `rg -F "internal collaborators"` finds nothing | ✅ PASS |
| FIX-02.S1 | three old phrases gone; good example runs real code with a fake outside the Scenario; bad examples fake the behaviour and only check a mock call; the charge to a payment service is not a forbidden assertion | `skills/tdd/tests.md:8` "runs the real checkout; the payment gateway lies outside the Scenario, so it is a fake"; `:37` "fakes the discount the Scenario is about"; `:44` "only checks a mock call"; `:16-20` asserts `gateway.charges` as the behaviour; `:54-55` red flags; `rg -F` for the three phrases finds nothing | ✅ PASS |
| FIX-03.S1 | deleted test may be unclaimed or rule-breaking, needs a "Removed test:" Claim either way; the active-Decisions check under Practical Judgment; nine dimensions | `agents/change-reviewer.md:57` - "a deleted test must have been unclaimed or have broken the test rule ... Either way it needs a `Removed test:` Claim"; `:45-47` "**The Change against active Decisions**" nested under Practical Judgment; nine top-level dimension bullets (`:42-73`) | ✅ PASS |
| FIX-04.S1 | all three: collaborators passed in and faked through a structural Protocol; clock, sleeping, randomness, env vars read directly and mocked with the test framework; no clock in the Protocol lists; mocking.md still bans the four parameters | `skills/tdd/mocking.md:7` "passed in as typed dependencies and faked through a small structural `Protocol`", `:8` "the clock, sleeping, randomness and environment variables. The code reads them directly ... mocks them with the test framework ... never parameters and need no `Protocol`", `:27` the ban; `skills/spec-driven/references/standards.md:67` and `implement.md:88` state the same split; `rg -i clock` over the three files hits only the runtime-facility sentences and the ban | ✅ PASS |
| FIX-05.S1 | "Keep the feature's boundary fixed"; no bare "the scope" for the boundary; record-writing passage points to domain-modeling; "[graceful handling]" gone | `skills/spec-driven/references/specify.md:101` - "**Keep the feature's boundary fixed.**"; `:96` "by the rules `domain-modeling` and its `GRILLING-RECORD-FORMAT.md` set ... They are not restated here."; `rg -i scope` shows bare "the scope" only at `:12,84,94,110`, all the size; `rg -F` "Keep the scope fixed" and "[graceful handling]" find nothing | ✅ PASS |
| FIX-06.S1 | Design column names the core and the three structures; old phrases gone | `skills/spec-driven/SKILL.md:62,63,64` - "**Required**: the core and the three structures (modules, components and connectors, allocation)"; `rg -F` "components, reuse table" and "architecture + components" find nothing | ✅ PASS |
| FIX-07.S1 | example cites no "Components" section; table, Findings and final message give the same count | `skills/spec-driven/references/finding-format.md:34` cites `design.md "Modules"`; table `:21,25,26` = 2+1+1 = 4; Findings `:41` F1 + `:54` F2, F3, F4 = 4; final message `:83` "4 Findings (1 Blocker, 2 Major, 1 Minor)" and rows `:89-92`; `rg -F Components` finds nothing | ✅ PASS |
| FIX-08.S1 | the "Removed test:" example for a call-asserting test says it breaks the test rule | `skills/spec-driven/references/implement.md:295` - "Removed test: tests/test_cart.py::test_total_calls_sum - breaks the test rule; asserted sum() was called" | ✅ PASS |
| FIX-09.S1 | touched Grandfathered Test is claimed or Unclaimed, or removed when it breaks the test rule, pointing to standards.md §3 | `CONTEXT.md:132` - "claimed by a back-filled Scenario or treated as an Unclaimed Test. A touched one that breaks the test rule is removed instead, never claimed (`skills/spec-driven/references/standards.md` section 3)." | ✅ PASS |
| FIX-10.S1 | rewrite instruction names a test the Task writes; a touched pre-existing rule-breaking test still goes to removal | `skills/spec-driven/references/implement.md:88` - "A test this task writes that fakes code the Scenario's behaviour includes is Implementation-Coupled; rewrite it. A pre-existing test the task touches that breaks this rule is removed instead"; `:96` the removal rule | ✅ PASS |
| FIX-11.S1 | step 2.5 finishes the record as domain-modeling says before spec.md; no list of sections, Status change or row format; the Tip points to domain-modeling | `skills/spec-driven/references/specify.md:131` - "finish the record as `domain-modeling` and its `GRILLING-RECORD-FORMAT.md` say, including its row in `.specs/decisions/summary.md`, **before** writing `spec.md`."; no section list, no `Status: active`, no row format in `:129-140`; `:457` "by `domain-modeling`'s rules, and finished before `spec.md` exists" | ✅ PASS |
| FIX-12.S1 | design.md names the core and its public interfaces; old phrase gone | `skills/tdd/SKILL.md:47` - "`design.md` names the core and its public interfaces"; `rg -F "names the components and their interfaces"` finds nothing | ✅ PASS |

`validate_scenarios.py prevent-overengineering --root .` and `--root . --since 7e0cb73` (run after this table was written): 0 errors, exit 0.

**Status**: ✅ All Scenarios proven (47/47)

---

## Cross-file consistency

Each rule is owned by one file and pointed to by the others. No contradiction makes a Then step false.

- **Test rule (D-prevent-overengineering.17, .18, .35, .38).** `skills/tdd/mocking.md:3-10` owns it: the Scenario draws the line; collaborators passed in and faked through a structural `Protocol` (`:7`); runtime facilities read directly and mocked with the test framework, never parameters (`:8`, `:39`); assertions on what a fake received only for outbound messages (`:85`); no config-only or mock-only tests (`:86`). `standards.md:67-70` and `implement.md:88` state the same split and point to `mocking.md`. `tdd/SKILL.md:55` and `tests.md:5,54-55` point to `mocking.md` and agree. The removal rule for touched rule-breaking tests is in `standards.md:110`, `implement.md:96`, `SKILL.md:31`, `coding-principles.md:44`, `CONTEXT.md:132` and `change-reviewer.md:57`, all pointing to `standards.md` section 3. `design.md:100` allows the `Protocol` in the same two cases `mocking.md:43` names.
- **Interview rules (D-.6 to .9, .22, .32, .33, .36, .37).** `grilling/SKILL.md` owns them. `specify.md:9-12,74` runs them without restating; `specify.md:79-84` adds the spec-specific order of D-.19 (the Redundant Feature question before the purpose is that Decision's order, not a contradiction of `grilling:18`); `specify.md:92` and `design.md:69` split improvements as D-.36 says. `domain-modeling/SKILL.md:47,59` takes the filter and owns writing; `grilling:22` points to it. `grill-with-docs/SKILL.md:19-20` describes the split.
- **"The scope" (D-.39).** Every bare "the scope" in `skills/` and `agents/` means the size (`SKILL.md:57`, `specify.md:12,84,94,110`, `design.md:7`, `implement.md:157` "The scope boundary" is a compound). Boundary uses are established phrases ("in scope", "Out of Scope", "scope creep", "Scope Guardrail").
- **The core (D-.15, .24).** Specify names it (`specify.md:88`, templates `:216,267`), Design maps it (`design.md:67,150`), the type-adding smells use it (`standards.md:35-36`), the reviewers use it (`spec-reviewer.md:67`, `change-reviewer.md:76`), `tdd/SKILL.md:47` and `CONTEXT.md:84` agree.

Contradictions with a Decision that make no Then step false are listed under Ranked gaps.

---

## Discrimination Sensor

All Scenarios are `inspect`, so no test proves them and the unit suite cannot see prose. The instrument that proves them is the Verifier's inspection, made re-runnable as `/tmp/claude-1000/-home-joaoareias-code-environment/4a68b2c8-8808-4768-a908-81fc27cb0635/scratchpad/evidence_check.py` (190 literal must-exist / must-not-exist checks over the 47 Scenarios), plus `validate_scenarios.py` and `validate_state.py` for the `validation.md` mechanics. Each mutation was injected into a temporary `git worktree` at HEAD under the scratchpad, never into the real tree, and the scratch was removed afterwards. The mutations target the round-2 fix code (T15 to T27), the highest-risk new text.

| Mutation | File:line | Description | Killed? |
| -------- | --------- | ----------- | ------- |
| 1 | `skills/tdd/mocking.md:8` | Replaced "They are never parameters and need no `Protocol`." with "They are passed in as parameters and faked through a `Protocol`." (FIX-04.S1) | ✅ Killed by evidence check (1 failing); build gate still exit 0 |
| 2 | `skills/spec-driven/references/implement.md:88` | Widened "A test this task writes that fakes ..." to "A test that fakes ..." and deleted the pre-existing-test removal sentence (FIX-10.S1) | ✅ Killed by evidence check (2 failing); build gate still exit 0 |
| 3 | `skills/spec-driven/references/specify.md:101` | Reverted "Keep the feature's boundary fixed" to "Keep the scope fixed" (FIX-05.S1) | ✅ Killed by evidence check (2 failing); build gate still exit 0 |
| 4 | `agents/change-reviewer.md:57` | Narrowed the Deleted tests check to "must have been unclaimed" only (FIX-03.S1) | ✅ Killed by evidence check (1 failing); build gate still exit 0 |
| 5 | `skills/tdd/SKILL.md:47` | Reverted "names the core and its public interfaces" to "names the components and their interfaces" (FIX-12.S1) | ✅ Killed by evidence check (2 failing); build gate still exit 0 |
| 6 | `validation.md` row FIX-04.S1 | Flipped Result from PASS to GAP | ✅ Killed: `validate_scenarios.py` exit 1, "FIX-04.S1 (inspect) is not proven: its validation.md Result is 'GAP'" |
| 7 | `validation.md` row FIX-10.S1 | Deleted the row | ✅ Killed: `validate_scenarios.py` exit 1, "FIX-10.S1 (inspect) has no row in validation.md's Scenario-Anchored table" |
| 8 | `validation.md` verdict line | Set the verdict to FAIL | ✅ Killed: `validate_state.py` exit 1, "validation.md verdict is FAIL" |

The first draft of this report also gave an unplanned check of the mechanics: the REV-01.S1 row quoted a table row with `|` characters, the parser split it, and `validate_scenarios.py` rejected exactly that row (exit 1, "Result is 'Simplicity', not PASS") until the quote was reworded.

The deterministic build gate passed under every prose mutation (1-5). That is expected: the suite covers the unchanged scripts, not prose, which is why these Scenarios are `inspect`. A prose regression is caught by the Verifier's inspection, here made re-runnable.

**Isolation**: the real tree's `git status --porcelain` before the sensor was ` M .specs/features/prevent-overengineering/validation.md`. It was identical after `git worktree remove --force` and `git worktree prune` (`diff` empty). No `git stash` was used, and the stash list is empty. `graphify-out/` was not touched.

**Sensor depth**: lightweight (prose feature; 5 content mutations + 3 mechanics mutations)
**Sensor outcome**: 8/8 killed - PASS ✅

---

## Code Quality

| Principle | Status |
| --------- | ------ |
| Minimum code | ✅ prose-only edits in the 16 files the spec names |
| Surgical changes | ✅ each fix commit touches exactly one skill file plus `.specs/` bookkeeping |
| No scope creep | ✅ `improve-codebase-architecture` and `codebase-design` untouched; the one-line `grill-with-docs/SKILL.md:19` edit beyond its description was acknowledged in round 1 |
| Matches patterns | ✅ |
| Spec-anchored outcome check | ✅ every row cites the decisive words |
| Per-layer Coverage Expectation met | ✅ every `inspect` Scenario has exactly one PASS row |
| Every test proves exactly one Scenario - no Unclaimed Tests touched | ✅ no file under `tests/` in the diff (`git diff --stat 7e0cb73..HEAD -- tests` is empty) |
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
- `python3 skills/spec-driven/scripts/validate_scenarios.py prevent-overengineering --root .` and `--since 7e0cb73`: 0 errors, 47 of 47 proven (exit 0)
- `python3 skills/spec-driven/scripts/validate_state.py prevent-overengineering --root .`: 0 errors across [prevent-overengineering] (exit 0), run after this report was written
- **Test count before feature**: 33 (no file under `tests/` changed in `7e0cb73..HEAD`)
- **Test count after feature**: 33
- **Delta**: +0
- **Skipped tests**: none
- **Failures**: none

---

## Ranked gaps

None blocks a Scenario.

1. **Minor - `diagnosing-bugs` presets the scope before the grill (contradicts D-prevent-overengineering.19).** `skills/diagnosing-bugs/SKILL.md:150` says "Start its Specify phase at **Small** scope", and `:167` says "spec-driven's own sizing rules raise the scope; you still start from Small." D-.19 has the agent propose the scope as the last grill question, the user confirm it, and every later change asked. A session that loads both files gets a scope set at the start and raised by "rules". The file is outside the feature's diff and is not in its Out of Scope table. Fix: say the repro usually fits Small and that Specify proposes the scope as usual at the end of its grill.
2. **Minor - the Grilling Record's Consequences still fake everything through `Protocol`s (contradicts D-prevent-overengineering.38).** `.specs/decisions/prevent-overengineering.md:467` says "everything outside it is faked through structural `Protocol`s", while D-.38 (`:451`) and the same record's later Consequence (`:473`) mock runtime facilities with the test framework. Also, D-.35's parenthetical (`:433`, "or asserts what a double received") lacks the outbound-message exception of D-.18 (`:315`); the skill files follow D-.18. Fix: reword `:467` to name the two mechanisms and add "when the behaviour is not an outbound message" to `:433`.
3. **Cosmetic - `implement.md` keeps an unqualified call-count anti-pattern (wording against D-prevent-overengineering.18).** `skills/spec-driven/references/implement.md:209` ("Asserting call count / spy invocation instead of the resulting state" as an automatic Check failure) and `:179` carry no outbound-message exception, the same wording FIX-02 removed from `tests.md`. `implement.md:88` and `:186` state the exception, so no Then step fails, but a reader of the anti-pattern table alone could fail a test that asserts a charge sent to a gateway. Fix: add "unless the behaviour is a message sent outside the system" to `:209`.
4. **Cosmetic - `design.md:71` says "no alternative scopes".** The plural uses "scope" for the boundary. D-.39's narrowed rule covers only the bare noun "the scope", so this is not a contradiction; "no alternative boundaries" would read cleaner.

**Outside the repository (not a gap in this Change):** the installed copies of the skills keep the old rules until the user runs `./install.sh` (D-prevent-overengineering.31).

---

## Requirement Traceability Update

| Requirement | Previous Status | New Status |
| ----------- | --------------- | ---------- |
| GRL-01 to GRL-08, SPC-01 to SPC-09, DES-01 to DES-08, TST-01 to TST-04, REV-01 to REV-07 | Verified | ✅ Verified (re-checked at HEAD) |
| FIX-01 to FIX-12 | Implementing | ✅ Verified |

(The Verifier edits only this file; the orchestrator updates `spec.md`.)

---

## Summary

**Overall**: ✅ Ready

**Spec-anchored check**: 47/47 Scenarios PASS, 0 spec-precision gaps
**Sensor**: 8 mutations injected, 8 killed, 0 survived
**Gate**: build gate exit 0; 33 unit tests passed; validate_spec, validate_tasks and validate_scenarios 0 errors

**What works**: every rule the six stories name is stated in the file that owns it, and the other files point to it. The test rule, the interview rules, "the scope" and the core agree across all the files the feature changed. Every phrase the spec says must be gone is gone.

**Issues found**: four non-blocking gaps (Ranked gaps 1-4). Gaps 1 and 2 contradict a Decision outside any Scenario's Given.

**Next steps**: the orchestrator tells the human that `/code-review` is available. The ranked gaps go to the human; they need no fix round for this verdict.
