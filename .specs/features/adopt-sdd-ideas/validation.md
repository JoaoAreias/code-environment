# adopt-sdd-ideas Validation

**Date**: 2026-12-10
**Spec**: `.specs/features/adopt-sdd-ideas/spec.md`
**Diff range**: `3fba5a9..8b6f73a` (28 Task commits, T1 to T28, and 3 fix commits of Ticket K8: `a8513f2`, `69d1fbe`, `8b6f73a`; branch `feat/integrate-open-spec`)
**Verifier**: independent sub-agent (author ≠ verifier)
**Result**: ❌ FAIL

This is round 2, after fix Ticket K8 (T29 to T31). Round 1 passed all 34 Scenarios of that time and killed 27 of 27 mutants, and listed three defects outside every Scenario; Change Review CR1 then turned them into Findings CR1-F1 to CR1-F4, which K8 repairs.

All 32 live Scenarios match their Spec outcome and every gate exits 0. The verdict is negative for two reasons, both in the code and text the fix round touched:

1. One mutant survived the discrimination sensor: no test fails when `--all` starts demanding a test for a `retired` Scenario.
2. The fix for CR1-F4 is incomplete: `agents/spec-reviewer.md:51` still states the removed rule, and contradicts `specify.md:207` and D-adopt-sdd-ideas.17.

---

## Task Completion

| Task | Status | Notes |
| ---- | ------ | ----- |
| T1 to T28 | ✅ Done | 28 commits in `3fba5a9..d77f63f`, one per Task |
| T29 | ✅ Done | `a8513f2`; the base comparison is gone from `validate_scenarios.py` |
| T30 | ✅ Done | `69d1fbe`; `validate.md`, `sub-agents.md` and `README.md` describe `--all` without a base comparison |
| T31 | ⚠️ Partial | `8b6f73a` changed `specify.md:207` only; `agents/spec-reviewer.md:51` still holds the old rule (ranked gap 2) |

`tasks.md` has no unchecked box.

---

## Scenario-Anchored Check

One row per live Scenario, `test` and `inspect` alike: 14 by tests, 18 by inspection. The 3 retired Scenarios (DRIFT-02.S1, .S2, .S3) have no row. Test line numbers are those of the assertions. Paths that start with `references/` are under `skills/spec-driven/`.

