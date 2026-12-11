# adopt-sdd-ideas Validation

**Date**: 2026-12-11
**Spec**: `.specs/features/adopt-sdd-ideas/spec.md`
**Diff range**: `3fba5a9..6158785` (54 commits on branch `feat/integrate-open-spec`: Tasks T1 to T38, and fix Ticket K12 with T39 `e15682e`, T40 `f910530`, T41 `87b73c5` and T42 `6158785`, plus the planning, report and lessons commits between them)
**Verifier**: independent sub-agent (author ≠ verifier)
**Result**: ✅ PASS

This is round 6, after fix Ticket K12 (T39 to T42). Everything below was re-derived in this round from the Spec, the final files and fresh runs.

- **Round 1** matched all 34 Scenarios of that time, killed 27 of 27 mutants and listed three defects outside every Scenario; Change Review CR1 turned them into Findings, which Ticket K8 repaired.
- **Round 2** matched all 32 live Scenarios of that time and found two gaps: a surviving mutant (`--all` demanding a test for a `retired` Scenario) and a stale rule in `agents/spec-reviewer.md`. Ticket K9 repaired both.
- **Round 3** matched all 33 live Scenarios of that time and found one surviving mutant: under `--all`, a test of any feature with the same Scenario ID counted as proof. Ticket K10 repaired it.
- **Round 4** matched all 34 live Scenarios of that time and found 8 survivors among 54 mutants: three on behavior a criterion states (DRIFT-01 twice, VERI-01) and five on behavior no criterion states. Ticket K11 repaired the three, and D-adopt-sdd-ideas.34 accepted the five as unproven.
- **Round 5** matched all 37 live Scenarios of that time and found 4 survivors among 60 mutants on behavior a criterion's SHALL sentence stated beyond its Scenarios (VERI-01, TOOLS-01, XSPEC-02, INTEROP-01). Ticket K12 repaired the four.

Round 6: all 39 live Scenarios match their Spec outcome, every gate exits 0, the four round 5 gaps are killed, and the sensor's three mutants are killed.

---

## Task Completion

| Task | Status | Notes |
| ---- | ------ | ----- |
| T1 to T38 | ✅ Done | Tickets K1 to K11 |
| T39 | ✅ Done | Ticket K12: `e15682e`, Scenario VERI-01.S3, its fixture and its test |
| T40 | ✅ Done | Ticket K12: `f910530`, Scenario XSPEC-02.S2 and its test |
| T41 | ✅ Done | Ticket K12: `87b73c5`, the exact denied-tools assertion of TOOLS-01.S1 |
| T42 | ✅ Done | Ticket K12: `6158785`, INTEROP-01.S1 rewritten with two steering files, its fixture and its test |

`tasks.md` has no unchecked box and its `**Status**` is `Done` (`tasks.md:16`). Ticket K12 lists T39 to T42 (`tasks.md:112-116`). `git diff --stat 88a3901..HEAD` shows that K12 changed only tests, fixtures and planning files; no production code changed since round 5.

---

## Scenario-Anchored Check

One row per live Scenario, `test` and `inspect` alike: 20 by tests, 19 by inspection. The 3 retired Scenarios have no row. Test line numbers are those of the assertions.

