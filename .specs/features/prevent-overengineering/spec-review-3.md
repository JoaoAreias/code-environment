# Spec Review SR3 · prevent-overengineering

- **Reviewed**: commit `8600deb`
- **Inputs read**: spec.md, design.md, tasks.md, validation.md, `.specs/decisions/prevent-overengineering.md` (D-prevent-overengineering.1 to .39, Session path Q1 to Q17, the SR1 and SR2 grill subsections and the "Verifier round 1 follow-up" subsection), `.specs/decisions/grill-in-spec-driven.md` (D-grill-in-spec-driven.1 to .47; active, Binds project, Areas `skills/`, `agents/`, `CONTEXT.md`, `.specs/` overlap this plan; .26 and .45 read in full for the fix Ticket), `.specs/decisions/summary.md` (consistent with the folder: two rows, two active records, no drafts), legacy `docs/adr/0001-only-execution-approval-authorizes-building.md`, `docs/adr/0002-scenarios-not-tests-are-the-contract.md`, `docs/adr/0003-one-source-generated-harness-adapters.md`, `CONTEXT.md`, spec-review-1.md, spec-review-2.md. No `.specs/STATE.md` and no feature `context.md`. The `docs/adr$` probe found only the root directory.
- **Outside sources**: none in the repository. The `fd` listings show only this workflow's material (`.specs/`, `CONTEXT.md`, `docs/adr/`), `.idea/` and `graphify-out/`. The record's Context cites two sources outside the repository (the other session's pasted self-assessment and `~/Downloads/MBA-Arquitetura_de_software.pdf`). I did not read them, and no Finding needs them.
- **Evidence**: graph refreshed 2026-11-29 19:55 (1652 nodes) · `graph_queries.py symbols --match clock,time,now,sleep,patch,fake,scope,boundary`: only script helpers (`lessons.py:65 _now`, `scenarios_lib.py:88 spec_scope`), none relevant to this prose plan · `graphify query "how does a test control the current time or a clock?"` returns `skills/tdd/tests.md` and the script tests, with no time rule · `rg` over `skills/`, `agents/`, `CONTEXT.md`, `README.md` and `docs/adr/` for test-double rules, `clock=`, "claimed", the boundary meaning of "scope", "core domain" and "at the wire" · Sonar: not used (prose-only plan) · Structural checks: `validate_spec.py` and `validate_tasks.py` 0 errors, 0 warnings
- **Reviewer Lessons applied**: none
- **Scope of this run**: T1 to T14 are built and Verified (validation.md, PASS 35/35). The new material since SR2 is the fix Ticket K6 (T15 to T23), criteria FIX-01 to FIX-08, and D-prevent-overengineering.38 and .39. This run judges that material, and how it fits with the Decisions and criteria already built. The repository's `finding-format.md` now has nine dimensions, and `tasks.md` says this plan wins where the installed skill disagrees, so this report includes the Simplicity row.

## Dimensions

| Dimension | Status | Findings |
| --- | --- | --- |
| Functional Correctness | not assessable (nothing built yet for K6; T1 to T14 are judged by the Verifier and a Change Review, not here) | 0 |
| Practical Judgment | assessed | 0 |
| Thought Partnership | assessed | 0 |
| Verification | assessed | 0 |
| Engineering Craft | assessed | 0 |
| Truthful Reporting | assessed | 3 |
| Communication | assessed | 1 |
| Production Risk | assessed | 0 |
| Simplicity | assessed | 0 |

Notes on dimensions with no Finding:

- **Practical Judgment**: K6 is not a Redundant Feature. Each fix task edits one existing file that the Verifier or the follow-up search named. The fix Ticket follows D-grill-in-spec-driven.45 and `tickets.md` section 2 (one Ticket for the round, `**Fixes**` on every task). K6 adds no conflict with an active Decision of `grill-in-spec-driven.md`. The conflict between Decisions in this feature's own record is raised as SR3-F1.
- **Thought Partnership**: D-prevent-overengineering.39 is `Decided by: agent`. It is a naming choice with no effect on behaviour, data or cost, and the record says the user was told. D-prevent-overengineering.38 is recorded as the user's choice. The user's answer at record line 188 ("would not care to patch this kind of thing, but it has to be consistent") supports option (a).
- **Verification**: every FIX Scenario is `inspect`, names concrete phrases, and has a task whose Done-when cites it. One Then step of FIX-05.S1 reads two ways; that is part of SR3-F2.
- **Engineering Craft**: K6 is cut one file per task, in a dependency order that keeps each commit to one file. `codebase-design/SKILL.md:62` and `DEEPENING.md:29-30` (internal seams, production plus test adapters) do not contradict the Scenario-line rule, because they describe where a seam sits, not what a test may fake inside a Scenario's behaviour.
- **Production Risk**: this is prose, rolled back with git, and Execute still does not run the installer (D-prevent-overengineering.31). I found no concrete failure case.
- **Simplicity**: K6 adds no type, file or process step that no need asks for. The user asked for these fixes (record line 187). The one addition with a cost, a `Clock` parameter on date-dependent code (D-prevent-overengineering.38), was the user's choice, and SR3-F1 offers its removal as an option.

## Previous run

| Finding | Disposition | Now |
| --- | --- | --- |
| SR2-F1 | accept | resolved: `domain-modeling/SKILL.md:47` reads "`grilling` decides what is asked. This skill decides what is written and how", `:57` is "Test boundaries that matter", and "Invent scenarios" is gone. The Out of Scope row (spec.md:52) no longer claims that `domain-modeling` loads `grilling`. D-prevent-overengineering.37 records it. |
| SR2-F2 | accept | resolved: TST-02 and D-prevent-overengineering.17, .18 and .20 now let the Scenario draw the line, with fakes typed by a structural `Protocol`. A leftover in D-prevent-overengineering.17's Trade-off now contradicts the new D-prevent-overengineering.38; this is raised as SR3-F1, with new evidence. |
| SR2-F3 | accept | resolved: D-prevent-overengineering.26 is rewritten with a `Changed` line (record:356-361). The Consequences line (record:460) and the Out of Scope row (spec.md:50) name the closure gate and Execute's test rules as changed. |
| SR2-F4 | accept | resolved in `CONTEXT.md:84`, D-prevent-overengineering.15, .24 and .33, SPC-05 and DES-02. `summary.md`, `design.md` and one user story still say "core domain"; this is part of SR3-F4. |
| SR2-F5 | accept | resolved: `SKILL.md:31` and `coding-principles.md:44` now remove a touched rule-breaking test, and TST-04 covers both files. The glossary's own definition still allows claiming; this is raised as SR3-F3, with new evidence. |
| SR2-F6 | accept | resolved: the record's Areas (record:7) and its `summary.md` row read `skills/`, `agents/`, `CONTEXT.md`. |

## Findings

### SR3-F1 · D-prevent-overengineering.38 contradicts D-prevent-overengineering.17 and the Verified TST-01, and neither is rewritten
- **Dimension**: Truthful Reporting · **Severity**: Major · **Confidence**: high
- **Where**: `.specs/decisions/prevent-overengineering.md` D-prevent-overengineering.17 (Choice `:294`, Trade-off `:296`) and D-prevent-overengineering.38 (`:436`); Session path Q14 (`:120`, `:125`) and "Verifier round 1 follow-up" (`:188`); Spec `TST-01` / `TST-01.S1` (spec.md:456-464, status Verified) and `FIX-04` / `FIX-04.S1` (spec.md:658-667); task T18 (Scenarios: FIX-04.S1 only); `skills/tdd/mocking.md:25`
- **Problem**: D-prevent-overengineering.38 makes time a typed dependency (`clock: Clock`) and says time is never patched. Two other parts of the plan still say the opposite, and K6 changes neither:
  - D-prevent-overengineering.17 still lists `clock=` and `now=` as banned test-only parameters, and its Trade-off still says time can only be faked by patching. It has no `Changed` line for D-prevent-overengineering.38.
  - TST-01, already built and Verified, requires `mocking.md` to ban parameters "naming sleep=, clock=, transport= and now=". FIX-04.S1 requires the same ban to name only test hooks, "not a required typed dependency such as clock: Clock".

  T18 checks only FIX-04.S1. Its executor can satisfy FIX-04 in one of two ways. It can drop `clock=` and `now=` from the ban, which breaks TST-01.S1. Or it can keep them, and the file then bans `clock=` while it requires `clock: Clock`. In that case the only line between a hook and a dependency is whether the parameter has a default value, and no Decision or criterion states that line.
- **Evidence**:
  - record:294 (D-prevent-overengineering.17): "It never receives a parameter that exists only for tests (`sleep=`, `clock=`, `transport=`, `now=`)."
  - record:296 (D-prevent-overengineering.17 Trade-off): "some boundaries (time, sleep) can only be faked by patching, which ties the test to where the call is made."
  - record:436 (D-prevent-overengineering.38): "code that needs the current time, or needs to wait, receives a small `Clock` `Protocol` as a typed dependency ... Time is not patched with the test framework."
  - record:120 (Q14 option (a), the user's answer): "never a parameter that exists only for tests (`sleep=`, `clock=`, `transport=`, `now=`)".
  - spec.md:463 (TST-01.S1): "And it forbids parameters that exist only for tests, naming sleep=, clock=, transport= and now=".
  - spec.md:666 (FIX-04.S1): "And mocking.md's ban names test hooks such as sleep=asyncio.sleep and transport=None, not a required typed dependency such as clock: Clock".
  - `mocking.md:25` today: "such as `sleep=`, `clock=`, `transport=` or `now=`. Such a parameter is a test hook, not a dependency". `mocking.md:37`: "patch it with the test framework instead of adding a parameter."
  - D-grill-in-spec-driven.15 requires a changed Decision to be rewritten in place with a `Changed` line.
- **Failure scenario**: a later feature adds "list contracts active today". Its Design reads D-prevent-overengineering.17, an active project Decision, and patches `datetime.now` as the Trade-off says. The Change Reviewer reads `mocking.md` after K6, together with D-prevent-overengineering.38, and raises a Finding for the patch. The same code gets opposite verdicts, and both cite an active Decision. Separately, Verifier round 2 re-checks TST-01.S1 and fails it if T18 dropped `clock=` from the ban.
- **Recommendation**: two options.
  - (a) Keep D-prevent-overengineering.38, which the user's answer at record:188 favours. Rewrite D-prevent-overengineering.17 in place with `Changed: 2026-11-29 by prevent-overengineering (Verifier round 1)`. That rewrite drops `clock=` and `now=` from the list, deletes the patching Trade-off, and states the hook test by purpose: a parameter is a test hook when production code always uses its default and the parameter exists so that a test can swap it. Amend TST-01 and TST-01.S1 to name `sleep=` and `transport=`, and add TST-01.S1 to T18's Scenarios.
  - (b) The removal option, which is the Verifier's own suggested fix (validation.md, Ranked gap 2). Time is patched where no real dependency carries it, which is what Q14 and D-prevent-overengineering.17 already say. Rewrite D-prevent-overengineering.38 to that choice and drop "clocks" from the lists of faked dependencies in `mocking.md:6`, `standards.md:67` and `implement.md:88`. The time half of T19 and T20 then goes away, and date-dependent code gets no extra parameter.
- **Would change my mind**: a `Changed` line on D-prevent-overengineering.17, or an amended TST-01, in the plan at `8600deb`. I found neither.
- **Disposition**: accept
- **Grill notes**: the user wanted time mocked, not passed in (the agent had misread the earlier answer), and asked to be grilled on how that fits the rest of the rules. Resolved: collaborators (repositories, gateways, HTTP clients, other core services) are passed in and faked through a `Protocol`; runtime facilities (the clock, sleeping, randomness, environment variables) are read directly and mocked with the test framework, never passed as parameters. D-prevent-overengineering.38 rewritten; D-prevent-overengineering.17 and TST-01 stay as they are; FIX-04 and T18 to T20 are reworded to match.

### SR3-F2 · D-prevent-overengineering.39 binds every skill, but K6 changes only `specify.md`
- **Dimension**: Truthful Reporting · **Severity**: Minor · **Confidence**: high
- **Where**: `.specs/decisions/prevent-overengineering.md` D-prevent-overengineering.39 (`:442`, Binds project, Decided by agent); Spec `FIX-05` / `FIX-05.S1` (spec.md:671-680); task T21 (`**Fixes**`: specify.md:96,104,340,405); `skills/spec-driven/references/implement.md:157,198,317`; `agents/change-reviewer.md:45`; `skills/spec-driven/references/specify.md:89,294`
- **Problem**: D-prevent-overengineering.39 says "in the skills, 'scope' means only the Small, Medium, Large or Complex size". K6 applies that rule only to `specify.md`. After K6, other files that Execute and the Change Reviewer read still use "scope" for the feature's boundary. An active project Decision would then be broken on the day it ships. Inside `specify.md`, FIX-05.S1's step "no other sentence uses 'scope' for the boundary" reads two ways. It is unclear whether it also covers "scope creep" (`:294`) and "what is in scope" (`:89`), and T21's Fixes list names neither line.
- **Evidence**:
  - record:442: "in the skills, 'scope' means only the Small, Medium, Large or Complex size of a feature. What a feature includes and excludes is its boundary".
  - `implement.md:157`: "The scope boundary is the feature spec - do not test beyond it." `:198`: "expands scope beyond the spec". `:317`: "### 8. Scope Guardrail".
  - `change-reviewer.md:45`: "**Practical Judgment**: scope creep and unrequested behavior".
  - `specify.md:89`: "what is in scope and what is explicitly out"; `:294`: "Documented to prevent scope creep."
  - D-prevent-overengineering.39's own Trade-off already keeps "Out of Scope" under its established name.
- **Failure scenario**: a later feature edits `implement.md`. It reads D-prevent-overengineering.39 as a Repo Standard, finds "Scope Guardrail" and "The scope boundary is the feature spec", and must either stop and raise a Decision conflict or rename text it was not asked to touch.
- **Recommendation**: the removal option first. Narrow D-prevent-overengineering.39 to what K6 does: "the scope", as a noun on its own, means the size, and the established compounds ("Out of Scope", "in scope", "scope creep") keep their names. Then reword FIX-05.S1's step to "no sentence uses 'the scope' for the boundary". The other option is to extend T21, or add one task, to rename the boundary uses in `implement.md` and `change-reviewer.md`.
- **Would change my mind**: a clause in D-prevent-overengineering.39 or FIX-05 that already limits the rule to `specify.md` or exempts the established compounds.
- **Disposition**: accept
- **Grill notes**: the removal option. D-prevent-overengineering.39 is narrowed: "the scope" as a noun on its own means the size; established phrases ("in scope", "out of scope", "Out of Scope", "scope creep", "Scope Guardrail") keep their everyday meaning. FIX-05.S1's step becomes "no sentence uses 'the scope' for the boundary". No Task is added.

### SR3-F3 · The glossary still says a touched Grandfathered Test is claimed or dropped
- **Dimension**: Truthful Reporting · **Severity**: Minor · **Confidence**: high
- **Where**: `CONTEXT.md:129-131` (Grandfathered Test); `.specs/decisions/prevent-overengineering.md` D-prevent-overengineering.33 (`:405`, the grill reads `CONTEXT.md` first) and .35 (`:418`); Spec user story "Every file agrees with the new rules" (spec.md:614) and its Independent Test (spec.md:719); Ticket K6 **Delivers** (tasks.md:79); record "Verifier round 1 follow-up" (`:187`); legacy `docs/adr/0002-scenarios-not-tests-are-the-contract.md:3`
- **Problem**: K6 promises that every file that states a test rule agrees. The follow-up search covered "every skill and agent file", and the glossary was not part of it. `CONTEXT.md` still defines a Grandfathered Test as one that, once touched, "must be claimed by a back-filled Scenario or treated as an Unclaimed Test". D-prevent-overengineering.35 says a touched test that breaks the test rule is removed and never claimed. This is the same contradiction SR2-F5 fixed in `SKILL.md` and `coding-principles.md`. Under D-prevent-overengineering.33 every grill reads the glossary first, and the glossary's definitions win when a term is in doubt.
- **Evidence**:
  - `CONTEXT.md:130`: "It keeps its protection until a Change touches it; then it must be claimed by a back-filled Scenario or treated as an Unclaimed Test."
  - record:418 (D-prevent-overengineering.35): "the test is removed, not repaired and not claimed by a back-filled Scenario."
  - spec.md:614: "I want every file that states a rule to say the same thing". tasks.md:79: "every skill and agent file that states a test rule ... agrees".
  - record:187: "searched every skill and agent file for test-double rules".
  - ADR 0002:3 says the same as the glossary. It is legacy and never rewritten, and the record's Related (record:468) says only that D-prevent-overengineering.18 "builds on it", not that D-prevent-overengineering.35 narrows it.
- **Failure scenario**: an executor breaks a grandfathered test that only asserts `mock_client.get.assert_called_once()`. It looks up "Grandfathered Test" in `CONTEXT.md`, back-fills a Scenario "the client is called once", and keeps the test. That is the coverage D-prevent-overengineering.35 exists to remove.
- **Recommendation**: add one clause to the `CONTEXT.md` definition, either in a T15 to T23 task that already touches test wording or in one small task: "... or, if it breaks the test rule, removed (`standards.md` section 3)". Add `CONTEXT.md` to the story's Independent Test, and add to the record's Related that D-prevent-overengineering.35 narrows ADR 0002's claim-or-drop rule.
- **Would change my mind**: a rule that a skill reference overrides a glossary definition wherever the two disagree.
- **Disposition**: accept
- **Grill notes**: one small Task adds to the `CONTEXT.md` Grandfathered Test definition: "or, if it breaks the test rule (`standards.md` section 3), removed". The record's Related notes that D-prevent-overengineering.35 narrows ADR 0002's claim-or-drop rule.

### SR3-F4 · The index row, the Consequences and the design still describe superseded choices
- **Dimension**: Communication · **Severity**: Minor · **Confidence**: high
- **Where**: `.specs/decisions/summary.md:8` (prevent-overengineering row); `.specs/decisions/prevent-overengineering.md` `## Consequences` (`:449-461`, in particular `:456`); `design.md:23` (diagram node DS); spec.md:341 (P1 Design user story)
- **Problem**: three places still state choices that SR2 replaced, and the Consequences say nothing about the two Decisions this round added:
  - The `summary.md` row, which consumers read first to decide what to open, still says the core is "the core domain". SR2-F4 rewrote D-prevent-overengineering.15 and .33 to "the part of the feature that answers its purpose".
  - The Consequences say `mocking.md` "puts doubles at the wire". SR2-F2 dropped that placement (D-prevent-overengineering.17's `Changed` line).
  - The Consequences have no line for D-prevent-overengineering.38 (time) or .39 ("scope").
  - `design.md:23` and spec.md:341 still say "core domain".
- **Evidence**:
  - `summary.md:8`: "Design uses Middle Out ... with the core domain as the core".
  - record:456: "`skills/tdd/mocking.md` keeps dependency injection of real dependencies, bans test-only parameters, puts doubles at the wire, adds the outcome rule".
  - record:298: "the 'three placements' for a test double (at the wire, inside the real object, a patch) were dropped".
  - `design.md:23`: "three structures, Middle Out from the core domain". spec.md:341: "I want the core domain to get deliberate, typed architecture".
  - `rg -n "Clock|D-prevent-overengineering.3[89]"` over the Consequences section finds nothing.
- **Failure scenario**: a later feature in a supporting area reads only the `summary.md` row, concludes that it has no core because it does not touch the core domain, and skips the core question in its grill. That is the reading SR2-F4 rejected.
- **Recommendation**: wording only, with no new Task. Change the `summary.md` row to "with the part that answers the purpose as the core". Replace "puts doubles at the wire" with "the Scenario draws the line; fakes are typed by structural `Protocol`s". Add one Consequences line each for D-prevent-overengineering.38 and .39 (as resolved by SR3-F1 and SR3-F2). Correct `design.md:23` and spec.md:341.
- **Would change my mind**: a rule that `summary.md` rows and the Consequences are frozen once a record becomes `active`.
- **Disposition**: accept
- **Grill notes**: wording fix with no Task: the `summary.md` row, the record's Consequences (with one line each for D-prevent-overengineering.38 and .39 as they now stand), `design.md:23` and `spec.md:341`.