| Scenario | Spec-defined outcome (Then) | `file:line` + assertion | Result |
| -------- | --------------------------- | ----------------------- | ------ |
| XSPEC-01.S1 | exit 0 | `tests/test_validate_scenarios.py:89` - `assertEqual(code, 0, out)` on fixtures `base` + `retired-no-test` (DEMO-01.S1 `test` with its test, DEMO-02.S1 `**Proof**: retired` with none) | ✅ PASS |
| XSPEC-02.S1 | non-zero exit; output names the test and the Scenario ID as retired | `tests/test_validate_scenarios.py:100` - `assertNotEqual(code, 0, out)`; `:101` - `assertRegex(out, r"ERROR .*test_rows_are_exported_as_csv: Scenario DEMO-02\.S1 is retired")` | ✅ PASS |
| XSPEC-04.S1 | both templates offer `## Changes to Earlier Specs` with ID, new text or retired, and reason columns; the text says a fully retired criterion keeps its text | `skills/spec-driven/references/specify.md:299-306` (Small template) and `:492-499` (Medium and above) hold the section with the header `ID`, `New text or retired`, `Reason`; `:207` says "A criterion whose Scenarios are all retired keeps its text and gets no row". Both Then steps are stated in the file the Given names. The contradiction in `agents/spec-reviewer.md:51` lies outside this Given and is ranked gap 2 | ✅ PASS |
| XSPEC-05.S1 | one Task per changed earlier spec; its single commit holds the spec rewrite, the Changed line and the test updates or removals | `skills/spec-driven/references/tasks.md:149` - "write one Task for each earlier spec its rows name ... Its single commit holds the spec rewrite, its `Changed` line and the test updates or removals"; `skills/spec-driven/references/implement.md:120-126` - step 4c lists the same three parts and says "The Task's single commit holds all three" | ✅ PASS |
| XSPEC-06.S1 | inspect Scenario retired and restated, never rewritten; a retired Scenario returns only through a later row; rules apply to legacy plans; foreign plans never changed | `skills/spec-driven/references/specify.md:213` - "retired and restated as a Scenario of this feature, never rewritten in place"; `:214` - "returns only through a later feature's row"; `:215` - a legacy plan "is covered by the same rules"; `:216` - a foreign plan "is never changed this way". Each of the four Then steps has its own sentence | ✅ PASS |
| XSPEC-07.S1 | the reviewer checks each row against the earlier spec and the tests that claim the ID | `agents/spec-reviewer.md:49` - under Verification: "check each row against the earlier spec and the tests that claim the ID", with how to find those tests. The Then step is stated. One of the soundness rules under it (`:51`) is stale: ranked gap 2 | ✅ PASS |
| DRIFT-01.S1 | non-zero exit; output names feature beta and its Scenario ID as missing a test | `tests/test_validate_scenarios.py:145` - `assertNotEqual(code, 0, out)`; `:146` - `assertRegex(out, r"ERROR Scenario BETA-01\.S1 of feature beta has no test proving it")`, after `os.remove` of beta's test at `:143` | ✅ PASS |
| DRIFT-01.S2 | exit 0 | `tests/test_validate_scenarios.py:156` - `assertEqual(code, 0, out)` with `--all` on `base` + `proof-missing-row` (only Scenario is `inspect`, `validation.md` has no row for it) | ✅ PASS |
| DRIFT-01.S3 | non-zero exit; output names beta's Scenario ID as drifted | `tests/test_validate_scenarios.py:168` - `assertNotEqual(code, 0, out)`; `:169` - `assertRegex(out, r"ERROR .*Scenario BETA-01\.S1 text drifted from the spec\n +spec \(beta\):")` on `two-features` + `two-features-beta-drifted` ("count 4" against the spec's "count 3") | ✅ PASS |
| DRIFT-03.S1 | the Verifier runs `validate_scenarios.py --all`; each failure becomes a fix Task in the feature's fix Ticket | `skills/spec-driven/references/validate.md:57` - "Then run the cross-feature check: `... validate_scenarios.py --all`"; `:59` - "Each error is a gap ... it becomes a fix Task in this feature's fix Ticket for the round"; `skills/spec-driven/references/sub-agents.md:101` - "It then runs `validate_scenarios.py --all` ... each failure is a gap that becomes a fix Task in the feature's fix Ticket". No file under `skills/`, `agents/` or `README.md` names a pre-existing warning or a base commit for `--all` (searched: `pre-existing`, `predate`, `base commit`, `--all`, `warning`) | ✅ PASS |
| DRIFT-04.S1 | exit 0 | `tests/test_validate_scenarios.py:115` - `assertEqual(code, 0, out)` on `same-id-alpha-tested` + `same-id-beta-tested`, run on `beta` | ✅ PASS |
| DRIFT-04.S2 | non-zero exit; output names REV-01.S1 as having no test proving it | `tests/test_validate_scenarios.py:127` - `assertNotEqual(code, 0, out)`; `:128` - `assertRegex(out, r"ERROR Scenario REV-01\.S1 has no test proving it")` | ✅ PASS |
| VERI-01.S1 | non-zero exit; output names the missing `**Verifier**: independent sub-agent` line | `tests/test_validate_state.py:20` - `assertNotEqual(code, 0, out)`; `:21` - `assertRegex(out, r"ERROR demo: .*lacks the line '\*\*Verifier\*\*: independent sub-agent'")`; `:22` - exactly 1 error, so the missing line is the only cause | ✅ PASS |
| VERI-02.S1 | no same-agent or fresh-eyes fallback; Execute stops and the feature stays not done | `skills/spec-driven/SKILL.md:161` - "If none can be started for it, Execute stops, says that independent verification cannot run, and leaves the feature not done"; `skills/spec-driven/references/sub-agents.md:124` - "the agent that wrote the code never verifies it ... the feature stays not done"; `skills/spec-driven/references/validate.md:18` - the same, and "never works through this checklist in the Verifier's place". A search of the three files for `fresh-eyes`, `same agent`, `fallback`, `inline` finds no Verifier fallback (the only `fallback` hits are the scratch-copy method of the sensor, `validate.md:102`) | ✅ PASS |
| TOOLS-01.S1 | rendered frontmatter excludes Edit, NotebookEdit and the sub-agent tool; names none of Read, Grep, Glob, Bash, Write as disallowed | `tests/test_install.py:154` - `assertEqual(len(disallowed), 1, lines)`; `:157` - `assertIn(tool, tools, name)` for `Edit`, `NotebookEdit`, `Agent`; `:159` - `assertNotIn(tool, tools, name)` for `Read`, `Grep`, `Glob`, `Bash`, `Write`; both reviewers, after a real `install.sh` run in a sandbox | ✅ PASS |
| TOOLS-02.S1 | each opencode reviewer holds a permissions rule denying `subagent`; neither denies `edit` | `tests/test_install.py:175` - `assertIn({"action": "subagent", "resource": "*", "effect": "deny"}, rules, name)`; `:176` - `assertNotIn("edit", [denied actions], name)` | ✅ PASS |
| SUMM-01.S1 | a Spec Review report opens with both summary sections, two to five sentences each, before the dimension table | `agents/spec-reviewer.md:115` - "Open it with the two summary sections ... before the dimension table"; `skills/spec-driven/references/finding-format.md:14-22` - the layout puts both sections above `## Dimensions` (`:25`); `:82` - "of two to five sentences each ... before the dimension table" | ✅ PASS |
| SUMM-02.S1 | a Change Review report opens with "What this Change does" before the dimension table | `agents/change-reviewer.md:87` - "Open it with the summary section that file describes, \"What this Change does\", before the dimension table"; `skills/spec-driven/references/finding-format.md:23` and `:82` - one section `## What this Change does` in the same place | ✅ PASS |
| SUMM-03.S1 | a summary the human calls wrong is recorded as a Finding that the plan can be misread, with a Disposition | `skills/spec-driven/references/review.md:29` - "the reviewer misread the plan, so the plan can be misread. Record that as a Finding ... It gets a Disposition like any other Finding" | ✅ PASS |
| UNCH-01.S1 | both templates offer an optional `## Unchanged Behavior` section with SHALL CONTINUE TO criteria carrying IDs, Scenarios and proof types, written only when the grill settled such a behavior | `skills/spec-driven/references/specify.md:284-297` (Small) and `:475-488` (Medium and above) - each has the section, "[Optional. Write this section only when the grill settled a behavior ...]", a `SHALL CONTINUE TO` criterion with an ID, a Scenario and a `**Proof**` line; `:170` states the same rule in the process text | ✅ PASS |
| UNCH-02.S1 | non-zero exit; output names the criterion's ID | `tests/test_validate_spec.py:104` - `assertNotEqual(code, 0, out)`; `:105` - `assertRegex(out, r"ERROR .*DEMO-02 has no Scenario")` on `spec-unchanged-no-scenario` (Small, native, one SHALL CONTINUE TO criterion without a Scenario) | ✅ PASS |
| UNCH-03.S1 | the hand-off lists the repro, the root cause, the seam and the behaviors the fix could break, each with a concrete case; each becomes a grill question, never a criterion by default | `skills/diagnosing-bugs/SKILL.md:152-155` - the four inputs; `:155` - "Give each one with a concrete case: the caller or input, and what it produces today"; `:168` - "becomes a grill question in Specify, never a criterion by default" | ✅ PASS |
| PBT-01.S1 | both files allow a property-based test as a `test` proof under the four conditions | `skills/spec-driven/references/standards.md:75-80` - allowed for a Given that ranges over many inputs, with the four numbered conditions (one Scenario, fixed seed, Scenario text in the docstring, the project's own library); `skills/tdd/SKILL.md:41` - the same four conditions in one sentence | ✅ PASS |
| INTEROP-01.S1 | the Review context lists both files as Repo Standard sources | `tests/test_prep_review.py:258` - `assertRegex(out, r"(?m)^- Repo Standard sources: `\.kiro/steering/tech\.md`, `openspec/config\.yaml`$")` | ✅ PASS |
| INTEROP-02.S1 | the Review context lists `openspec/specs/auth/spec.md` as the current spec for auth | `tests/test_prep_review.py:273` - `assertRegex(out, r"(?m)^- Current spec for `auth`: `openspec/specs/auth/spec\.md`$")` | ✅ PASS |
| INTEROP-02.S2 | the Review context names otp as a new capability with no current spec | `tests/test_prep_review.py:285` - `assertRegex(out, r"(?m)^- New capability `otp`: no current spec$")` | ✅ PASS |
| INTEROP-03.S1 | section 1 lists `.kiro/steering/` and `openspec/config.yaml` among the Repo Standard sources | `skills/spec-driven/references/standards.md:14` - "Rule files of other planning tools: `.kiro/steering/` ... and `openspec/config.yaml`", an item of the "Look in" list of section 1 | ✅ PASS |
| REQS-01.S1 | the gate runs the two checks defined once in the file; a surprising behavior is a question naming the concrete case, never a criterion by default | `skills/spec-driven/references/specify.md:32-37` - the list is defined once ("They are defined here once"); `:232` - gate check 4 runs "the two checks defined in \"Requirement-Set Checks\" above" and says "one question that names the concrete case ... never added as a criterion by default" | ✅ PASS |
| REQS-02.S1 | the reviewer runs the checks from `specify.md`; a conflict is a Finding naming the criterion IDs; a surprising behavior is a Thought Partnership Finding naming the concrete case | `agents/spec-reviewer.md:56` - "run the two requirement-set checks that `SD/references/specify.md` defines ... a Finding that names both criterion IDs ... a Thought Partnership Finding that names the concrete case" | ✅ PASS |
| CONTEST-01.S1 | a disagreement without evidence the reviewer could have read is not offered as an argument | `skills/spec-driven/references/review.md:33` - "A disagreement you cannot back that way is not offered as an argument" | ✅ PASS |
| CONTEST-02.S1 | the ESCALATE marker is described; the Grill notes line records contest or escalation | `skills/spec-driven/references/review.md:34` - "mark it `ESCALATE: <what only the human knows>` and put it to the human as a question, without arguing either side"; `:35` - "`**Grill notes**:` line ... records which of the two it was: `contest` ... or `escalation`" | ✅ PASS |
| DOC-02.S1 | the README describes retired Scenarios, the `--all` check, the independent-only Verifier and the tool-limited reviewers | `README.md:152-154` - retired Scenarios; `:136-140` - `validate_scenarios.py --all`, an error "whenever the break happened"; `:126-131` - always a separate sub-agent, Execute stops otherwise; `:156-161` - `disallowedTools: Edit, NotebookEdit, Agent` and the opencode `subagent` denial | ✅ PASS |

No spec-precision gap: every `test` Scenario names an exit status or an output the test asserts.

`validate_scenarios.py adopt-sdd-ideas --root . --since 3fba5a9` (run after this table was written): 0 errors, exit 0 - "35 Scenario(s) in adopt-sdd-ideas; 32 proven"

`validate_state.py adopt-sdd-ideas --root .` (run after this report was written): exit 1, as it must with this verdict - "validation.md verdict is FAIL"

`validate_scenarios.py --all --root .` (every feature's `test` Scenarios): 0 errors, exit 0 - "48 test Scenario(s) in every feature; 48 proven"

**Status**: ❌ Gaps present (none in the table; see Ranked Gaps)

### Retired Scenarios

- DRIFT-02.S1, .S2 and .S3 carry `**Proof**: retired` and a `**Changed**` line (`spec.md:263-289`). No file under `tests/` names `DRIFT-02` (`grep -rn DRIFT-02 tests/`: 0 hits).
- Commit `a8513f2` removed their three tests and records each one in its body: `Removed test: tests/test_validate_scenarios.py::test_pre_existing_break_is_a_warning - Scenario DRIFT-02.S1 retired; ...`, `::test_break_made_after_the_base_fails - Scenario DRIFT-02.S2 retired; ...`, `::test_test_already_drifted_at_the_base_is_a_warning - Scenario DRIFT-02.S3 retired; ...`.

### Stale wording check for the three changed Scenarios

Searched `skills/`, `agents/` and `README.md`:

- A pre-existing warning, or an `--all --since` comparison with a base commit: none left. `validate.md:57` says "the check makes no comparison with an earlier commit".
- Rewriting a fully retired criterion to say it no longer applies: `specify.md:207` is corrected, but `agents/spec-reviewer.md:51` still says "a criterion whose Scenarios are all retired has its own row". This is ranked gap 2.

---

## Ranked Gaps

### 1. Surviving mutant: no test proves that `--all` skips `retired` Scenarios (DRIFT-01, XSPEC-01)

- **Where**: `skills/spec-driven/scripts/validate_scenarios.py:149`, `checked = sorted(... if sc["proof"] == "test")`.
- **Mutation M4**: the condition changed to `sc["proof"] != "inspect"`, so `--all` demands a test for every retired Scenario. `python3 -m unittest discover -s tests -p test_validate_scenarios.py` still passes.
- **Not an equivalent mutant**: run on this repository, the mutant prints `ERROR Scenario DRIFT-02.S1 of feature adopt-sdd-ideas has no test proving it` (and .S2, .S3) and exits 1. Only the manual `--all` run on the real repository shows it; no test does.
- **Cause**: XSPEC-01.S1 proves the skip for a single-feature run (`validate_scenarios.py:166`). DRIFT-01.S2 proves the `--all` skip for `inspect` only. No Scenario covers a retired Scenario under `--all`, so by the one-test-per-Scenario rule the fix needs a new Scenario (for example a DRIFT-01.S4: a feature with one tested Scenario and one retired Scenario without a test, `--all` exits 0) and its test. The fixture `retired-no-test` already holds that Given.

### 2. `agents/spec-reviewer.md:51` still requires a row for a fully retired criterion (XSPEC-04 as changed on 2026-12-10, CR1-F4, D-adopt-sdd-ideas.17)

- **Where**: `agents/spec-reviewer.md:51` - "The earlier criterion still fits its Scenarios after the change: a criterion whose Scenarios are all retired has its own row." Line `:55` makes a row that fails this a Finding.
- **Contradicts**: `skills/spec-driven/references/specify.md:207` - "keeps its text and gets no row"; D-adopt-sdd-ideas.17 (Binds: project), rewritten on 2026-12-10.
- **Evidence that the fix missed it**: `git show --stat 8b6f73a` touches `specify.md`, `spec.md` and `tasks.md` only; `git blame` gives line 51 to `725ce21` (T10).
- **Effect**: a plan that follows `specify.md:207` gets a Finding from the Spec Reviewer for the missing row. Adding the row brings back CR1-F4: a criterion row needs new text, and the only text for a dead criterion is the "no longer applies" sentence that fails `validate_spec.py`.
- **Classification**: no Then step of XSPEC-04.S1 or XSPEC-07.S1 is unmet, because XSPEC-04.S1 reads `specify.md` only and XSPEC-07.S1 asks only that rows are checked. It is a gap by `validate.md` section 6 (the Change breaks a Repo Standard: an active Decision that binds the project) and it leaves an accepted Finding half fixed.
- **Fix**: rewrite line 51 to match `specify.md:207` (a criterion whose Scenarios are all retired keeps its text and has no row).

---

## Discrimination Sensor

Scratch: a temporary worktree outside the repository (`git worktree add --detach <scratchpad>/wt HEAD`), one mutation at a time, each reverted with `git checkout` in the scratch before the next. The worktree was removed afterwards. `git status --porcelain` of the real tree was empty before the sensor and empty after it.

| Mutation | File:line | Description | Killed? |
| -------- | --------- | ----------- | ------- |
| M1 | `skills/spec-driven/scripts/validate_scenarios.py:151` | `--all` branch: drift errors no longer added | ✅ Killed by DRIFT-01.S3 |
| M2 | `skills/spec-driven/scripts/validate_scenarios.py:150` | `--all` branch: `unproven = []`, no missing-test error | ✅ Killed by DRIFT-01.S1 |
| M3 | `skills/spec-driven/scripts/validate_scenarios.py:149` | `--all` branch: `inspect` Scenarios also need a test | ✅ Killed by DRIFT-01.S2 |
| M4 | `skills/spec-driven/scripts/validate_scenarios.py:149` | `--all` branch: `retired` Scenarios also need a test | ❌ Survived → ranked gap 1 |
| M5 | `skills/spec-driven/scripts/validate_scenarios.py:152` | `--all` branch: missing-test message omits the feature name | ✅ Killed by DRIFT-01.S1 |
| M6 | `skills/spec-driven/scripts/validate_scenarios.py:166` | single feature: retired Scenario no longer skipped | ✅ Killed by XSPEC-01.S1 |
| M7 | `skills/spec-driven/scripts/validate_scenarios.py:138` | retired-claim error never raised | ✅ Killed by XSPEC-02.S1 |
| M8 | `skills/spec-driven/scripts/validate_scenarios.py:129` | a claim matches by ID only, text ignored | ✅ Killed by DRIFT-01.S3 and DRIFT-04.S1 |
| M9 | `skills/spec-driven/scripts/validate_scenarios.py:174` | a claim by any feature with that ID proves the Scenario | ✅ Killed by DRIFT-04.S2 |
| M10 | `skills/spec-driven/scripts/scenarios_lib.py:37` | `PROOF_RE` no longer reads `retired` | ✅ Killed by XSPEC-01.S1 and XSPEC-02.S1 |
| M11 | `skills/spec-driven/scripts/scenarios_lib.py:151` | `## Unchanged Behavior` heading not parsed | ✅ Killed by UNCH-02.S1 |
| M12 | `skills/spec-driven/scripts/validate_state.py:118` | Verifier-line check removed | ✅ Killed by VERI-01.S1 |
| M13 | `skills/spec-driven/scripts/validate_state.py:118` | Verifier-line check runs only when the report holds the word "independent" | ✅ Killed by VERI-01.S1 |
| M14 | `render-adapters.js:31` | Claude Code limit drops `Agent` | ✅ Killed by TOOLS-01.S1 |
| M15 | `render-adapters.js:31` | Claude Code limit also disallows `Write` | ✅ Killed by TOOLS-01.S1 |
| M16 | `render-adapters.js:34` | opencode rule effect `deny` → `allow` | ✅ Killed by TOOLS-02.S1 |
| M17 | `render-adapters.js:34` | opencode rule denies `edit` in place of `subagent` | ✅ Killed by TOOLS-02.S1 |
| M18 | `render-adapters.js:79` | opencode limit not written | ✅ Killed by TOOLS-02.S1 |
| M19 | `skills/spec-driven/scripts/prep_review.py:50` | `openspec/config.yaml` removed from the standard sources | ✅ Killed by INTEROP-01.S1 |
| M20 | `skills/spec-driven/scripts/prep_review.py:53` | `.kiro/steering/*.md` removed from the standard globs | ✅ Killed by INTEROP-01.S1 |
| M21 | `skills/spec-driven/scripts/prep_review.py:359` | current-spec condition flipped | ✅ Killed by INTEROP-02.S1 and .S2 |
| M22 | `skills/spec-driven/scripts/prep_review.py:358` | baseline looked up under the change folder | ✅ Killed by INTEROP-02.S1 and .S2 |

**Sensor depth**: expanded (22 mutations; 5 on the `--all` branch the fix round changed)
**Sensor outcome**: 21 of 22 killed, 1 survived - ❌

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
| Every `test` Scenario has its test; no test exists without a Scenario | ✅ (48 tests, 48 claimed Scenarios across the three features) |
| Every test proves exactly one Scenario - no Unclaimed Tests touched | ✅ (`--since 3fba5a9` reports none; the three removals carry `Removed test:` lines) |
| Behavior Tests, not Implementation-Coupled | ✅ (each runs the real script or the real `install.sh` and asserts exit status and output) |
| Repo Standards + Smell Baseline: `.specs/decisions/adopt-sdd-ideas.md` | ❌ `agents/spec-reviewer.md:51` contradicts D-adopt-sdd-ideas.17 (ranked gap 2) |

---

## Edge Cases

The Spec has no `## Edge Cases` section.

---

## Gate Check

- **Gate command**: `python3 -m unittest discover -s tests`
- **Outcome**: 48 passed, 0 failed, 0 skipped
- **Test count before feature**: 34 (at `3fba5a9`, run in a scratch worktree)
- **Test count after feature**: 48
- **Delta**: +14 (16 added by T1 to T28, 3 removed by `a8513f2` with `Removed test:` lines, 1 added by `a8513f2` for DRIFT-01.S3)
- `validate_scenarios.py --all --root .`: exit 0, 0 errors
- `validate_scenarios.py integrate-skills --root .`: exit 0, 83 Scenarios, 83 proven
- `validate_scenarios.py prevent-overengineering --root .`: exit 0, 95 Scenarios, 95 proven

---

## Defects outside every Scenario

### 1. An unresolvable `--since` ref is accepted in silence and switches the Unclaimed-Test check off

- **Reproduction** (throwaway repository from fixtures `two-features` + `two-features-beta-test`, committed, then an unclaimed `test_unclaimed` appended to `tests/test_beta.py`):
  - `validate_scenarios.py --all --since HEAD --root .` → exit 1, `ERROR tests/test_beta.py:14 test_unclaimed: Unclaimed Test touched since HEAD`.
  - `validate_scenarios.py --all --since nope --root .` → exit 0, no error and no message about the ref.
- **Where**: `skills/spec-driven/scripts/scenarios_lib.py:315` - `changed_lines` ignores the return code of `git diff`. The same holds for a single-feature run (`validate_scenarios.py integrate-skills --since no-such-ref-xyz` exits 0 here). The behavior is older than this Change (`3fba5a9` has the same line), so it is not a regression of K8.
- **What `--all --since <ref>` does now**: with a valid ref it makes no base comparison of Scenarios; `--since` only feeds the Unclaimed-Test check, as in a single-feature run (`--all --since 3fba5a9` on this repository: exit 0). `--all` with a feature or `--only` is still a usage error (exit 2).

### 2. Two descriptions lag behind the code (wording only)

- `skills/spec-driven/scripts/validate_scenarios.py:38` describes `--all` as checking "for a missing test" only; it also reports drifted text (`:151`).
- `skills/spec-driven/references/validate.md:37` says every Scenario "has a proof type: `test` (the default) or `inspect`" and asks for "exactly one row per Scenario, whatever its proof type". It does not name `retired`, which needs no row (`specify.md:193`).

---

## Fix Plans

**Fix Ticket for this round**: `K9: Fix Verifier round 2` · Blocked by: K8 · Covers: DRIFT-01 (new Scenario for retired under `--all`), XSPEC-04

### Fix 1: no test proves that `--all` skips retired Scenarios

- **Root cause**: the Spec has no Scenario for a retired Scenario under `--all`.
- **Fix task**: add a Scenario under DRIFT-01 (or XSPEC-01) and its test on fixture `base` + `retired-no-test` with `--all`, asserting exit 0. The orchestrator writes the Task; the new Scenario is a spec change the human should see.
- **Priority**: Major

### Fix 2: stale rule in `agents/spec-reviewer.md:51`

- **Root cause**: T31 changed `specify.md:207` only.
- **Fix task**: rewrite `agents/spec-reviewer.md:51` to agree with `specify.md:207`.
- **Priority**: Minor

---

## Requirement Traceability Update

No status changes: all 29 requirements stay Verified by their Scenarios. The two gaps are a missing proof for one branch and a stale sentence outside the Scenarios' Given files.

---

## Summary

**Overall**: ❌ Not Ready

**Spec-anchored check**: 32/32 live Scenarios matched the Spec outcome; 0 spec-precision gaps
**Sensor**: 21/22 mutations killed, 1 survived
**Gate**: 48 passed, 0 failed

**What works**: `--all` fails on any missing or drifted test with no base comparison; retired handling, matching by ID and text, the Verifier-line gate, the tool limits and the new `prep_review.py` lines are all proven by discriminating tests; the 18 prompt and documentation Scenarios are stated in their files.

**Issues found**: ranked gaps 1 and 2 above.

**Next steps**: the orchestrator writes fix Ticket K9 with the two fix Tasks, then dispatches Verifier round 3. No lesson was recorded by this run: the Verifier's write limit for this round was this report only, so distilling the surviving mutant into `.specs/LESSONS.md` is left to the orchestrator.
