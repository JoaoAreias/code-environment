# adopt-sdd-ideas Validation

**Date**: 2026-12-11
**Spec**: `.specs/features/adopt-sdd-ideas/spec.md`
**Diff range**: `3fba5a9..88a3901` (48 commits on branch `feat/integrate-open-spec`: Tasks T1 to T35, and fix Ticket K11 with T36 `1bee78b`, T37 `bda2713` and T38 `781af3f`, plus the planning, report and lessons commits between them)
**Verifier**: independent sub-agent (author ≠ verifier)
**Result**: ❌ FAIL

This is round 5, after fix Ticket K11 (T36 to T38) and Decision D-adopt-sdd-ideas.34, which makes a surviving mutant a gap only when it breaks behavior an Acceptance Criterion states.

- **Round 1** matched all 34 Scenarios of that time, killed 27 of 27 mutants and listed three defects outside every Scenario; Change Review CR1 turned them into Findings, which Ticket K8 repaired.
- **Round 2** matched all 32 live Scenarios of that time and failed on two gaps: a surviving mutant (`--all` demanding a test for a `retired` Scenario) and a stale rule in `agents/spec-reviewer.md`. Ticket K9 repaired both.
- **Round 3** matched all 33 live Scenarios of that time and failed on one surviving mutant: under `--all`, a test of any feature with the same Scenario ID counted as proof. Ticket K10 repaired it.
- **Round 4** matched all 34 live Scenarios of that time and failed on 8 survivors of 54 mutants: three on behavior a criterion states (A8 and A15 on DRIFT-01, S4 on VERI-01) and five on behavior no criterion states. Ticket K11 repaired the three, and D-adopt-sdd-ideas.34 accepted the five as unproven.

Round 5: all 37 live Scenarios match their Spec outcome, every gate exits 0, and the three round 4 gaps are closed. The verdict is negative for one reason: 4 of 60 mutants survive on behavior that a criterion's SHALL sentence states and that no Scenario of that criterion covers (VERI-01, TOOLS-01, XSPEC-02, INTEROP-01). In each case the test proves its Scenario exactly; the criterion promises more than its Scenarios say.

---

## Task Completion

| Task | Status | Notes |
| ---- | ------ | ----- |
| T1 to T35 | ✅ Done | Tickets K1 to K10 |
| T36 | ✅ Done | Ticket K11: `1bee78b`, Scenario DRIFT-01.S4 and its test |
| T37 | ✅ Done | Ticket K11: `bda2713`, Scenario VERI-01.S2 and its test |
| T38 | ✅ Done | Ticket K11: `781af3f`, criterion SENSOR-01 and the sensor rule in `validate.md`, `sub-agents.md` and `SKILL.md` |

`tasks.md` has no unchecked box and its `**Status**` is `Done` (`tasks.md:16`).

---

## Scenario-Anchored Check

One row per live Scenario, `test` and `inspect` alike: 18 by tests, 19 by inspection. The 3 retired Scenarios have no row. Test line numbers are those of the assertions.