| Scenario | Spec-defined outcome (Then) | `file:line` + assertion | Result |
| -------- | --------------------------- | ----------------------- | ------ |
| XSPEC-01.S1 | exit 0 | `tests/test_validate_scenarios.py:89` - `assertEqual(code, 0, out)` after `validate(self, "base", "retired-no-test")` at `:88`, run on `demo`; the fixture spec has DEMO-01.S1 `test` with its test (`tests/fixtures/retired-no-test/.specs/features/demo/spec.md:34`) and DEMO-02.S1 `**Proof**: retired` with none (`:45`) | ✅ PASS |
| XSPEC-01.S2 | exit 0 under `--all` | `tests/test_validate_scenarios.py:99` - `assertEqual(code, 0, out)` after `validate(self, "base", "retired-no-test", args=("--all",))` at `:98` | ✅ PASS |
| XSPEC-02.S1 | non-zero exit; output names the test and the Scenario ID as retired | `tests/test_validate_scenarios.py:110` - `assertNotEqual(code, 0, out)`; `:111` - `assertRegex(out, r"ERROR .*test_rows_are_exported_as_csv: Scenario DEMO-02\.S1 is retired")`; the fixture test carries the retired Scenario's text (`tests/fixtures/retired-claimed/tests/test_demo.py.txt:14-20`) | ✅ PASS |
| XSPEC-02.S2 | non-zero exit under `--all`; output names the test and the Scenario ID as retired | `tests/test_validate_scenarios.py:122` - `assertNotEqual(code, 0, out)`; `:123` - `assertRegex(out, r"ERROR .*test_rows_are_exported_as_csv: Scenario DEMO-02\.S1 is retired")`, after `validate(self, "base", "retired-no-test", "retired-claimed", args=("--all",))` at `:121` | ✅ PASS |
| XSPEC-04.S1 | both templates offer `## Changes to Earlier Specs` with ID, new text or retired, and reason columns; the text says a fully retired criterion keeps its text | `skills/spec-driven/references/specify.md:299-306` (Small) and `:492-499` (Medium and above) each hold the section with the header `ID`, `New text or retired`, `Reason`; `:207` says "A criterion whose Scenarios are all retired keeps its text and gets no row", so both Then steps are stated | ✅ PASS |
| XSPEC-05.S1 | one Task per changed earlier spec; its single commit holds the spec rewrite, the Changed line and the test updates or removals | `skills/spec-driven/references/tasks.md:149` - "write one Task for each earlier spec its rows name ... Its single commit holds the spec rewrite, its `Changed` line and the test updates or removals"; `skills/spec-driven/references/implement.md:120-126` - step 4c lists the same three parts and says "The Task's single commit holds all three" | ✅ PASS |
| XSPEC-06.S1 | inspect Scenario retired and restated, never rewritten in place; a retired Scenario returns only through a later row; rules apply to legacy plans; foreign plans never changed this way | `skills/spec-driven/references/specify.md:213` - "retired and restated as a Scenario of this feature, never rewritten in place"; `:214` - "returns only through a later feature's row"; `:215` - a legacy plan "is covered by the same rules"; `:216` - a foreign plan "is never changed this way"; each Then step has its own sentence | ✅ PASS |
| XSPEC-07.S1 | the reviewer checks each row against the earlier spec and the tests that claim the ID | `agents/spec-reviewer.md:49` - under Verification (`:44`): "check each row against the earlier spec and the tests that claim the ID", followed by how to find those tests, so the Then step is stated in the dimension the When names | ✅ PASS |
| DRIFT-01.S1 | non-zero exit; output names feature beta and its Scenario ID as missing a test | `tests/test_validate_scenarios.py:180` - `assertNotEqual(code, 0, out)`; `:181` - `assertRegex(out, r"ERROR Scenario BETA-01\.S1 of feature beta has no test proving it")`, after `os.remove` of beta's test at `:178` and a `--all` run at `:179` | ✅ PASS |
| DRIFT-01.S2 | exit 0 | `tests/test_validate_scenarios.py:191` - `assertEqual(code, 0, out)` with `--all` on `base` + `proof-missing-row`: the only Scenario is `inspect` (`tests/fixtures/base/.specs/features/demo/spec.md:55`) and the report's table has no Scenario-Anchored row for it | ✅ PASS |
| DRIFT-01.S3 | non-zero exit; output names beta's Scenario ID as drifted | `tests/test_validate_scenarios.py:203` - `assertNotEqual(code, 0, out)`; `:204` - `assertRegex(out, r"ERROR .*Scenario BETA-01\.S1 text drifted from the spec\n +spec \(beta\):")`, on `two-features` + `two-features-beta-drifted` ("count 4" in the test, `tests/fixtures/two-features-beta-drifted/tests/test_beta.py.txt:11`, against "count 3" in the spec, `tests/fixtures/two-features/.specs/features/beta/spec.md:31`) | ✅ PASS |
| DRIFT-01.S4 | non-zero exit; output names the first Scenario of that feature as having no test proving it | `tests/test_validate_scenarios.py:215` - `assertNotEqual(code, 0, out)`; `:216` - `assertRegex(out, r"ERROR Scenario GAMMA-01\.S1 of feature gamma has no test proving it")`; the fixture has two `test` Scenarios (`tests/fixtures/one-feature-two-scenarios/.specs/features/gamma/spec.md:34`, `:45`) and a test for the second only (`tests/fixtures/one-feature-two-scenarios/tests/test_gamma.py.txt:8`) | ✅ PASS |
| DRIFT-03.S1 | the Verifier runs `validate_scenarios.py --all`; each failure becomes a fix Task in the feature's fix Ticket | `skills/spec-driven/references/validate.md:57` - "Then run the cross-feature check: `... validate_scenarios.py --all`"; `:59` - "Each error is a gap ... it becomes a fix Task in this feature's fix Ticket for the round"; `skills/spec-driven/references/sub-agents.md:101` - "It then runs `validate_scenarios.py --all` ... each failure is a gap that becomes a fix Task in the feature's fix Ticket"; both files the Given names state both Then steps | ✅ PASS |
| DRIFT-04.S1 | exit 0 | `tests/test_validate_scenarios.py:137` - `assertEqual(code, 0, out)` on `same-id-alpha-tested` + `same-id-beta-tested`, run on `beta` (`:136`); both specs define REV-01.S1 with different text (`tests/fixtures/same-id-alpha-tested/.specs/features/alpha/spec.md:28`, `.../beta/spec.md:28`) and each test carries its own | ✅ PASS |
| DRIFT-04.S2 | non-zero exit; output names REV-01.S1 as having no test proving it | `tests/test_validate_scenarios.py:149` - `assertNotEqual(code, 0, out)`; `:150` - `assertRegex(out, r"ERROR Scenario REV-01\.S1 has no test proving it")`, on `same-id-alpha-tested` alone, run on `beta` | ✅ PASS |
| DRIFT-04.S3 | non-zero exit under `--all`; output names REV-01.S1 of feature beta as having no test proving it | `tests/test_validate_scenarios.py:162` - `assertNotEqual(code, 0, out)`; `:163` - `assertRegex(out, r"ERROR Scenario REV-01\.S1 of feature beta has no test proving it")`, after `validate(self, "same-id-alpha-tested", args=("--all",))` at `:161` | ✅ PASS |
| VERI-01.S1 | non-zero exit; output names the missing `**Verifier**: independent sub-agent` line | `tests/test_validate_state.py:20` - `assertNotEqual(code, 0, out)`; `:21` - `assertRegex(out, r"ERROR demo: .*lacks the line '\*\*Verifier\*\*: independent sub-agent'")`; `:22` - `assertIn("validate_state: 1 error(s)", out)`, on fixture `state-no-verifier-line` | ✅ PASS |
| VERI-01.S2 | exit 0 | `tests/test_validate_state.py:33` - `assertEqual(code, 0, out)` after `build_repo(self, "base", "state-verifier-line")` at `:31` | ✅ PASS |
| VERI-01.S3 | non-zero exit; output names the missing `**Verifier**: independent sub-agent` line | `tests/test_validate_state.py:45` - `assertNotEqual(code, 0, out)`; `:46` - `assertRegex(out, r"ERROR demo: .*lacks the line '\*\*Verifier\*\*: independent sub-agent'")`; the fixture report holds the line "**Verifier**: the agent that wrote the code" (`tests/fixtures/state-other-verifier-line/.specs/features/demo/validation.md:6`), a PASS verdict (`:8`) and `file:line` evidence (`:14`), as the Given says | ✅ PASS |
| VERI-02.S1 | no same-agent or fresh-eyes fallback; Execute stops and the feature stays not done | `skills/spec-driven/SKILL.md:161` - "If none can be started for it, Execute stops, says that independent verification cannot run, and leaves the feature not done"; `skills/spec-driven/references/sub-agents.md:124` - "the agent that wrote the code never verifies it ... the feature stays not done"; `skills/spec-driven/references/validate.md:18` - the same, and "never works through this checklist in the Verifier's place"; a search of the three files for `fresh-eyes`, `fresh eyes`, `same-agent`, `same agent`, `self-verif` and `fallback` finds only the sensor's file-copy fallback (`validate.md:102`) | ✅ PASS |
| SENSOR-01.S1 | a survivor on behavior a criterion states is a gap and becomes a fix Task; a survivor on behavior no criterion states is listed in `validation.md` as unproven behavior and does not fail verification | `skills/spec-driven/references/validate.md:114` - "Behavior an Acceptance Criterion of the Spec states ... Report it as a gap; it becomes a fix task in the round's fix Ticket"; `:115` - "Behavior no criterion states: list it in `validation.md` as unproven behavior ... It is not a gap and does not fail verification"; `:126` repeats both halves in the report rule | ✅ PASS |
| TOOLS-01.S1 | rendered frontmatter excludes Edit, NotebookEdit and the sub-agent tool; names none of Read, Grep, Glob, Bash, Write as disallowed | `tests/test_install.py:154` - `assertEqual(len(disallowed), 1, lines)`; `:156` - `assertEqual(tools, ["Edit", "NotebookEdit", "Agent"], name)`, for both reviewers after a real `install.sh` run into a sandbox directory (`:148-150`); the exact list holds the three excluded tools and therefore none of the five kept ones | ✅ PASS |
| TOOLS-02.S1 | each opencode reviewer holds a permissions rule denying `subagent`; neither denies `edit` | `tests/test_install.py:172` - `assertIn({"action": "subagent", "resource": "*", "effect": "deny"}, rules, name)`; `:173` - `assertNotIn("edit", [rule.get("action") for rule in rules if rule.get("effect") == "deny"], name)`; both reviewers | ✅ PASS |
| SUMM-01.S1 | a Spec Review report opens with both summary sections, two to five sentences each, before the dimension table | `agents/spec-reviewer.md:115` - "Open it with the two summary sections that file describes ... before the dimension table"; `skills/spec-driven/references/finding-format.md:14` and `:18` - the layout puts both sections above `## Dimensions` (`:25`); `:82` - "of two to five sentences each ... after the header lines and before the dimension table" | ✅ PASS |
| SUMM-02.S1 | a Change Review report opens with "What this Change does" before the dimension table | `agents/change-reviewer.md:87` - "Open it with the summary section that file describes, \"What this Change does\", before the dimension table"; `skills/spec-driven/references/finding-format.md:23` and `:82` - one section `## What this Change does` in the same place | ✅ PASS |
| SUMM-03.S1 | a summary the human calls wrong is recorded as a Finding that the plan can be misread, with a Disposition | `skills/spec-driven/references/review.md:29` - "the reviewer misread the plan, so the plan can be misread. Record that as a Finding ... It gets a Disposition like any other Finding", in the steps after a reviewer returns (`:25`) | ✅ PASS |
| UNCH-01.S1 | both templates offer an optional `## Unchanged Behavior` section with SHALL CONTINUE TO criteria carrying IDs, Scenarios and proof types, written only when the grill settled such a behavior | `skills/spec-driven/references/specify.md:284-297` (Small) and `:475-488` (Medium and above) - each has the section, the note "[Optional. Write this section only when the grill settled a behavior ...]", a `SHALL CONTINUE TO` criterion with an ID, a Scenario and a `**Proof**` line | ✅ PASS |
| UNCH-02.S1 | non-zero exit; output names the criterion's ID | `tests/test_validate_spec.py:104` - `assertNotEqual(code, 0, out)`; `:105` - `assertRegex(out, r"ERROR .*DEMO-02 has no Scenario")`; the fixture is a Small spec whose section holds one criterion and no Scenario (`tests/fixtures/spec-unchanged-no-scenario/.specs/features/demo/spec.md:36-38`) | ✅ PASS |
| UNCH-03.S1 | the hand-off lists the repro, the root cause, the seam and the behaviors the fix could break, each with a concrete case; each becomes a grill question, never a criterion by default | `skills/diagnosing-bugs/SKILL.md:152-155` - the four inputs; `:155` - "Give each one with a concrete case: the caller or input, and what it produces today"; `:168` - "becomes a grill question in Specify, never a criterion by default" | ✅ PASS |
| PBT-01.S1 | both files allow a property-based test as a `test` proof under the four conditions | `skills/spec-driven/references/standards.md:75-80` - allowed for a Given that ranges over many inputs, with the four numbered conditions (one Scenario, fixed seed, Scenario text in the docstring, the project's own library); `skills/tdd/SKILL.md:41` - the same four conditions in one sentence | ✅ PASS |
| INTEROP-01.S1 | the Review context lists all three files as Repo Standard sources | `tests/test_prep_review.py:258` - ``assertRegex(out, r"(?m)^- Repo Standard sources: `\.kiro/steering/product\.md`, `\.kiro/steering/tech\.md`, `openspec/config\.yaml`$")``, after a Spec Review preparation of native feature `demo` (`:256`); fixture `standards-kiro-openspec` holds the two steering files and the config | ✅ PASS |
| INTEROP-02.S1 | the Review context lists `openspec/specs/auth/spec.md` as the current spec for auth | `tests/test_prep_review.py:273` - ``assertRegex(out, r"(?m)^- Current spec for `auth`: `openspec/specs/auth/spec\.md`$")`` | ✅ PASS |
| INTEROP-02.S2 | the Review context names otp as a new capability with no current spec | `tests/test_prep_review.py:285` - ``assertRegex(out, r"(?m)^- New capability `otp`: no current spec$")`` | ✅ PASS |
| INTEROP-03.S1 | section 1 lists `.kiro/steering/` and `openspec/config.yaml` among the Repo Standard sources | `skills/spec-driven/references/standards.md:14` - "Rule files of other planning tools: `.kiro/steering/` ... and `openspec/config.yaml`", an item of the "Look in" list of section 1 (`:9-17`) | ✅ PASS |
| REQS-01.S1 | the gate runs the two checks defined once in the file; a surprising behavior is a question naming the concrete case, never a criterion by default | `skills/spec-driven/references/specify.md:32-37` - the list is defined once ("They are defined here once"); `:232` - gate check 4 runs "the two checks defined in \"Requirement-Set Checks\" above" and says "one question that names the concrete case ... never added as a criterion by default" | ✅ PASS |
| REQS-02.S1 | the reviewer runs the checks from `specify.md`; a conflict is a Finding naming the criterion IDs; a surprising behavior is a Thought Partnership Finding naming the concrete case | `agents/spec-reviewer.md:56` - under Verification: "run the two requirement-set checks that `SD/references/specify.md` defines ... a Finding that names both criterion IDs ... a Thought Partnership Finding that names the concrete case" | ✅ PASS |
| CONTEST-01.S1 | a disagreement without evidence the reviewer could have read is not offered as an argument | `skills/spec-driven/references/review.md:33` - "A disagreement you cannot back that way is not offered as an argument", in the grill step (`:30`) | ✅ PASS |
| CONTEST-02.S1 | the ESCALATE marker is described; the Grill notes line records contest or escalation | `skills/spec-driven/references/review.md:34` - "mark it `ESCALATE: <what only the human knows>` and put it to the human as a question, without arguing either side"; `:35` - the `**Grill notes**:` line "records which of the two it was: `contest` ... or `escalation`" | ✅ PASS |
| DOC-02.S1 | the README describes retired Scenarios, the `--all` check, the independent-only Verifier and the tool-limited reviewers | `README.md:148-154` - a retired Scenario needs no test and no row; `:136-141` - `validate_scenarios.py --all`, an error "whenever the break happened"; `:126-131` - always a separate sub-agent, Execute stops otherwise; `:156-161` - `disallowedTools: Edit, NotebookEdit, Agent` and the opencode `subagent` denial; all four sit in the section "Spec-driven workflow and reviews" (`:65`) | ✅ PASS |

No spec-precision gap: every `test` Scenario names an exit status or an output, and its test asserts that value. By the test rule of `standards.md` section 3, each test runs the real script or the real `install.sh` in a throwaway directory and asserts exit status and output; none fakes code its Scenario includes, and none asserts on internals.

`validate_scenarios.py adopt-sdd-ideas --root . --since 3fba5a9` (run after this table was written): 0 errors, exit 0

`validate_scenarios.py --all --root .` (every feature's `test` Scenarios): 0 errors, exit 0 - "54 test Scenario(s) in every feature; 54 proven"

`validate_state.py adopt-sdd-ideas --root .` (run after this report was written): exit 0

**Status**: ✅ All Scenarios proven

### Retired Scenarios

DRIFT-02.S1, .S2 and .S3 carry `**Proof**: retired` and a `**Changed**` line (`spec.md:293-295`, `:305-307`, `:317-319`). `grep -rn "DRIFT-02" tests/` returns nothing, so no test claims any of them.

### Round 5 gaps, re-injected

Each mutant was applied alone in the scratch worktree and the full suite was run (54 tests). These four are separate from the sensor.

| Mutant | Mutation | Now |
| ------ | -------- | --- |
| S6 | `skills/spec-driven/scripts/validate_state.py:118`, `startswith(VERIFIER_LINE)` → `startswith("**Verifier**:")` | ✅ Killed by `test_report_with_a_different_verifier_line` (`tests/test_validate_state.py:45`) |
| R10 | `render-adapters.js:31`, the Claude Code limit also disallows `mcp__sonarqube__search_sonar_issues_in_projects` | ✅ Killed by `test_rendered_claude_code_reviewers_are_tool_limited` (`tests/test_install.py:156`) |
| X1 | `skills/spec-driven/scripts/validate_scenarios.py:139`, `== "retired"` → `== "retired" and not all_features` | ✅ Killed by `test_test_still_claims_a_retired_scenario_under_all` (`tests/test_validate_scenarios.py:122`) |
| X2 | `skills/spec-driven/scripts/prep_review.py:165`, the files of each standards glob cut to the first (`[...][:1]`) | ✅ Killed by `test_kiro_steering_and_openspec_config_are_standards` (`tests/test_prep_review.py:258`) |

---

## Discrimination Sensor

**Tier chosen**: lightweight, the default row of `validate.md` section 5 (1 to 3 targeted mutations on the highest-risk new code). The P0 row names payment, auth and data integrity; this feature changes a planning skill's validators, prompts and an installer, so it is not on such a path. Three mutations were injected, one per behavior of the Core (`scenarios_lib.py`, `validate_scenarios.py`, `validate_state.py`).

Scratch: a temporary worktree outside the repository (`git worktree add --detach <scratchpad>/wt HEAD`). Each mutation was applied alone, the full suite (`python3 -m unittest discover -s tests`, 54 tests) was run in the scratch, and the file was restored before the next. The worktree was removed with `git worktree remove --force`. `git status --porcelain` of the real tree was empty before the sensor and empty after it.

| Mutation | File:line | Description | Killed? |
| -------- | --------- | ----------- | ------- |
| M1 | `skills/spec-driven/scripts/validate_scenarios.py:130` | A test's text is compared only with the first feature that defines the Scenario ID (`index[sid]` → `index[sid][:1]`), which breaks DRIFT-04 | ✅ Killed by `test_second_features_own_test_is_not_reported_as_drifted` (DRIFT-04.S1) |
| M2 | `skills/spec-driven/scripts/scenarios_lib.py:126` | `parse_spec` reads a `retired` proof line as `inspect`, which breaks XSPEC-01 and XSPEC-02 | ✅ Killed by 3 tests (XSPEC-01.S1, XSPEC-02.S1, XSPEC-02.S2) |
| M3 | `skills/spec-driven/scripts/validate_state.py:118` | Any line that holds the word "Verifier" satisfies the gate (`ln.strip().startswith(VERIFIER_LINE)` → `"Verifier" in ln`), which breaks VERI-01 | ✅ Killed by `test_report_with_a_different_verifier_line` (VERI-01.S3) |

**Sensor depth**: lightweight
**Sensor outcome**: 3/3 killed - ✅ (no survivor)

**Unproven behavior** (survivors on behavior no criterion states; they do not fail verification). No new survivor this round. The five below are the ones D-adopt-sdd-ideas.34 accepted, carried forward from the round 5 report. They were not re-injected in this round, because the tier allows three mutations; no production file changed since round 5 (`git diff --stat 88a3901..HEAD`), so the round 5 measurements stand.

- A11, `validate_scenarios.py:154`: `--all` ignores `--no-missing`. Input: fixture `two-features` (beta has no test), `--all --no-missing`. Real: exit 0. Mutant: "Scenario BETA-01.S1 of feature beta has no test proving it", exit 1. No criterion.
- A14, `validate_scenarios.py:197`: `--all` with a feature name is no longer a usage error. Input: fixture `base`, `--all demo`. Real: exit 2, "--all checks every feature: it takes no feature and no --only". Mutant: exit 0. No criterion.
- P8, `validate_scenarios.py:139`: a test that claims an `inspect` Scenario is reported as claiming a retired one. Input: fixture `base` plus a test carrying the text of `inspect` Scenario DEMO-01.S1, run on `demo`. Real: exit 0. Mutant: "Scenario DEMO-01.S1 is retired", exit 1. No criterion.
- A10, `validate_scenarios.py:154`: under `--all` a drifted Scenario is reported twice. Input: `two-features` + `two-features-beta-drifted`, `--all`. Real: 1 error (drifted). Mutant: 2 errors (drifted, and "has no test proving it"). Exit 1 in both.
- S5, `validate_state.py:118`: the Verifier line is required only on a PASS report. Input: `state-no-verifier-line` with its verdict changed to a negative one. Real: 2 errors (verdict, and "lacks the line"). Mutant: 1 error (verdict). Exit 1 in both. Read word for word, VERI-01 covers this input; it is listed here because D-adopt-sdd-ideas.34 names the five round 4 survivors, this one included, as accepted.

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
| Every `test` Scenario has its test; no test exists without a Scenario | ✅ (54 tests, 54 claimed `test` Scenarios across the three features) |
| Every test proves exactly one Scenario - no Unclaimed Tests touched | ✅ (`--since 3fba5a9` reports none) |
| Behavior Tests, not Implementation-Coupled | ✅ |
| Repo Standards + Smell Baseline: `.specs/decisions/adopt-sdd-ideas.md` | ✅ |

---

## Edge Cases

The Spec has no `## Edge Cases` section.

---

## Gate Check

- **Gate command**: `python3 -m unittest discover -s tests`
- **Outcome**: 54 passed, 0 failed, 0 skipped
- **Test count before feature**: 34 (test functions in `tests/` at `3fba5a9`)
- **Test count after feature**: 54
- **Delta**: +20, one per `test` Scenario of this feature
- `validate_scenarios.py --all --root .`: exit 0, 0 errors, 54 `test` Scenarios, 54 proven
- `validate_scenarios.py integrate-skills --root .`: exit 0, 83 Scenarios, 83 proven
- `validate_scenarios.py prevent-overengineering --root .`: exit 0, 95 Scenarios, 95 proven
- `validate_spec.py adopt-sdd-ideas --root .`: exit 0, 0 errors, 0 warnings
- `validate_tasks.py adopt-sdd-ideas --root .`: exit 0, 0 errors, 22 warnings

---

## Defects outside every Scenario

None of these makes the verdict negative: no Scenario or criterion of this Spec states the behavior.

### 1. An unresolvable `--since` ref is accepted in silence and switches the Unclaimed-Test check off (rounds 2 to 5) - still open

- **Reproduction** (run in this round): `python3 skills/spec-driven/scripts/validate_scenarios.py --all --since nope --root .` exits 0 and prints no message about the ref.
- **Where**: `skills/spec-driven/scripts/scenarios_lib.py:315` - `changed_lines` ignores the return code of `git diff`. The line is older than this Change, so it is not a regression.

### 2. A drifted test hides a missing test of another feature that uses the same Scenario ID (rounds 4 and 5) - still open

- **Reproduction** (run in this round): fixture `same-id-alpha-tested` with alpha's test text changed to "Then it lists three reviews", `--all`. The run prints only the drift error for alpha's test and does not say that beta's REV-01.S1 has no test.
- **Where**: `validate_scenarios.py:148` builds `unmatched` from Scenario IDs alone, and `:154` and `:175` skip the missing-test error for any Scenario whose ID is in it, whichever feature owns it.
- **Effect**: small. The run still exits 1, and the missing test is reported once the drift is repaired.

### 3. The lessons reference still calls every surviving mutant a weak test (round 5) - still open

- **Where**: `skills/spec-driven/references/lessons.md:38` - "A discrimination-sensor mutant survived (weak test)", and `validate.md:218` asks for one lesson "for each surviving mutant". Since D-adopt-sdd-ideas.34 a survivor on behavior no criterion states is not a weak test. Neither line says what a survivor becomes, so SENSOR-01.S1 is not contradicted; the wording lags the rule.

### 4. Two descriptions lagged behind the code (rounds 2 and 3) - closed

- `validate.md:37` names `retired` and says such a Scenario needs no proof and no row; `scenarios_lib.py:21-24` says the same of the parser.

### 5. The fix Ticket for round 2 was named after round 1 (round 3) - closed

- `.specs/features/adopt-sdd-ideas/tasks.md:94` reads `### K9: Fix Verifier round 2`, and the later fix Tickets are named after their rounds too (`:100`, `:106`, `:112`).

### 6. The three defects round 1 listed - closed

- Ticket K8 repaired them: `run` makes no comparison with a base commit (`validate_scenarios.py:149-157`), DRIFT-02.S1 to .S3 are retired (`spec.md:293`, `:305`, `:317`), and a fully retired criterion keeps its text (`specify.md:207`).

---

## Fix Plans

None: no gap this round.

---

## Requirement Traceability Update

No status changes: all 30 requirements stay Verified (`spec.md:685-714`).

---

## Summary

**Overall**: ✅ Ready

**Spec-anchored check**: 39/39 live Scenarios matched the Spec outcome; 0 spec-precision gaps
**Sensor**: lightweight tier, 3/3 mutations killed; the four round 5 gaps are killed as well
**Gate**: 54 passed, 0 failed

**What works**: the four round 5 gaps are closed by VERI-01.S3, XSPEC-02.S2, the exact denied-tools assertion of TOOLS-01.S1 and the two steering files of INTEROP-01.S1; the 19 prompt and documentation Scenarios are stated in their files; both validators and the cross-feature check exit 0.

**Issues found**: none on behavior a Scenario or criterion states. Three defects outside every Scenario stay open (1 to 3 above), and five accepted survivors stay listed as unproven behavior.

**Next steps**: Execute ends. The human may run `/code-review`. No lesson was recorded by this run: the Verifier's write limit for this round was this report only, and the round produced no new survivor or gap.
