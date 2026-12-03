# Spec Review SR2 · prevent-overengineering

- **Reviewed**: commit `614ef55`
- **Inputs read**: spec.md, design.md, tasks.md, `.specs/decisions/prevent-overengineering.md` (D-prevent-overengineering.1 to .36, Session path Q1 to Q17, Design and SR1 grill subsections), `.specs/decisions/grill-in-spec-driven.md` (D-grill-in-spec-driven.1 to .47; active, Binds project, Areas `skills/`, `agents/`, `CONTEXT.md`, `.specs/` overlap this plan; .14 and .29 read with their 2026-11-29 `Changed` lines), `.specs/decisions/summary.md` (index consistent with the folder: two rows, two active records, no drafts), legacy `docs/adr/0001-only-execution-approval-authorizes-building.md`, `docs/adr/0002-scenarios-not-tests-are-the-contract.md`, `docs/adr/0003-one-source-generated-harness-adapters.md`, `CONTEXT.md`, spec-review-1.md. No `.specs/STATE.md`, no feature `context.md`; the `docs/adr$` probe found only the root directory.
- **Outside sources**: none in the repository. Discovery (`fd` listings) shows only this workflow's material (`.specs/`, `CONTEXT.md`, `docs/adr/`) and `.idea/`. The record's Context cites two sources outside the repo (the other session's pasted self-assessment and `~/Downloads/MBA-Arquitetura_de_software.pdf`). I did not read them and needed neither for any Finding.
- **Evidence**: graph refreshed 2026-11-29 18:01 (1606 nodes) · `graph_queries.py symbols --match simplicity,overengineer,yagni,coupling,mock,inject,dimension,scope,need` re-run: only `spec_scope` (`scenarios_lib.py:88`), as the spec claims · `graphify query` on grill rules that invent edge cases points to `skills/domain-modeling/SKILL.md` "During the session" · `rg` over `skills/`, `agents/`, `README.md` for sweep, relentless, dimension, back-fill, mock and injection wording · Sonar: not used (prose-only plan) · Structural checks: `validate_spec.py` and `validate_tasks.py` 0 errors, 0 warnings
- **Reviewer Lessons applied**: none

## Dimensions

| Dimension | Status | Findings |
| --- | --- | --- |
| Functional Correctness | not assessable (nothing built yet) | 0 |
| Practical Judgment | assessed | 0 |
| Thought Partnership | assessed | 1 |
| Verification | assessed | 1 |
| Engineering Craft | assessed | 1 |
| Truthful Reporting | assessed | 2 |
| Communication | assessed | 1 |
| Production Risk | assessed | 0 |

Notes on dimensions with no Finding:

- **Practical Judgment**: not a Redundant Feature. The symbol search and `rg` find no existing rule that removes scope from a plan. The plan no longer conflicts with an active Decision: D-grill-in-spec-driven.29 and the sweep clause of D-grill-in-spec-driven.14 now carry `Changed` lines (`grill-in-spec-driven.md:321`, `:418`), and D-grill-in-spec-driven.10 (the Binds test) is left intact. D-grill-in-spec-driven.28 ("Medium's `design.md` holds components, the reuse table and links") still holds under the new template, which keeps "Components and Connectors", the Reuse Table and Tech Decisions.
- **Thought Partnership, agent Decisions**: D-prevent-overengineering.25, .26, .28, .29, .30 and .31 are low-impact process choices. D-prevent-overengineering.24 and .27 were rewritten from the user's answer (a) to SR1-F6, so the user effectively made them, although they still read `Decided by: agent`.
- **Truthful Reporting, line references**: every `file:line` in Existing Capabilities, the reuse table and the component list checks out (`specify.md:16-30,115-121,323-335`, `design.md:121-257`, `standards.md:40,76,86`, `spec-reviewer.md:46,48,63`, `change-reviewer.md:55`, `implement.md:88,185`, `mocking.md:16-60`, `finding-format.md:60`). Every Session path answer from Q1 to Q17 and from the SR1 grill has a home in a criterion or a Decisions row.
- **Production Risk**: this is a prose-only change, rolled back with git, and Execute does not touch the user's installed harness (D-prevent-overengineering.31). I found no concrete failure case.

## Previous run

| Finding | Disposition | Now |
| --- | --- | --- |
| SR1-F1 | accept | resolved: D-grill-in-spec-driven.29 and .14 were rewritten in place with `Changed` lines (`grill-in-spec-driven.md:321`, `:418`) in the Dispositions commit `680b554` rather than by a K2 Task. The record's Related and the spec's Standards line name both. |
| SR1-F2 | accept | resolved: D-prevent-overengineering.23 now says it no longer applies, GRL-04 is gone (spec.md:629), and T1 says "Leave the Binds wording unchanged". |
| SR1-F3 | accept | resolved for `specify.md`: SPC-07 and T4 remove "Never accept fuzzy answers", the walk-every-branch rule and the branch table. A related gap in `domain-modeling` is raised as SR2-F1, with new evidence. |
| SR1-F4 | accept | resolved: D-prevent-overengineering.34, SPC-09 and REV-07 make every failure-mode check read the record first, and T10 rewrites the Major rubric entry. |
| SR1-F5 | accept | resolved: SPC-04 sets the order (Redundant Feature, purpose, domain, scope last). |
| SR1-F6 | accept | resolved: DES-08 and D-prevent-overengineering.27 say what holds without a named core. A remaining ambiguity in what "core" means is raised as SR2-F4. |
| SR1-F7 | accept | resolved: GRL-03 bars the words only as the agent's justification, and `CONTEXT.md:80` lists the same five words. |
| SR1-F8 | accept | resolved: T9 edits `implement.md:185`, and design.md's Execute row names `implement.md`. |
| SR1-F9 | accept | resolved: the Assumptions table reads `none` (spec.md:99). |

## Findings

### SR2-F1 · `domain-modeling` keeps its own edge-case rule, and the claim that it "loads grilling" is false
- **Dimension**: Truthful Reporting · **Severity**: Major · **Confidence**: high
- **Where**: spec.md `## Out of Scope` row "Changes to `domain-modeling`, `grill-with-docs` beyond its description, `improve-codebase-architecture`" (spec.md:52); Spec `GRL-02`, `GRL-07`; `.specs/decisions/prevent-overengineering.md` D-prevent-overengineering.6, .7, .32, .33; `.specs/decisions/grill-in-spec-driven.md` D-grill-in-spec-driven.14; `skills/domain-modeling/SKILL.md:51-65`
- **Problem**: the spec leaves `domain-modeling` untouched because "they load `grilling`, which carries the shared core". `domain-modeling` does not load `grilling`. It is loaded beside `grilling` by Specify, Design and `/grill-with-docs`, and it states its own interview rules. One of them is unbounded: "Invent scenarios that probe edge cases". D-prevent-overengineering.6 limits the grill to three kinds of question, and D-prevent-overengineering.32 says the copies of the interview rules drifted and must not be restated. Yet the plan leaves a second, unfiltered rule set in the skill that every grill loads. GRL-07 also writes the duty "write each term to the glossary as soon as it is settled" into `grilling`, although `domain-modeling` already owns it. That creates the same duplicated rule SR1-F3 removed from `specify.md`.
- **Evidence**:
  - spec.md:52: "not needed: they load `grilling`, which carries the shared core".
  - `rg -n grilling skills/domain-modeling/` finds only the words "grilling session" in prose (`SKILL.md:71`, `GRILLING-RECORD-FORMAT.md:3`). The skill never loads `grilling`. Only `improve-codebase-architecture/SKILL.md:66` does.
  - `specify.md:57`, `design.md:35` and `grill-with-docs/SKILL.md:17` each load both `grilling` and `domain-modeling`.
  - `domain-modeling/SKILL.md:57`: "stress-test them with specific scenarios. Invent scenarios that probe edge cases and force the user to be precise about the boundaries between concepts."
  - `domain-modeling/SKILL.md:63-65`: "When a term is resolved, update `CONTEXT.md` right there. Don't batch these up". GRL-07 (spec.md:179) restates it in `grilling`: "write each term to the glossary as soon as it is settled".
  - `grill-in-spec-driven.md:317` (D-grill-in-spec-driven.14): "domain-modeling owns the `CONTEXT.md` format".
  - `graphify query` on grill rules that invent edge cases returns `skills/domain-modeling/SKILL.md` "During the session" (L45).
- **Failure scenario**: a user asks for a fast prototype script that downloads FX rates. Under D-prevent-overengineering.33, the domain-modeling questions become the subject of the grill. The agent follows `domain-modeling/SKILL.md:57` and invents boundary cases for *Rate* (a holiday, a missing day, a revised fixing). None of them bears on the purpose, and each costs a turn. `grilling`'s filter never applies to them, because the rule sits in a file the filter does not govern.
- **Recommendation**: the removal option first. In T1, have GRL-07 point to `domain-modeling` for the glossary-writing duty instead of restating it. Add one small Task in K1 that bounds `domain-modeling/SKILL.md:55-57` by `grilling`'s filter: concrete scenarios only where a concept boundary bears on the purpose or on a hard-to-reverse decision. Then correct the Out of Scope row and add `domain-modeling` to the design's component list. The other option is to keep `domain-modeling` unchanged and make the Out of Scope row say so truthfully, accepting that its scenario rule is not filtered.
- **Would change my mind**: a line in `grilling` or `specify.md`, existing or planned, that says the three-kinds filter also governs the `domain-modeling` session rules.
- **Disposition**: accept
- **Grill notes**: evidence confirmed by reading `domain-modeling/SKILL.md` in full. A new Task in K1 bounds its scenario habit by `grilling`'s filter (a concrete scenario only where a concept boundary bears on the purpose or a hard-to-reverse decision; other boundaries become one-line defaults) and states that `grilling` decides what to ask and `domain-modeling` decides what is written. GRL-07 keeps the domain questions and points to `domain-modeling` for recording terms. The Out of Scope row is corrected and `domain-modeling` joins the design. → D-prevent-overengineering.37

### SR2-F2 · The plan allows a Protocol at the core's edge but never says how a test may stand in for it
- **Dimension**: Engineering Craft · **Severity**: Major · **Confidence**: medium
- **Where**: Spec `DES-04` (spec.md:365), `TST-02` (spec.md:449), `TST-03`; `.specs/decisions/prevent-overengineering.md` D-prevent-overengineering.17, .18, .20; `skills/codebase-design/DEEPENING.md:17-29`, `skills/codebase-design/SKILL.md:65`; `skills/tdd/SKILL.md:51`; tasks T5, T7
- **Problem**: D-prevent-overengineering.20 and DES-04 allow an abstraction (a `Protocol`) exactly where the core would otherwise depend on an outside system. D-prevent-overengineering.17 and TST-02 then name only three places for a test double: at the wire, inside the real object, or as a patch of the boundary. A fake implementation of the core's own `Protocol` is none of these. The rules therefore read two ways for the one test that matters most, the test of the core. `codebase-design`, which `tdd` loads when a seam is in question during Execute, says the opposite of TST-02: a port's test adapter is the normal double, and it even counts the test adapter as part of what justifies the port.
- **Evidence**:
  - DES-04: "SHALL add an abstraction only where the core would otherwise depend on an outside system or volatile periphery".
  - TST-02: "SHALL place test doubles at the wire, inside the real object, or patch the boundary with the test framework". D-prevent-overengineering.17 (`prevent-overengineering.md:275`) gives the same three placements.
  - `DEEPENING.md:19`: "the transport is injected as an **adapter**. Tests use an in-memory adapter." `:25`: "takes the external dependency as an injected port; tests provide a mock adapter." `:29`: "Don't introduce a port unless at least two adapters are justified (typically production + test)."
  - `tdd/SKILL.md:51` calls `codebase-design` from the Execute loop. No Task edits `codebase-design`, and the spec's Out of Scope does not mention it.
- **Failure scenario**: a Design gives the FX backtest core `run_backtest(rates: RatesSource) -> BacktestResult`, with `RatesSource` a `Protocol` (allowed by DES-04). Execute writes the core's test with `FakeRates([...])` and asserts the result, as `codebase-design` says. The Change Reviewer reads TST-02 and flags the fake as a double outside the three allowed placements. The fix routes the core test through the real HTTP adapter on a `MockTransport`, so the core test now depends on peripheral parsing. A second reviewer accepts the fake. The same code gets opposite Findings.
- **Recommendation**: one sentence in T7 (`mocking.md`), with no new file: "Where the design gives the core a `Protocol` toward an outside system (DES-04), a test may pass a simple implementation of that `Protocol`; this is the boundary, not an internal collaborator." Add it as a Then step to TST-02.S1. Separately, either list `codebase-design` in Out of Scope with the reason, or drop "(typically production + test)" from `DEEPENING.md:29` so that a test alone never justifies a port. The other reading is also possible: the core is always tested through the real adapter on a test transport. If the user prefers that, write it into TST-02 explicitly, together with its cost.
- **Would change my mind**: text in the plan that already says how the core is tested behind its `Protocol`, or a user statement that fakes of the core's own ports are forbidden on purpose.
- **Disposition**: accept
- **Grill notes**: the user reframed the testing rule: every test proves one piece of core functionality, the Scenario draws the line, what it includes runs for real and everything outside it is faked, other core functionality included (examples: `GenerateInvoices` with a fake `ContractRepository` and a fake `MakePayment`). The three placements of TST-02 are dropped. A dependency a test fakes is typed by a small structural `Protocol` listing only what the caller uses; D-prevent-overengineering.20 is widened to allow it, and `codebase-design/DEEPENING.md:29` (production + test adapters) is consistent with the rule and stays unchanged. D-prevent-overengineering.17, .18 and .20 rewritten.

### SR2-F3 · D-prevent-overengineering.26 and the Consequences say "unchanged" about two things this plan changes
- **Dimension**: Truthful Reporting · **Severity**: Minor · **Confidence**: high
- **Where**: `.specs/decisions/prevent-overengineering.md` D-prevent-overengineering.26 (`:333-337`, Decided by: agent) and `## Consequences` ("Unchanged: Tasks and Tickets, Execute, the Verifier, the lessons layer and the closure gate", `:416`); Spec `SPC-07`, Scenario `SPC-07.S1` (last Then step); spec.md `## Out of Scope` row "Tasks, Tickets, Execute flow, the Verifier, lessons, the closure gate's structure" (spec.md:50); Spec `TST-03`, `TST-04`; task T9
- **Problem**: D-prevent-overengineering.26 still says "the Requirement Closure Gate in `specify.md` is unchanged". SPC-07 changes the gate's first check, and the spec's Out of Scope row admits it ("apart from the closure gate's ambiguity rule"). No `Changed` line on D-prevent-overengineering.26 covers this change. The same Consequences line, and the Out of Scope row, also say Execute is unchanged. TST-03, TST-04 and T9 rewrite Execute's test rules and adequacy Check B in `implement.md`. After this ships, an active project Decision states a rule the files no longer follow.
- **Evidence**:
  - `prevent-overengineering.md:334`: "the Requirement Closure Gate in `specify.md` is unchanged, still tiered by scope."
  - SPC-07.S1: "its closure gate asks about an ambiguous criterion only when the ambiguity bears on the purpose, and otherwise logs an assumption". Today `specify.md:209` says "resolve with the user, split it, or log it".
  - T9 edits `implement.md` test rule 4 (`:88`), the touched-test rule (`:95`) and Check B (`:185`). `SKILL.md:52` makes `implement.md` the file Execute reads completely.
  - D-grill-in-spec-driven.15 (`grill-in-spec-driven.md:324`) requires a changed Decision to be rewritten in place with a `Changed` line.
- **Failure scenario**: a later feature that touches `specify.md` reads D-prevent-overengineering.26 as a Repo Standard ("closure gate unchanged"), finds the narrowed ambiguity rule, and has to stop and raise a Decision conflict. Or it restores the old gate to match the Decision.
- **Recommendation**: rewrite D-prevent-overengineering.26 in place: the gate stays tiered by scope, and its first check asks the user only when the ambiguity bears on the purpose. Add `Changed: 2026-11-29 by prevent-overengineering (spec-review-1 SR1-F3)`. Correct the Consequences line and the Out of Scope row so they no longer call the closure gate and Execute's test rules unchanged. This is wording only. No Task is added.
- **Would change my mind**: a rule saying that a criterion in the same feature's spec supersedes that feature's own Decision without a `Changed` line.
- **Disposition**: accept
- **Grill notes**: wording fix. D-prevent-overengineering.26 is rewritten in place (the gate stays tiered by scope; an ambiguity is asked only when it bears on the purpose) with a `Changed` line; the Consequences line and the spec's Out of Scope row no longer call the closure gate and Execute's test rules unchanged.

### SR2-F4 · "Core" has two definitions: the glossary's part of a feature, and DDD's core domain
- **Dimension**: Thought Partnership · **Severity**: Minor · **Confidence**: medium
- **Where**: `CONTEXT.md:83-89` (Core, Periphery); `.specs/decisions/prevent-overengineering.md` D-prevent-overengineering.15, .24, .33; Spec `SPC-05`, `DES-02`, `DES-08`, `REV-02`
- **Problem**: the glossary defines Core as "the part of a feature that answers its purpose", so every feature has one. D-prevent-overengineering.33 now says "the core is the core domain, and the periphery is the supporting and generic subdomains". In strategic DDD those are subdomains of the business, not parts of a feature. A feature that lives wholly in a supporting or generic subdomain therefore has no core under D-prevent-overengineering.33, but does have one under the glossary. SPC-05 and DES-02 ask for "the core domain in the glossary's terms", and the glossary's term means something else. Middle Out weighting (DES-02), the type-adding smells (DES-08) and the Simplicity check "periphery with core-level structure" all depend on which reading the agent takes. D-prevent-overengineering.24's trade-off says "none", but it now asks every spec, Small included, to name a core.
- **Evidence**:
  - `CONTEXT.md:84`: "The part of a feature that answers its purpose. It gets typed public interfaces, explicit connectors and a deliberate dependency direction."
  - `prevent-overengineering.md:381` (D-prevent-overengineering.33): "The core (D-prevent-overengineering.15) is the core domain, and the periphery is the supporting and generic subdomains."
  - `prevent-overengineering.md:323` (D-prevent-overengineering.24 trade-off): "none beyond a sharper Problem Statement".
  - No Task edits `CONTEXT.md`, and the record's Related lists Core and Periphery as already written.
- **Failure scenario**: a spec adds a CSV export of invoices. Reading DDD, the agent writes "this feature is in a generic subdomain; no core domain". Design then gives every part one typed line, and DES-08 never raises Data Clumps. Another session reads the glossary, names the row formatter as Core, and gives it typed interfaces and connectors. The same request gets two different designs and two different review baselines.
- **Recommendation**: ask the user one question: does the core mean (a) the part of this feature that answers its purpose, as the glossary says, using the core domain's terms when the feature touches it, or (b) the business's core domain, so that a feature with no core-domain part has no core? Then make `CONTEXT.md`, D-prevent-overengineering.15 and .33, SPC-05 and DES-02 use the one chosen wording, and give D-prevent-overengineering.24 an honest trade-off. Reading (a) needs no new rule.
- **Would change my mind**: a sentence in the record or the spec that already reconciles "core domain" with the glossary's per-feature Core.
- **Disposition**: accept
- **Grill notes**: the user chose reading (a): the core is the part of this feature that answers its purpose, named in the domain's terms; every feature has one, and it is usually in the core domain when the feature touches it. `CONTEXT.md`, D-prevent-overengineering.15, .24 and .33, SPC-05 and DES-02 use this one wording; D-prevent-overengineering.24 gets an honest trade-off.

### SR2-F5 · Two always-read rules still let a rule-breaking test be claimed by a back-filled Scenario
- **Dimension**: Verification · **Severity**: Minor · **Confidence**: high
- **Where**: Spec `TST-04`; `.specs/decisions/prevent-overengineering.md` D-prevent-overengineering.35; `skills/spec-driven/SKILL.md:31` (Execution contract rule 3); `skills/spec-driven/references/coding-principles.md:44`; tasks T3, T8, T9
- **Problem**: TST-04 says that a broken test which breaks the behaviour rule is "removed, not repaired or claimed". T8 and T9 write that into `standards.md` and `implement.md`. Two other statements of the same rule stay as they are, and both allow claiming. One is Execution contract rule 3 in `SKILL.md`, which "holds even if you do not open the reference files". The other is `coding-principles.md`, which Execute reads before every implementation and Design will now read too (DES-07). T3 edits `SKILL.md` but adds only Critical Rule 13.
- **Evidence**:
  - `SKILL.md:31`: "A pre-existing test without a Scenario that the task touches is claimed by a back-filled Scenario or dropped".
  - `coding-principles.md:44`: "A test without a Scenario that your change touches is claimed by a back-filled Scenario or dropped".
  - TST-04.S1: "both say the test is removed, not repaired and not claimed by a back-filled Scenario". Its Given covers only `standards.md` and `implement.md`.
- **Failure scenario**: a Change breaks a grandfathered test that only asserts `mock_client.get.assert_called_once()`. The executor follows `SKILL.md` rule 3, back-fills a Scenario such as "the client is called once" and keeps the test. That is the implementation-coupled coverage D-prevent-overengineering.35 exists to remove.
- **Recommendation**: in T3, append to rule 3: "a touched test that only asserts a configuration value, only calls a mock, or asserts what a double received (outside outbound messages) is removed, never claimed ([standards.md](references/standards.md) section 3)". Point `coding-principles.md:44` at the same section. Add both files to TST-04.S1's Given.
- **Would change my mind**: a statement in the plan that `SKILL.md` rule 3 and `coding-principles.md` defer to `standards.md` section 3 wherever they disagree.
- **Disposition**: accept
- **Grill notes**: accepted as one of the wording fixes. T3 extends Execution contract rule 3 in `SKILL.md` so a touched rule-breaking test is removed, never claimed; a new small Task points `coding-principles.md:44` at `standards.md` section 3; TST-04.S1 covers both files.

### SR2-F6 · The record's Areas omit the grill skills that D-prevent-overengineering.7 governs and T2 edits
- **Dimension**: Communication · **Severity**: Minor · **Confidence**: high
- **Where**: `.specs/decisions/prevent-overengineering.md` header `Areas` (`:7`) and its `summary.md` row; D-prevent-overengineering.7; task T2 (`skills/grill-with-docs/SKILL.md`); `skills/spec-driven/references/design.md:109`; `skills/spec-driven/references/decisions.md` section 1
- **Problem**: D-prevent-overengineering.7 binds "every grill (`/grill-with-docs`, spec-driven Specify and Design, and the other skills that call `grilling`)", and T2 edits `skills/grill-with-docs/SKILL.md`. Yet the record's Areas list only `skills/spec-driven/`, `skills/grilling/`, `skills/tdd/`, `agents/` and `CONTEXT.md`. The read rule opens a project record only when its Areas overlap the paths being touched. A later feature that edits only `skills/grill-with-docs/`, `skills/improve-codebase-architecture/` or `skills/domain-modeling/` will open `grill-in-spec-driven.md` (Areas `skills/`) but never this record. D-prevent-overengineering.6, .7 and .33 would stay invisible to it.
- **Evidence**:
  - `prevent-overengineering.md:7`: "**Areas**: `skills/spec-driven/`, `skills/grilling/`, `skills/tdd/`, `agents/`, `CONTEXT.md`".
  - `summary.md` row for `prevent-overengineering.md` lists the same Areas.
  - `design.md:109`: "extend `Areas` in the header when the design governs new paths".
  - `decisions.md` section 1: "Binds is `project`, and Areas is `*` or overlaps the paths you are touching".
- **Failure scenario**: a later feature rewrites `/grill-with-docs` to "walk every branch" for architecture discussions. Its Specify opens no record with D-prevent-overengineering.7, so the contradiction is never raised as a Decision conflict.
- **Recommendation**: add `skills/grill-with-docs/` and `skills/improve-codebase-architecture/` to the record's Areas and to its `summary.md` row, and also `skills/domain-modeling/` if SR2-F1 is accepted. Or widen the Areas to `skills/`, as `grill-in-spec-driven.md` does.
- **Would change my mind**: a read-rule clause that opens a record for paths its Decisions name in their text, not only through Areas.
- **Disposition**: accept
- **Grill notes**: accepted as one of the wording fixes. The record's Areas and its `summary.md` row widen to `skills/`, `agents/` and `CONTEXT.md`, as `grill-in-spec-driven.md` does.