| Scenario | Spec-defined outcome (Then) | `file:line` + assertion | Result |
| -------- | --------------------------- | ----------------------- | ------ |
| XSPEC-01.S1 | exit 0 | `tests/test_validate_scenarios.py:89` - `assertEqual(code, 0, out)` after `validate(self, "base", "retired-no-test")` at `:88`, run on `demo`; the fixture spec has DEMO-01.S1 `test` with its test (`tests/fixtures/retired-no-test/.specs/features/demo/spec.md:34`) and DEMO-02.S1 `**Proof**: retired` with none (`:45`) | ✅ PASS |
| XSPEC-01.S2 | exit 0 under `--all` | `tests/test_validate_scenarios.py:99` - `assertEqual(code, 0, out)` after `validate(self, "base", "retired-no-test", args=("--all",))` at `:98` | ✅ PASS |
| XSPEC-02.S1 | non-zero exit; output names the test and the Scenario ID as retired | `tests/test_validate_scenarios.py:110` - `assertNotEqual(code, 0, out)`; `:111` - `assertRegex(out, r"ERROR .*test_rows_are_exported_as_csv: Scenario DEMO-02\.S1 is retired")`; the fixture test carries the retired Scenario's text (`tests/fixtures/retired-claimed/tests/test_demo.py.txt:14-20`) | ✅ PASS |
| XSPEC-04.S1 | both templates offer `## Changes to Earlier Specs` with ID, new text or retired, and reason columns; the text says a fully retired criterion keeps its text | `skills/spec-driven/references/specify.md:299-306` (Small) and `:492-499` (Medium and above) each hold the section with the header `ID`, `New text or retired`, `Reason`; `:207` says "A criterion whose Scenarios are all retired keeps its text and gets no row", so both Then steps are stated | ✅ PASS |
| XSPEC-05.S1 | one Task per changed earlier spec; its single commit holds the spec rewrite, the Changed line and the test updates or removals | `skills/spec-driven/references/tasks.md:149` - "write one Task for each earlier spec its rows name ... Its single commit holds the spec rewrite, its `Changed` line and the test updates or removals"; `skills/spec-driven/references/implement.md:120-126` - step 4c lists the same three parts and says "The Task's single commit holds all three" | ✅ PASS |
| XSPEC-06.S1 | inspect Scenario retired and restated, never rewritten in place; a retired Scenario returns only through a later row; rules apply to legacy plans; foreign plans never changed this way | `skills/spec-driven/references/specify.md:213` - "retired and restated as a Scenario of this feature, never rewritten in place"; `:214` - "returns only through a later feature's row"; `:215` - a legacy plan "is covered by the same rules"; `:216` - a foreign plan "is never changed this way"; each Then step has its own sentence | ✅ PASS |
| XSPEC-07.S1 | the reviewer checks each row against the earlier spec and the tests that claim the ID | `agents/spec-reviewer.md:49` - under Verification (`:44`): "check each row against the earlier spec and the tests that claim the ID", followed by how to find those tests, so the Then step is stated in the dimension the When names | ✅ PASS |
| DRIFT-01.S1 | non-zero exit; output names feature beta and its Scenario ID as missing a test | `tests/test_validate_scenarios.py:168` - `assertNotEqual(code, 0, out)`; `:169` - `assertRegex(out, r"ERROR Scenario BETA-01\.S1 of feature beta has no test proving it")`, after `os.remove` of beta's test at `:166` and a `--all` run at `:167` | ✅ PASS |
| DRIFT-01.S2 | exit 0 | `tests/test_validate_scenarios.py:179` - `assertEqual(code, 0, out)` with `--all` on `base` + `proof-missing-row`: the only Scenario is `inspect` and the table has no row for it | ✅ PASS |
| DRIFT-01.S3 | non-zero exit; output names beta's Scenario ID as drifted | `tests/test_validate_scenarios.py:191` - `assertNotEqual(code, 0, out)`; `:192` - `assertRegex(out, r"ERROR .*Scenario BETA-01\.S1 text drifted from the spec\n +spec \(beta\):")`, on `two-features` + `two-features-beta-drifted` ("count 4" in the test, `tests/fixtures/two-features-beta-drifted/tests/test_beta.py.txt:11`, against "count 3" in the spec) | ✅ PASS |
| DRIFT-01.S4 | non-zero exit; output names the first Scenario of that feature as having no test proving it | `tests/test_validate_scenarios.py:203` - `assertNotEqual(code, 0, out)`; `:204` - `assertRegex(out, r"ERROR Scenario GAMMA-01\.S1 of feature gamma has no test proving it")`, after `validate(self, "one-feature-two-scenarios", args=("--all",))` at `:202`; the fixture has two `test` Scenarios (`tests/fixtures/one-feature-two-scenarios/.specs/features/gamma/spec.md:34`, `:45`) and a test for the second only (`tests/fixtures/one-feature-two-scenarios/tests/test_gamma.py.txt:8`) | ✅ PASS |
| DRIFT-03.S1 | the Verifier runs `validate_scenarios.py --all`; each failure becomes a fix Task in the feature's fix Ticket | `skills/spec-driven/references/validate.md:57` - "Then run the cross-feature check: `... validate_scenarios.py --all`"; `:59` - "Each error is a gap ... it becomes a fix Task in this feature's fix Ticket for the round"; `skills/spec-driven/references/sub-agents.md:101` - "It then runs `validate_scenarios.py --all` ... each failure is a gap that becomes a fix Task in the feature's fix Ticket"; both files the Given names state both Then steps | ✅ PASS |
| DRIFT-04.S1 | exit 0 | `tests/test_validate_scenarios.py:125` - `assertEqual(code, 0, out)` on `same-id-alpha-tested` + `same-id-beta-tested`, run on `beta` (`:124`); both specs define REV-01.S1 with different text and each test carries its own | ✅ PASS |
| DRIFT-04.S2 | non-zero exit; output names REV-01.S1 as having no test proving it | `tests/test_validate_scenarios.py:137` - `assertNotEqual(code, 0, out)`; `:138` - `assertRegex(out, r"ERROR Scenario REV-01\.S1 has no test proving it")`, on `same-id-alpha-tested` alone, run on `beta` | ✅ PASS |
| DRIFT-04.S3 | non-zero exit under `--all`; output names REV-01.S1 of feature beta as having no test proving it | `tests/test_validate_scenarios.py:150` - `assertNotEqual(code, 0, out)`; `:151` - `assertRegex(out, r"ERROR Scenario REV-01\.S1 of feature beta has no test proving it")`, after `validate(self, "same-id-alpha-tested", args=("--all",))` at `:149` | ✅ PASS |
| VERI-01.S1 | non-zero exit; output names the missing `**Verifier**: independent sub-agent` line | `tests/test_validate_state.py:20` - `assertNotEqual(code, 0, out)`; `:21` - `assertRegex(out, r"ERROR demo: .*lacks the line '\*\*Verifier\*\*: independent sub-agent'")`; `:22` - `assertIn("validate_state: 1 error(s)", out)`; fixture `tests/fixtures/state-no-verifier-line/.specs/features/demo/validation.md:7` has a PASS verdict, `:13` has `file:line` evidence, and no Verifier line | ✅ PASS |
| VERI-01.S2 | exit 0 | `tests/test_validate_state.py:33` - `assertEqual(code, 0, out)` after `build_repo(self, "base", "state-verifier-line")` at `:31`; the fixture report has the Verifier line (`tests/fixtures/state-verifier-line/.specs/features/demo/validation.md:6`), a PASS verdict (`:8`) and `file:line` evidence (`:14`) | ✅ PASS |
| VERI-02.S1 | no same-agent or fresh-eyes fallback; Execute stops and the feature stays not done | `skills/spec-driven/SKILL.md:161` - "If none can be started for it, Execute stops, says that independent verification cannot run, and leaves the feature not done"; `skills/spec-driven/references/sub-agents.md:124` - "the agent that wrote the code never verifies it ... the feature stays not done"; `skills/spec-driven/references/validate.md:18` - the same, and "never works through this checklist in the Verifier's place"; a search of `skills/`, `agents/` and `README.md` for `fresh-eyes`, `fresh eyes`, `same-agent`, `same agent` and `self-verif` returns nothing | ✅ PASS |
| SENSOR-01.S1 | a survivor on behavior a criterion states is a gap and becomes a fix Task; a survivor on behavior no criterion states is listed in `validation.md` as unproven behavior and does not fail verification | `skills/spec-driven/references/validate.md:114` - "Behavior an Acceptance Criterion of the Spec states ... Report it as a gap; it becomes a fix task in the round's fix Ticket"; `:115` - "Behavior no criterion states: list it in `validation.md` as unproven behavior ... It is not a gap and does not fail verification"; `:126`, `:291`, `:293` and `:387` repeat the rule in the report rule, the template and the tips; `skills/spec-driven/SKILL.md:157` and `skills/spec-driven/references/sub-agents.md:102` say the same and do not contradict it | ✅ PASS |
| TOOLS-01.S1 | rendered frontmatter excludes Edit, NotebookEdit and the sub-agent tool; names none of Read, Grep, Glob, Bash, Write as disallowed | `tests/test_install.py:154` - `assertEqual(len(disallowed), 1, lines)`; `:157` - `assertIn(tool, tools, name)` for `Edit`, `NotebookEdit`, `Agent`; `:159` - `assertNotIn(tool, tools, name)` for `Read`, `Grep`, `Glob`, `Bash`, `Write`; both reviewers, after a real `install.sh` run into a sandbox directory (`:149-150`) | ✅ PASS |
| TOOLS-02.S1 | each opencode reviewer holds a permissions rule denying `subagent`; neither denies `edit` | `tests/test_install.py:175` - `assertIn({"action": "subagent", "resource": "*", "effect": "deny"}, rules, name)`; `:176` - `assertNotIn("edit", [rule.get("action") for rule in rules if rule.get("effect") == "deny"], name)`; both reviewers | ✅ PASS |
| SUMM-01.S1 | a Spec Review report opens with both summary sections, two to five sentences each, before the dimension table | `agents/spec-reviewer.md:115` - "Open it with the two summary sections that file describes ... before the dimension table"; `skills/spec-driven/references/finding-format.md:14` and `:18` - the layout puts both sections above `## Dimensions` (`:25`); `:82` - "of two to five sentences each ... after the header lines and before the dimension table" | ✅ PASS |
| SUMM-02.S1 | a Change Review report opens with "What this Change does" before the dimension table | `agents/change-reviewer.md:87` - "Open it with the summary section that file describes, \"What this Change does\", before the dimension table"; `skills/spec-driven/references/finding-format.md:23` and `:82` - one section `## What this Change does` in the same place | ✅ PASS |
| SUMM-03.S1 | a summary the human calls wrong is recorded as a Finding that the plan can be misread, with a Disposition | `skills/spec-driven/references/review.md:29` - "the reviewer misread the plan, so the plan can be misread. Record that as a Finding ... It gets a Disposition like any other Finding", in the steps after a reviewer returns (`:25`) | ✅ PASS |
| UNCH-01.S1 | both templates offer an optional `## Unchanged Behavior` section with SHALL CONTINUE TO criteria carrying IDs, Scenarios and proof types, written only when the grill settled such a behavior | `skills/spec-driven/references/specify.md:284-297` (Small) and `:475-488` (Medium and above) - each has the section, the note "[Optional. Write this section only when the grill settled a behavior ...]", a `SHALL CONTINUE TO` criterion with an ID, a Scenario and a `**Proof**` line; `:170` states the same rule in the process text | ✅ PASS |
| UNCH-02.S1 | non-zero exit; output names the criterion's ID | `tests/test_validate_spec.py:104` - `assertNotEqual(code, 0, out)`; `:105` - `assertRegex(out, r"ERROR .*DEMO-02 has no Scenario")`, on fixture `spec-unchanged-no-scenario` | ✅ PASS |
| UNCH-03.S1 | the hand-off lists the repro, the root cause, the seam and the behaviors the fix could break, each with a concrete case; each becomes a grill question, never a criterion by default | `skills/diagnosing-bugs/SKILL.md:152-155` - the four inputs; `:155` - "Give each one with a concrete case: the caller or input, and what it produces today"; `:168` - "becomes a grill question in Specify, never a criterion by default" | ✅ PASS |
| PBT-01.S1 | both files allow a property-based test as a `test` proof under the four conditions | `skills/spec-driven/references/standards.md:75-80` - allowed for a Given that ranges over many inputs, with the four numbered conditions (one Scenario, fixed seed, Scenario text in the docstring, the project's own library); `skills/tdd/SKILL.md:41` - the same four conditions in one sentence | ✅ PASS |
| INTEROP-01.S1 | the Review context lists both files as Repo Standard sources | `tests/test_prep_review.py:258` - ``assertRegex(out, r"(?m)^- Repo Standard sources: `\.kiro/steering/tech\.md`, `openspec/config\.yaml`$")``, after a Spec Review preparation of native feature `demo` (`:256`) | ✅ PASS |
| INTEROP-02.S1 | the Review context lists `openspec/specs/auth/spec.md` as the current spec for auth | `tests/test_prep_review.py:273` - ``assertRegex(out, r"(?m)^- Current spec for `auth`: `openspec/specs/auth/spec\.md`$")`` | ✅ PASS |
| INTEROP-02.S2 | the Review context names otp as a new capability with no current spec | `tests/test_prep_review.py:285` - ``assertRegex(out, r"(?m)^- New capability `otp`: no current spec$")`` | ✅ PASS |
| INTEROP-03.S1 | section 1 lists `.kiro/steering/` and `openspec/config.yaml` among the Repo Standard sources | `skills/spec-driven/references/standards.md:14` - "Rule files of other planning tools: `.kiro/steering/` ... and `openspec/config.yaml`", an item of the "Look in" list of section 1 (`:9-17`) | ✅ PASS |
| REQS-01.S1 | the gate runs the two checks defined once in the file; a surprising behavior is a question naming the concrete case, never a criterion by default | `skills/spec-driven/references/specify.md:32-37` - the list is defined once ("They are defined here once"); `:232` - gate check 4 runs "the two checks defined in \"Requirement-Set Checks\" above" and says "one question that names the concrete case ... never added as a criterion by default" | ✅ PASS |
| REQS-02.S1 | the reviewer runs the checks from `specify.md`; a conflict is a Finding naming the criterion IDs; a surprising behavior is a Thought Partnership Finding naming the concrete case | `agents/spec-reviewer.md:56` - under Verification: "run the two requirement-set checks that `SD/references/specify.md` defines ... a Finding that names both criterion IDs ... a Thought Partnership Finding that names the concrete case" | ✅ PASS |
| CONTEST-01.S1 | a disagreement without evidence the reviewer could have read is not offered as an argument | `skills/spec-driven/references/review.md:33` - "A disagreement you cannot back that way is not offered as an argument", in the grill step (`:30`) | ✅ PASS |
| CONTEST-02.S1 | the ESCALATE marker is described; the Grill notes line records contest or escalation | `skills/spec-driven/references/review.md:34` - "mark it `ESCALATE: <what only the human knows>` and put it to the human as a question, without arguing either side"; `:35` - the `**Grill notes**:` line "records which of the two it was: `contest` ... or `escalation`" | ✅ PASS |
| DOC-02.S1 | the README describes retired Scenarios, the `--all` check, the independent-only Verifier and the tool-limited reviewers | `README.md:148-154` - a retired Scenario needs no test and no row; `:136-141` - `validate_scenarios.py --all`, an error "whenever the break happened"; `:126-131` - always a separate sub-agent, Execute stops otherwise; `:156-161` - `disallowedTools: Edit, NotebookEdit, Agent` and the opencode `subagent` denial; all four sit in the section "Spec-driven workflow and reviews" (`:65`) | ✅ PASS |

No spec-precision gap: every `test` Scenario names an exit status or an output, and its test asserts that value. By the test rule of `standards.md` section 3, each test runs the real script or the real `install.sh` in a throwaway directory and asserts exit status and output; none fakes code its Scenario includes.

`validate_scenarios.py adopt-sdd-ideas --root . --since 3fba5a9` (run after this table was written): 0 errors, exit 0 - "40 Scenario(s) in adopt-sdd-ideas; 37 proven"

`validate_scenarios.py --all --root .` (every feature's `test` Scenarios): 0 errors, exit 0 - "52 test Scenario(s) in every feature; 52 proven"

`validate_state.py adopt-sdd-ideas --root .` (run after this report was written): exit 1, as it must with this verdict - "validation.md verdict is FAIL"

**Status**: ❌ Gaps present (none in the table; see Ranked Gaps)

### Retired Scenarios

DRIFT-02.S1, .S2 and .S3 carry `**Proof**: retired` and a `**Changed**` line (`spec.md:283`, `:295`, `:307`). `grep -rn "DRIFT-02" tests/` returns nothing, so no test claims any of them, and the single-feature run reports no retired-claim error.

### Stale wording check

Searched every file under `skills/`, `agents/` and `README.md` for `pre-existing`, `--all --since`, `base commit`, `warning`, `no longer applies` and `retired`:

- A pre-existing warning for `--all`: none. The `pre-existing` hits are about tests and dead code (`skills/spec-driven/SKILL.md:31`, `implement.md:88`, `:95`, `:410`, `coding-principles.md:35`).
- An `--all --since` comparison with a base commit: none. Neither phrase occurs. `validate.md:57` says "the check makes no comparison with an earlier commit".
- Rewriting a fully retired criterion to say it no longer applies: none. The two `no longer applies` hits (`review.md:87`, `skills/domain-modeling/GRILLING-RECORD-FORMAT.md:129`) are the rule for Decisions.
- A row required for a fully retired criterion: none. `specify.md:207` says it "gets no row" and `agents/spec-reviewer.md:51` says it "needs no row".

### Round 4 survivors, re-injected

| Mutant | Now | Criterion that states the broken behavior |
| ------ | --- | ----------------------------------------- |
| A8 (`--all`: a feature with any proven Scenario counts as fully proven) | ✅ Killed by DRIFT-01.S4 | - |
| A15 (`--all`: `checked[1:]`) | ✅ Killed by DRIFT-01.S4 | - |
| S4 (the Verifier-line error is always raised) | ✅ Killed by VERI-01.S2 | - |
| A11 (`--all` ignores `--no-missing`) | Survives | no criterion |
| A14 (the usage guard for `--all` with a feature or `--only` removed) | Survives | no criterion |
| P8 (the retired-claim error also raised for an `inspect` Scenario) | Survives | no criterion: XSPEC-02 states only what happens to a claim on a `retired` Scenario |
| A10 (`--all`: a drifted Scenario is also reported as missing) | Survives | no criterion: DRIFT-01 says each missing or drifted test is reported, not that a drifted one is reported once |
| S5 (the Verifier line is required only on a PASS report) | Survives | VERI-01 by its wording, accepted as unproven by D-adopt-sdd-ideas.34 (see the note under Unproven behavior) |

---

## Ranked Gaps

Each gap is a surviving mutant on behavior that a criterion's SHALL sentence states. Each entry quotes the criterion and gives the input that tells the mutant from the real code; every input was run against both programs in a throwaway directory.

### 1. A report with a different Verifier line is not proven to fail (VERI-01)

- **Criterion**: "IF `validation.md` lacks the line `**Verifier**: independent sub-agent` THEN `validate_state.py` SHALL fail with a message naming the missing line." (`spec.md:371`)
- **Mutant S6**: `skills/spec-driven/scripts/validate_state.py:118`, `startswith(VERIFIER_LINE)` → `startswith("**Verifier**:")`. Any line that begins `**Verifier**:` satisfies the gate. Suite: 52 of 52 pass.
- **Input**: fixture `state-verifier-line` with line 6 changed to `**Verifier**: the agent that wrote the code`. Real: "lacks the line '**Verifier**: independent sub-agent'", exit 1. Mutant: 0 errors, exit 0.
- **Why it matters**: this is the report the gate exists to stop, one whose Verifier line says someone other than an independent sub-agent verified. VERI-01.S1 covers only a report with no Verifier line at all, and VERI-01.S2 only the accepted line.
- **Fix**: one Scenario under VERI-01 with its test: a report whose Verifier line names another verifier exits non-zero and names the missing line. No production code changes.

### 2. The reviewers are not proven to keep the SonarQube tools (TOOLS-01)

- **Criterion**: "each rendered agent SHALL exclude the file-editing tools and the sub-agent tool, and SHALL keep Read, Grep, Glob, Bash and Write, plus the SonarQube tools for the change-reviewer." (`spec.md:428`)
- **Mutant R10**: `render-adapters.js:31`, the limit becomes `disallowedTools: Edit, NotebookEdit, Agent, mcp__sonarqube__search_sonar_issues_in_projects`. Suite: 52 of 52 pass.
- **Input**: `install.sh` into a sandbox directory. Real: `claude/agents/change-reviewer.md:4` reads `disallowedTools: Edit, NotebookEdit, Agent`. Mutant: the same line also names the SonarQube tool, and the change-reviewer, which stops when it has no SonarQube tools (`agents/change-reviewer.md:13`), can no longer search issues.
- **Cause**: `tests/test_install.py:158-159` checks five tool names; TOOLS-01.S1's Then steps name those five and not the SonarQube tools the criterion names.
- **Fix**: extend TOOLS-01.S1 (or add a Scenario) so the rendered change-reviewer names no SonarQube tool as disallowed, and assert it. Asserting that the disallowed list is exactly `Edit`, `NotebookEdit`, `Agent` would cover every mutant of this kind. No production code changes.

### 3. A test that claims a retired Scenario is not proven to fail under `--all` (XSPEC-02)

- **Criterion**: "IF a test claims a Scenario marked `**Proof**: retired` THEN `validate_scenarios.py` SHALL fail with a message naming the test and the retired Scenario ID." (`spec.md:155`). The sentence does not limit the rule to a single-feature run.
- **Mutant X1**: `skills/spec-driven/scripts/validate_scenarios.py:139`, `== "retired"` → `== "retired" and not all_features`. Suite: 52 of 52 pass.
- **Input**: `base` + `retired-no-test` + `retired-claimed`, `--all`. Real: "test_rows_are_exported_as_csv: Scenario DEMO-02.S1 is retired", exit 1. Mutant: 0 errors, exit 0.
- **Why it matters**: `--all` is the cross-feature check, the run in which another feature's stale claim on a retired Scenario would be seen. XSPEC-02.S1 runs on one feature only.
- **Fix**: one Scenario under XSPEC-02 with its test: the same Given, `--all`, non-zero exit naming the test and the Scenario ID. No production code changes.

### 4. Only one Kiro steering file is ever listed in a test (INTEROP-01)

- **Criterion**: "it SHALL list every `.kiro/steering/*.md` file and `openspec/config.yaml` that exist." (`spec.md:544`)
- **Mutant X2**: `skills/spec-driven/scripts/prep_review.py:165`, the files of each glob cut to the first (`[...][:1]`). Suite: 52 of 52 pass.
- **Input**: `base` + `design` + `standards-kiro-openspec` with a second file `.kiro/steering/product.md`, `prep_review.py spec demo`. Real: "Repo Standard sources: `.kiro/steering/product.md`, `.kiro/steering/tech.md`, `openspec/config.yaml`". Mutant: `.kiro/steering/tech.md` is missing from the line.
- **Cause**: fixture `standards-kiro-openspec` holds one steering file, so "every" is tested with one.
- **Fix**: add a second steering file to the fixture and name both in INTEROP-01.S1's Given and Then (the test's regex follows), or add a Scenario with two files. No production code changes. This is the weakest of the four: the mutated line is older than this Change, and the Change added only the glob pattern to the list it reads.

### How wide the search was

All four gaps share one shape: the SHALL sentence is wider than the Scenarios under it. To make this list more than one more sample, each of the 10 criteria this feature proves by tests was read for that shape, and a mutant was injected wherever the sentence said more than its Scenarios. XSPEC-01, DRIFT-01, DRIFT-04, TOOLS-02, UNCH-02 and INTEROP-02 gave no survivor (for example "every capability" in INTEROP-02 is killed both ways, Q7 and Q8, and "with its feature name" for a drifted test in DRIFT-01 is killed, X3). The human may also close a gap by narrowing the criterion's sentence to what its Scenarios say, in place of a new Scenario; that is a Spec change and theirs to decide.

---

## Discrimination Sensor

Scratch: a temporary worktree outside the repository (`git worktree add --detach <scratchpad>/wt HEAD`). Each mutation was applied alone, the full suite (`python3 -m unittest discover -s tests`, 52 tests) was run in the scratch, and the file was restored before the next. The worktree was removed with `git worktree remove --force`. `git status --porcelain` of the real tree was empty before the sensor and empty after it.

Line numbers are those of `HEAD` (`88a3901`).

| Mutation | File:line | Description | Killed? |
| -------- | --------- | ----------- | ------- |
| A8 | `skills/spec-driven/scripts/validate_scenarios.py:151` | `--all`: a feature with any proven Scenario counts as fully proven (round 4 survivor) | ✅ Killed by DRIFT-01.S4 |
| A15 | `skills/spec-driven/scripts/validate_scenarios.py:151` | `--all`: the first checked Scenario is skipped, `checked[1:]` (round 4 survivor) | ✅ Killed by DRIFT-01.S4 |
| S4 | `skills/spec-driven/scripts/validate_state.py:118` | the Verifier-line error is always raised (round 4 survivor) | ✅ Killed by VERI-01.S2 |
| A11 | `skills/spec-driven/scripts/validate_scenarios.py:154` | `--all`: `--no-missing` ignored (round 4 survivor) | ❌ Survived, no criterion → unproven behavior |
| A14 | `skills/spec-driven/scripts/validate_scenarios.py:197` | the usage guard for `--all` with a feature or `--only` removed (round 4 survivor) | ❌ Survived, no criterion → unproven behavior |
| P8 | `skills/spec-driven/scripts/validate_scenarios.py:139` | the retired-claim error is also raised for an `inspect` Scenario (round 4 survivor) | ❌ Survived, no criterion → unproven behavior |
| A10 | `skills/spec-driven/scripts/validate_scenarios.py:154` | `--all`: a drifted Scenario is also reported as missing (round 4 survivor) | ❌ Survived, no criterion → unproven behavior |
| S5 | `skills/spec-driven/scripts/validate_state.py:118` | the Verifier line is required only on a PASS report (round 4 survivor) | ❌ Survived, accepted by D-adopt-sdd-ideas.34 → unproven behavior |
| A1 | `skills/spec-driven/scripts/validate_scenarios.py:150` | `--all`: `== "test"` → `!= "inspect"`, `retired` Scenarios also need a test | ✅ Killed by XSPEC-01.S2 |
| A2 | `skills/spec-driven/scripts/validate_scenarios.py:151` | `--all`: a test of any feature with the same ID proves the Scenario | ✅ Killed by DRIFT-04.S3 |
| A3 | `skills/spec-driven/scripts/validate_scenarios.py:150` | `--all`: `== "test"` → `!= "retired"`, `inspect` Scenarios also need a test | ✅ Killed by DRIFT-01.S2 |
| A4 | `skills/spec-driven/scripts/validate_scenarios.py:151` | `--all`: `unproven = []` | ✅ Killed by DRIFT-01.S1, DRIFT-01.S4, DRIFT-04.S3 |
| A5 | `skills/spec-driven/scripts/validate_scenarios.py:152` | `--all`: drift errors no longer added | ✅ Killed by DRIFT-01.S3 |
| A6 | `skills/spec-driven/scripts/validate_scenarios.py:153` | `--all`: the missing-test message omits the feature | ✅ Killed by DRIFT-01.S1, DRIFT-01.S4, DRIFT-04.S3 |
| A7 | `skills/spec-driven/scripts/validate_scenarios.py:154` | `--all`: `sid not in unmatched` → `sid in unmatched` | ✅ Killed by DRIFT-01.S1, DRIFT-01.S4, DRIFT-04.S3 |
| A9 | `skills/spec-driven/scripts/validate_scenarios.py:150` | `--all`: only the first feature that defines an ID is checked (`defs[:1]`) | ✅ Killed by DRIFT-04.S3 |
| A12 | `skills/spec-driven/scripts/validate_scenarios.py:151` | `--all`: `not in claimed_by` → `in claimed_by` | ✅ Killed by DRIFT-01.S1, DRIFT-01.S4, DRIFT-04.S3, XSPEC-01.S2 |
| A16 | `skills/spec-driven/scripts/validate_scenarios.py:151` | `--all`: the last checked Scenario is skipped (`checked[:-1]`) | ✅ Killed by DRIFT-01.S1, DRIFT-04.S3 |
| A17 | `skills/spec-driven/scripts/validate_scenarios.py:157` | `--all`: the run returns no errors | ✅ Killed by DRIFT-01.S1, .S3, .S4, DRIFT-04.S3 |
| P1 | `skills/spec-driven/scripts/validate_scenarios.py:167` | single feature: a retired Scenario is no longer skipped | ✅ Killed by XSPEC-01.S1 |
| P2 | `skills/spec-driven/scripts/validate_scenarios.py:139` | the retired-claim error is never raised | ✅ Killed by XSPEC-02.S1 |
| P3 | `skills/spec-driven/scripts/validate_scenarios.py:130` | a claim matches by ID only, text ignored | ✅ Killed by DRIFT-01.S3, DRIFT-04.S1 |
| P4 | `skills/spec-driven/scripts/validate_scenarios.py:175` | single feature: a claim by any feature with that ID proves the Scenario | ✅ Killed by DRIFT-04.S2 |
| P5 | `skills/spec-driven/scripts/validate_scenarios.py:140` | the retired-claim message omits the test's location and name | ✅ Killed by XSPEC-02.S1 |
| P6 | `skills/spec-driven/scripts/validate_scenarios.py:138` | a claim is credited to the first feature that defines the ID | ✅ Killed by DRIFT-04.S1 |
| P9 | `skills/spec-driven/scripts/validate_scenarios.py:167` | single feature: `test` Scenarios are skipped like retired ones | ✅ Killed by DRIFT-04.S2 |
| P10 | `skills/spec-driven/scripts/validate_scenarios.py:167-169` | single feature: a retired Scenario needs a `validation.md` row like an `inspect` one | ✅ Killed by XSPEC-01.S1 |
| P11 | `skills/spec-driven/scripts/validate_scenarios.py:140` | the retired claim is a warning, not an error | ✅ Killed by XSPEC-02.S1 |
| X1 | `skills/spec-driven/scripts/validate_scenarios.py:139` | the retired-claim error is not raised under `--all` | ❌ Survived, XSPEC-02 states it → ranked gap 3 |
| X3 | `skills/spec-driven/scripts/validate_scenarios.py:134-135` | the drift message no longer names the feature whose spec text it shows | ✅ Killed by DRIFT-01.S3 |
| L1 | `skills/spec-driven/scripts/scenarios_lib.py:37` | `PROOF_RE` no longer reads `retired` | ✅ Killed by XSPEC-01.S1, XSPEC-01.S2, XSPEC-02.S1 |
| L2 | `skills/spec-driven/scripts/scenarios_lib.py:151` | the `## Unchanged Behavior` heading is not parsed | ✅ Killed by UNCH-02.S1 |
| L3 | `skills/spec-driven/scripts/scenarios_lib.py:206` | `load_all_specs` keeps only the first feature per Scenario ID | ✅ Killed by DRIFT-04.S1, DRIFT-04.S3 |
| L5 | `skills/spec-driven/scripts/scenarios_lib.py:206` | `load_all_specs` keeps only the last feature per Scenario ID | ✅ Killed by DRIFT-04.S1, .S2, .S3 |
| L6 | `skills/spec-driven/scripts/scenarios_lib.py:126` | `parse_spec` reads `retired` as `test` | ✅ Killed by XSPEC-01.S1, XSPEC-01.S2, XSPEC-02.S1 |
| L7 | `skills/spec-driven/scripts/scenarios_lib.py:126` | `parse_spec` reads `retired` as `inspect` | ✅ Killed by XSPEC-01.S1, XSPEC-02.S1 |
| S1 | `skills/spec-driven/scripts/validate_state.py:118` | the Verifier-line check removed | ✅ Killed by VERI-01.S1 |
| S2 | `skills/spec-driven/scripts/validate_state.py:118` | the Verifier-line check inverted | ✅ Killed by VERI-01.S1, VERI-01.S2 |
| S3 | `skills/spec-driven/scripts/validate_state.py:41` | the required line shortened to `**Verifier**:`, message included | ✅ Killed by VERI-01.S1 (through the asserted message) |
| S6 | `skills/spec-driven/scripts/validate_state.py:118` | any line that begins `**Verifier**:` satisfies the gate, message unchanged | ❌ Survived, VERI-01 states it → ranked gap 1 |
| S7 | `skills/spec-driven/scripts/validate_state.py:118` | the line is looked for only in the first five lines of the report | ✅ Killed by VERI-01.S2 |
| R1 | `render-adapters.js:31` | the Claude Code limit drops `Agent` | ✅ Killed by TOOLS-01.S1 |
| R2 | `render-adapters.js:31` | the Claude Code limit also disallows `Write` | ✅ Killed by TOOLS-01.S1 |
| R3 | `render-adapters.js:76` | the Claude Code limit is not written | ✅ Killed by TOOLS-01.S1 |
| R4 | `render-adapters.js:34` | the opencode rule's effect `deny` → `allow` | ✅ Killed by TOOLS-02.S1 |
| R5 | `render-adapters.js:34` | the opencode rule denies `edit` in place of `subagent` | ✅ Killed by TOOLS-02.S1 |
| R6 | `render-adapters.js:79` | the opencode limit is not written | ✅ Killed by TOOLS-02.S1 |
| R7 | `render-adapters.js:34` | a second opencode rule also denies `edit` | ✅ Killed by TOOLS-02.S1 |
| R8 | `render-adapters.js:31` | the Claude Code limit drops `Edit` | ✅ Killed by TOOLS-01.S1 |
| R10 | `render-adapters.js:31` | the Claude Code limit also disallows a SonarQube tool | ❌ Survived, TOOLS-01 states it → ranked gap 2 |
| R11 | `render-adapters.js:31` | the Claude Code limit drops `NotebookEdit` | ✅ Killed by TOOLS-01.S1 |
| Q1 | `skills/spec-driven/scripts/prep_review.py:50` | `openspec/config.yaml` removed from the standard sources | ✅ Killed by INTEROP-01.S1 |
| Q2 | `skills/spec-driven/scripts/prep_review.py:53` | `.kiro/steering/*.md` removed from the standard globs | ✅ Killed by INTEROP-01.S1 |
| Q3 | `skills/spec-driven/scripts/prep_review.py:359` | the current-spec condition flipped | ✅ Killed by INTEROP-02.S1, .S2 |
| Q4 | `skills/spec-driven/scripts/prep_review.py:358` | the baseline is looked up under the change folder | ✅ Killed by INTEROP-02.S1, .S2 |
| Q5 | `skills/spec-driven/scripts/prep_review.py:356` | OpenSpec baselines are never listed | ✅ Killed by INTEROP-02.S1, .S2 |
| Q7 | `skills/spec-driven/scripts/prep_review.py:357` | only the first capability of the change is read | ✅ Killed by INTEROP-02.S2 |
| Q8 | `skills/spec-driven/scripts/prep_review.py:357` | the first capability of the change is skipped | ✅ Killed by INTEROP-02.S1 |
| X2 | `skills/spec-driven/scripts/prep_review.py:165` | only the first file of each standards glob is listed | ❌ Survived, INTEROP-01 states it → ranked gap 4 |
| F1 | `tests/fixtures.py:32` | sample tests keep the `.txt` suffix | ✅ Killed by 6 tests (XSPEC-01.S1, .S2, XSPEC-02.S1, DRIFT-01.S1, .S3, DRIFT-04.S1) |

**Sensor depth**: expanded (60 mutations: 16 on the `--all` path and its guard, 12 on the claim and per-feature path, 6 on `scenarios_lib.py`, 7 on `validate_state.py`, 10 on `render-adapters.js`, 8 on `prep_review.py`, 1 on `tests/fixtures.py`)
**Sensor outcome**: 51 of 60 killed, 9 survived - ❌ (4 survivors break behavior an Acceptance Criterion states; 5 are unproven behavior)

**Unproven behavior** (survivors that do not fail verification; all five are the ones D-adopt-sdd-ideas.34 accepted):

- A11, `validate_scenarios.py:154`: `--all` ignores `--no-missing`. Input: fixture `two-features` (beta has no test), `--all --no-missing`. Real: exit 0. Mutant: "Scenario BETA-01.S1 of feature beta has no test proving it", exit 1. No criterion.
- A14, `validate_scenarios.py:197`: `--all` with a feature name is no longer a usage error. Input: fixture `base`, `--all demo`. Real: exit 2, "--all checks every feature: it takes no feature and no --only". Mutant: exit 0. No criterion.
- P8, `validate_scenarios.py:139`: a test that claims an `inspect` Scenario is reported as claiming a retired one. Input: fixture `base` plus a test carrying the text of `inspect` Scenario DEMO-01.S1, run on `demo`. Real: exit 0. Mutant: "Scenario DEMO-01.S1 is retired", exit 1. No criterion.
- A10, `validate_scenarios.py:154`: under `--all` a drifted Scenario is reported twice. Input: `two-features` + `two-features-beta-drifted`, `--all`. Real: 1 error (drifted). Mutant: 2 errors (drifted, and "has no test proving it"). Exit 1 in both.
- S5, `validate_state.py:118`: the Verifier line is required only on a PASS report. Input: `state-no-verifier-line` with its verdict changed to FAIL. Real: 2 errors (verdict, and "lacks the line"). Mutant: 1 error (verdict). Exit 1 in both. **Note for the human**: read word for word, VERI-01 covers this input, because the report lacks the line and the message naming it is gone. It is listed here and not as a gap because D-adopt-sdd-ideas.34 names the five round 4 survivors, this one included, as accepted. The Scenario proposed for ranked gap 1 does not kill it.

---

## Interactive UAT Results

Not performed: the feature has no user-facing interface.

---

## Code Quality

| Principle | Status |
| --------- | ------ |
| Minimum code | ✅ |
| Surgical changes | ✅ |
| No scope creep | ✅ |
| Matches patterns | ✅ |
| Spec-anchored outcome check (asserted values match spec) | ✅ |
| Every `test` Scenario has its test; no test exists without a Scenario | ✅ (52 tests, 52 claimed `test` Scenarios across the three features) |
| Every test proves exactly one Scenario - no Unclaimed Tests touched | ✅ (`--since 3fba5a9` reports none) |
| Behavior Tests, not Implementation-Coupled | ✅ |
| Repo Standards + Smell Baseline: `.specs/decisions/adopt-sdd-ideas.md` | ✅ |

By the first question of `standards.md` section 3 ("would the test still pass under a plausible wrong implementation?"), the tests for VERI-01, TOOLS-01, XSPEC-02 and INTEROP-01 pass under the wrong implementations S6, R10, X1 and X2. Those are the ranked gaps.

---

## Edge Cases

The Spec has no `## Edge Cases` section.

---

## Gate Check

- **Gate command**: `python3 -m unittest discover -s tests`
- **Outcome**: 52 passed, 0 failed, 0 skipped
- **Test count before feature**: 34 (test functions in `tests/` at `3fba5a9`)
- **Test count after feature**: 52
- **Delta**: +18, one per `test` Scenario of this feature
- `validate_scenarios.py --all --root .`: exit 0, 0 errors, 52 `test` Scenarios, 52 proven
- `validate_scenarios.py integrate-skills --root .`: exit 0, 83 Scenarios, 83 proven
- `validate_scenarios.py prevent-overengineering --root .`: exit 0, 95 Scenarios, 95 proven
- `validate_spec.py adopt-sdd-ideas --root .`: exit 0, 0 errors, 0 warnings
- `validate_tasks.py adopt-sdd-ideas --root .`: exit 0, 0 errors, 22 warnings
- `bash -n install.sh` and `node --check render-adapters.js`: exit 0

---

## Defects outside every Scenario

### 1. An unresolvable `--since` ref is accepted in silence and switches the Unclaimed-Test check off (rounds 2 to 4) - still open

- **Reproduction**: `python3 skills/spec-driven/scripts/validate_scenarios.py --all --since nope --root .` on this repository exits 0 and prints no message about the ref.
- **Where**: `skills/spec-driven/scripts/scenarios_lib.py:315` - `changed_lines` ignores the return code of `git diff`. The line is older than this Change, so it is not a regression.

### 2. A drifted test hides a missing test of another feature that uses the same Scenario ID (round 4) - still open

- **Reproduction**: fixture `same-id-alpha-tested` with alpha's test text changed ("Then it lists three reviews"), `--all`. The run prints only the drift error for alpha's test and does not say that beta's REV-01.S1 has no test.
- **Where**: `validate_scenarios.py:148` builds `unmatched` from Scenario IDs alone, and `:154` and `:175` skip the missing-test error for any Scenario whose ID is in it, whichever feature owns it.
- **Effect**: small. The run still exits 1, and the missing test is reported once the drift is repaired.

### 3. The lessons reference still calls every surviving mutant a weak test (new) - open

- **Where**: `skills/spec-driven/references/lessons.md:38` - "A discrimination-sensor mutant survived (weak test)", and `validate.md:218` asks for one lesson "for each surviving mutant". Since D-adopt-sdd-ideas.34 a survivor on behavior no criterion states is not a weak test. Neither line says what a survivor becomes, so SENSOR-01.S1 is not contradicted; the wording lags the rule.

### 4. Two descriptions lagged behind the code (rounds 2 and 3) - closed

- `validate_scenarios.py:38-40` and `validate.md:37` name `retired` and say such a Scenario needs no proof.

### 5. The fix Ticket for round 2 was named after round 1 (round 3) - closed

- `.specs/features/adopt-sdd-ideas/tasks.md:94` reads `### K9: Fix Verifier round 2`.

### 6. The three defects round 1 listed - closed

- Ticket K8 repaired them: `run` makes no comparison with a base commit (`validate_scenarios.py:113`, `:149-157`), DRIFT-02.S1 to .S3 are retired, and a fully retired criterion keeps its text (`specify.md:207`).

---

## Fix Plans

**Fix Ticket for this round**: not written by the Verifier. This was a fifth round, past the 3-round bound of `validate.md` section 8, so the gaps go to the user, who decides whether a further fix Ticket is written (`K12: Fix Verifier round 5` · Blocked by: K11 · Covers: VERI-01, TOOLS-01, XSPEC-02 and INTEROP-01).

### Fix 1: a report with another Verifier line (ranked gap 1)

- **Root cause**: VERI-01's Scenarios cover a report with no Verifier line and a report with the right one, not a report with a different one.
- **Fix task**: one Scenario under VERI-01 and its test, as ranked gap 1 describes. No production code changes.
- **Priority**: Major

### Fix 2: the SonarQube tools (ranked gap 2)

- **Root cause**: TOOLS-01.S1's Then steps leave out the SonarQube clause of the criterion.
- **Fix task**: extend TOOLS-01.S1 or add a Scenario, and assert it, as ranked gap 2 describes. No production code changes.
- **Priority**: Major

### Fix 3: a retired claim under `--all` (ranked gap 3)

- **Root cause**: XSPEC-02 has one Scenario, for a single-feature run.
- **Fix task**: one Scenario under XSPEC-02 and its test with `--all`. No production code changes.
- **Priority**: Major

### Fix 4: every steering file (ranked gap 4)

- **Root cause**: the fixture holds one steering file.
- **Fix task**: a second steering file in the fixture, named in INTEROP-01.S1 and its test. No production code changes.
- **Priority**: Minor

For each of the four, the human may instead narrow the criterion's sentence to what its Scenarios state; the survivor then falls under "Unproven behavior".

---

## Requirement Traceability Update

No status changes: all 30 requirements stay Verified by their Scenarios. The gaps are behavior a criterion states beyond its Scenarios, not unmet Then steps.

---

## Summary

**Overall**: ❌ Not Ready

**Spec-anchored check**: 37/37 live Scenarios matched the Spec outcome; 0 spec-precision gaps
**Sensor**: 51/60 mutations killed, 9 survived: 4 on behavior a criterion states, 5 unproven behavior accepted by D-adopt-sdd-ideas.34
**Gate**: 52 passed, 0 failed

**What works**: the three round 4 gaps are closed (A8, A15 and S4 are killed by DRIFT-01.S4 and VERI-01.S2); the sensor rule of SENSOR-01 is stated consistently in `validate.md`, `sub-agents.md` and `SKILL.md`; the 19 prompt and documentation Scenarios are stated in their files, with no stale wording left; both validators and the cross-feature check exit 0.

**Issues found**: ranked gaps 1 to 4. Each is closed by one Scenario and its test, or by narrowing the criterion's sentence; no production code is wrong.

**Next steps**: the orchestrator escalates to the user. No lesson was recorded by this run: the Verifier's write limit for this round was this report only, so distilling the survivors is left to the orchestrator.
