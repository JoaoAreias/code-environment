# adopt-sdd-ideas Validation

**Date**: 2026-12-10
**Spec**: `.specs/features/adopt-sdd-ideas/spec.md`
**Diff range**: `3fba5a9..e2d5746` (38 commits on branch `feat/integrate-open-spec`: Tasks T1 to T28, fix Ticket K8 with T29 to T31, fix Ticket K9 with T32 `d3b8ebe` and T33 `e2d5746`, and the planning and report commits between them)
**Verifier**: independent sub-agent (author ≠ verifier)
**Result**: ❌ FAIL

This is round 3, after fix Ticket K9 (T32 and T33).

- **Round 1** matched all 34 Scenarios of that time and killed 27 of 27 mutants, and listed three defects outside every Scenario; Change Review CR1 turned them into Findings CR1-F1 to CR1-F4, which Ticket K8 repaired.
- **Round 2** matched all 32 live Scenarios of that time and returned FAIL for two gaps: a surviving mutant (`--all` demanding a test for a `retired` Scenario) and a stale rule in `agents/spec-reviewer.md:51`.

Round 3 result: all 33 live Scenarios match their Spec outcome, every gate exits 0, and both round 2 gaps are closed. The verdict is negative for one reason: 1 of 30 mutants survived the discrimination sensor, and it is not equivalent. No test fails when `--all` lets a test of one feature prove a same-ID Scenario of another feature.

This is the third fix→re-verify round. `validate.md` section 8 bounds the loop at 3 rounds, so the remaining gap goes to the user and not to another automatic round.

---

## Task Completion

| Task | Status | Notes |
| ---- | ------ | ----- |
| T1 to T28 | ✅ Done | commits in `3fba5a9..d77f63f` |
| T29 to T31 | ✅ Done | Ticket K8: `a8513f2`, `69d1fbe`, `8b6f73a` |
| T32 | ✅ Done | `d3b8ebe`: new Scenario XSPEC-01.S2 and its test; no production code changed |
| T33 | ✅ Done | `e2d5746`: `agents/spec-reviewer.md:51` rewritten |

`tasks.md` has no unchecked box and its `**Status**` is `Done`.

---

## Scenario-Anchored Check

One row per live Scenario, `test` and `inspect` alike: 15 by tests, 18 by inspection. The 3 retired Scenarios have no row. Test line numbers are those of the assertions.

| Scenario | Spec-defined outcome (Then) | `file:line` + assertion | Result |
| -------- | --------------------------- | ----------------------- | ------ |
| XSPEC-01.S1 | exit 0 | `tests/test_validate_scenarios.py:89` - `assertEqual(code, 0, out)` on fixtures `base` + `retired-no-test` (`tests/fixtures/retired-no-test/.specs/features/demo/spec.md:34` DEMO-01.S1 `test` with its test, `:45` DEMO-02.S1 `**Proof**: retired` with none), run on `demo` | ✅ PASS |
| XSPEC-01.S2 | exit 0 under `--all` | `tests/test_validate_scenarios.py:99` - `assertEqual(code, 0, out)` after `validate(self, "base", "retired-no-test", args=("--all",))` at `:98`; the same Given as S1, with the `--all` flag the When names | ✅ PASS |
| XSPEC-02.S1 | non-zero exit; output names the test and the Scenario ID as retired | `tests/test_validate_scenarios.py:110` - `assertNotEqual(code, 0, out)`; `:111` - `assertRegex(out, r"ERROR .*test_rows_are_exported_as_csv: Scenario DEMO-02\.S1 is retired")` on `retired-claimed`, whose test carries the retired Scenario's text | ✅ PASS |
| XSPEC-04.S1 | both templates offer `## Changes to Earlier Specs` with ID, new text or retired, and reason columns; the text says a fully retired criterion keeps its text | `skills/spec-driven/references/specify.md:299-306` (Small template) and `:492-499` (Medium and above) each hold the section with the header `ID`, `New text or retired`, `Reason`; `:207` says "A criterion whose Scenarios are all retired keeps its text and gets no row", so both Then steps are stated | ✅ PASS |
| XSPEC-05.S1 | one Task per changed earlier spec; its single commit holds the spec rewrite, the Changed line and the test updates or removals | `skills/spec-driven/references/tasks.md:149` - "write one Task for each earlier spec its rows name ... Its single commit holds the spec rewrite, its `Changed` line and the test updates or removals"; `skills/spec-driven/references/implement.md:120-126` - step 4c lists the three parts and says "The Task's single commit holds all three" | ✅ PASS |
| XSPEC-06.S1 | inspect Scenario retired and restated, never rewritten in place; a retired Scenario returns only through a later row; rules apply to legacy plans; foreign plans never changed this way | `skills/spec-driven/references/specify.md:213` - "retired and restated as a Scenario of this feature, never rewritten in place"; `:214` - "returns only through a later feature's row"; `:215` - a legacy plan "is covered by the same rules"; `:216` - a foreign plan "is never changed this way"; each Then step has its own sentence | ✅ PASS |
| XSPEC-07.S1 | the reviewer checks each row against the earlier spec and the tests that claim the ID | `agents/spec-reviewer.md:49` - under Verification: "check each row against the earlier spec and the tests that claim the ID", with how to find those tests; the Then step is stated word for word | ✅ PASS |
| DRIFT-01.S1 | non-zero exit; output names feature beta and its Scenario ID as missing a test | `tests/test_validate_scenarios.py:155` - `assertNotEqual(code, 0, out)`; `:156` - `assertRegex(out, r"ERROR Scenario BETA-01\.S1 of feature beta has no test proving it")`, after `os.remove` of beta's test at `:153` | ✅ PASS |
| DRIFT-01.S2 | exit 0 | `tests/test_validate_scenarios.py:166` - `assertEqual(code, 0, out)` with `--all` on `base` + `proof-missing-row` (the only Scenario is `inspect`; `tests/fixtures/proof-missing-row/.specs/features/demo/validation.md:13` has a row for another ID only) | ✅ PASS |
| DRIFT-01.S3 | non-zero exit; output names beta's Scenario ID as drifted | `tests/test_validate_scenarios.py:178` - `assertNotEqual(code, 0, out)`; `:179` - `assertRegex(out, r"ERROR .*Scenario BETA-01\.S1 text drifted from the spec\n +spec \(beta\):")` on `two-features` + `two-features-beta-drifted` ("count 4" against the spec's "count 3") | ✅ PASS |
| DRIFT-03.S1 | the Verifier runs `validate_scenarios.py --all`; each failure becomes a fix Task in the feature's fix Ticket | `skills/spec-driven/references/validate.md:57` - "Then run the cross-feature check: `... validate_scenarios.py --all`"; `:59` - "Each error is a gap ... it becomes a fix Task in this feature's fix Ticket for the round"; `skills/spec-driven/references/sub-agents.md:101` - "It then runs `validate_scenarios.py --all` ... each failure is a gap that becomes a fix Task in the feature's fix Ticket"; both files the Given names state both Then steps | ✅ PASS |
| DRIFT-04.S1 | exit 0 | `tests/test_validate_scenarios.py:125` - `assertEqual(code, 0, out)` on `same-id-alpha-tested` + `same-id-beta-tested`, run on `beta` | ✅ PASS |
| DRIFT-04.S2 | non-zero exit; output names REV-01.S1 as having no test proving it | `tests/test_validate_scenarios.py:137` - `assertNotEqual(code, 0, out)`; `:138` - `assertRegex(out, r"ERROR Scenario REV-01\.S1 has no test proving it")` on `same-id-alpha-tested` alone, run on `beta` | ✅ PASS |
| VERI-01.S1 | non-zero exit; output names the missing `**Verifier**: independent sub-agent` line | `tests/test_validate_state.py:20` - `assertNotEqual(code, 0, out)`; `:21` - `assertRegex(out, r"ERROR demo: .*lacks the line '\*\*Verifier\*\*: independent sub-agent'")`; `:22` - `assertIn("validate_state: 1 error(s)", out)`, so the missing line is the only cause (fixture `state-no-verifier-line` has a PASS verdict and `file:line` evidence) | ✅ PASS |
| VERI-02.S1 | no same-agent or fresh-eyes fallback; Execute stops and the feature stays not done | `skills/spec-driven/SKILL.md:161` - "If none can be started for it, Execute stops, says that independent verification cannot run, and leaves the feature not done"; `skills/spec-driven/references/sub-agents.md:124` - "the agent that wrote the code never verifies it ... the feature stays not done"; `skills/spec-driven/references/validate.md:18` - the same, and "never works through this checklist in the Verifier's place"; a search of the three files for `fresh-eyes`, `fresh eyes`, `same agent`, `fallback`, `inline` finds no Verifier fallback (the hits are the sensor's file-copy method at `validate.md:102`, the lessons script at `validate.md:216` and inline batch execution in `sub-agents.md`) | ✅ PASS |
| TOOLS-01.S1 | rendered frontmatter excludes Edit, NotebookEdit and the sub-agent tool; names none of Read, Grep, Glob, Bash, Write as disallowed | `tests/test_install.py:154` - `assertEqual(len(disallowed), 1, lines)`; `:157` - `assertIn(tool, tools, name)` for `Edit`, `NotebookEdit`, `Agent`; `:159` - `assertNotIn(tool, tools, name)` for `Read`, `Grep`, `Glob`, `Bash`, `Write`; both reviewers, after a real `install.sh` run into a sandbox directory | ✅ PASS |
| TOOLS-02.S1 | each opencode reviewer holds a permissions rule denying `subagent`; neither denies `edit` | `tests/test_install.py:175` - `assertIn({"action": "subagent", "resource": "*", "effect": "deny"}, rules, name)`; `:176` - `assertNotIn("edit", [rule.get("action") for rule in rules if rule.get("effect") == "deny"], name)`; both reviewers | ✅ PASS |
| SUMM-01.S1 | a Spec Review report opens with both summary sections, two to five sentences each, before the dimension table | `agents/spec-reviewer.md:115` - "Open it with the two summary sections that file describes ... before the dimension table"; `skills/spec-driven/references/finding-format.md:14-22` - the layout puts both sections above `## Dimensions` (`:25`); `:82` - "of two to five sentences each ... after the header lines and before the dimension table" | ✅ PASS |
| SUMM-02.S1 | a Change Review report opens with "What this Change does" before the dimension table | `agents/change-reviewer.md:87` - "Open it with the summary section that file describes, \"What this Change does\", before the dimension table"; `skills/spec-driven/references/finding-format.md:23` and `:82` - one section `## What this Change does` in the same place | ✅ PASS |
| SUMM-03.S1 | a summary the human calls wrong is recorded as a Finding that the plan can be misread, with a Disposition | `skills/spec-driven/references/review.md:29` - "the reviewer misread the plan, so the plan can be misread. Record that as a Finding ... It gets a Disposition like any other Finding" | ✅ PASS |
| UNCH-01.S1 | both templates offer an optional `## Unchanged Behavior` section with SHALL CONTINUE TO criteria carrying IDs, Scenarios and proof types, written only when the grill settled such a behavior | `skills/spec-driven/references/specify.md:284-297` (Small) and `:475-488` (Medium and above) - each has the section, "[Optional. Write this section only when the grill settled a behavior ...]", a `SHALL CONTINUE TO` criterion with an ID, a Scenario and a `**Proof**` line; `:170` states the same rule in the process text | ✅ PASS |
| UNCH-02.S1 | non-zero exit; output names the criterion's ID | `tests/test_validate_spec.py:104` - `assertNotEqual(code, 0, out)`; `:105` - `assertRegex(out, r"ERROR .*DEMO-02 has no Scenario")` on `spec-unchanged-no-scenario` (Small, native, `spec.md:38` holds one SHALL CONTINUE TO criterion without a Scenario) | ✅ PASS |
| UNCH-03.S1 | the hand-off lists the repro, the root cause, the seam and the behaviors the fix could break, each with a concrete case; each becomes a grill question, never a criterion by default | `skills/diagnosing-bugs/SKILL.md:152-155` - the four inputs; `:155` - "Give each one with a concrete case: the caller or input, and what it produces today"; `:168` - "becomes a grill question in Specify, never a criterion by default" | ✅ PASS |
| PBT-01.S1 | both files allow a property-based test as a `test` proof under the four conditions | `skills/spec-driven/references/standards.md:75-80` - allowed for a Given that ranges over many inputs, with the four numbered conditions (one Scenario, fixed seed, Scenario text in the docstring, the project's own library); `skills/tdd/SKILL.md:41` - the same four conditions in one sentence | ✅ PASS |
| INTEROP-01.S1 | the Review context lists both files as Repo Standard sources | `tests/test_prep_review.py:258` - ``assertRegex(out, r"(?m)^- Repo Standard sources: `\.kiro/steering/tech\.md`, `openspec/config\.yaml`$")`` | ✅ PASS |
| INTEROP-02.S1 | the Review context lists `openspec/specs/auth/spec.md` as the current spec for auth | `tests/test_prep_review.py:273` - ``assertRegex(out, r"(?m)^- Current spec for `auth`: `openspec/specs/auth/spec\.md`$")`` | ✅ PASS |
| INTEROP-02.S2 | the Review context names otp as a new capability with no current spec | `tests/test_prep_review.py:285` - ``assertRegex(out, r"(?m)^- New capability `otp`: no current spec$")`` | ✅ PASS |
| INTEROP-03.S1 | section 1 lists `.kiro/steering/` and `openspec/config.yaml` among the Repo Standard sources | `skills/spec-driven/references/standards.md:14` - "Rule files of other planning tools: `.kiro/steering/` ... and `openspec/config.yaml`", an item of the "Look in" list of section 1 | ✅ PASS |
| REQS-01.S1 | the gate runs the two checks defined once in the file; a surprising behavior is a question naming the concrete case, never a criterion by default | `skills/spec-driven/references/specify.md:32-37` - the list is defined once ("They are defined here once"); `:232` - gate check 4 runs "the two checks defined in \"Requirement-Set Checks\" above" and says "one question that names the concrete case ... never added as a criterion by default" | ✅ PASS |
| REQS-02.S1 | the reviewer runs the checks from `specify.md`; a conflict is a Finding naming the criterion IDs; a surprising behavior is a Thought Partnership Finding naming the concrete case | `agents/spec-reviewer.md:56` - "run the two requirement-set checks that `SD/references/specify.md` defines ... a Finding that names both criterion IDs ... a Thought Partnership Finding that names the concrete case" | ✅ PASS |
| CONTEST-01.S1 | a disagreement without evidence the reviewer could have read is not offered as an argument | `skills/spec-driven/references/review.md:33` - "A disagreement you cannot back that way is not offered as an argument" | ✅ PASS |
| CONTEST-02.S1 | the ESCALATE marker is described; the Grill notes line records contest or escalation | `skills/spec-driven/references/review.md:34` - "mark it `ESCALATE: <what only the human knows>` and put it to the human as a question, without arguing either side"; `:35` - "`**Grill notes**:` line ... records which of the two it was: `contest` ... or `escalation`" | ✅ PASS |
| DOC-02.S1 | the README describes retired Scenarios, the `--all` check, the independent-only Verifier and the tool-limited reviewers | `README.md:152-154` - retired Scenarios need no test and no row; `:136-140` - `validate_scenarios.py --all`, an error "whenever the break happened"; `:126-131` - always a separate sub-agent, Execute stops otherwise; `:156-161` - `disallowedTools: Edit, NotebookEdit, Agent` and the opencode `subagent` denial | ✅ PASS |

No spec-precision gap: every `test` Scenario names an exit status or an output, and its test asserts that value.

`validate_scenarios.py adopt-sdd-ideas --root . --since 3fba5a9` (run after this table was written): 0 errors, exit 0 - "36 Scenario(s) in adopt-sdd-ideas; 33 proven"

`validate_scenarios.py --all --root .` (every feature's `test` Scenarios): 0 errors, exit 0 - "49 test Scenario(s) in every feature; 49 proven"

`validate_state.py adopt-sdd-ideas --root .` (run after this report was written): exit 1, as it must with this verdict - "validation.md verdict is FAIL"

**Status**: ❌ Gaps present (none in the table; see Ranked Gaps)

### Retired Scenarios

The three retired Scenarios of criterion DRIFT-02 (`.S1`, `.S2`, `.S3`) carry `**Proof**: retired` and a `**Changed**` line (`spec.md:272-298`). `grep -rn "DRIFT-02" tests/` returns nothing, so no test claims any of them, and the single-feature run above reports no retired-claim error.

### Stale wording check

Searched every file under `skills/`, `agents/` and `README.md` for `pre-existing`, `--all --since`, `base commit`, `warning`, `no longer applies` and `retired`:

- A pre-existing warning for `--all`: none. The `pre-existing` hits are about tests and dead code (`SKILL.md:31`, `implement.md:88`, `:95`, `:410`, `coding-principles.md:35`).
- An `--all --since` comparison with a base commit: none. `validate.md:57` says "the check makes no comparison with an earlier commit".
- Rewriting a fully retired criterion to say it no longer applies: none. The two `no longer applies` hits (`review.md:87`, `domain-modeling/GRILLING-RECORD-FORMAT.md:129`) are the rule for Decisions, which is unchanged.
- A row required for a fully retired criterion: none. `specify.md:207` and `agents/spec-reviewer.md:51` both say it needs no row.

### The two round 2 gaps

1. **Closed.** The mutant `sc["proof"] == "test"` → `sc["proof"] != "inspect"` at `skills/spec-driven/scripts/validate_scenarios.py:149` is killed by `test_retired_scenario_needs_no_proof_under_all` (`tests/test_validate_scenarios.py:91-99`, sensor M1).
2. **Closed.** `agents/spec-reviewer.md:51` now reads "A criterion whose Scenarios are all retired keeps its text and needs no row (`SD/references/specify.md`, step 3.6)", which agrees with `skills/spec-driven/references/specify.md:207` ("keeps its text and gets no row").

---

## Ranked Gaps

### 1. Surviving mutant: no test proves that `--all` matches a test to its own feature's Scenario (DRIFT-01 with DRIFT-04)

- **Where**: `skills/spec-driven/scripts/validate_scenarios.py:150`, `unproven = [c for c in checked if c not in claimed_by]`.
- **Mutation M8**: the line changed to `unproven = [c for c in checked if c[1] not in {s for _, s in claimed_by}]`, so under `--all` a Scenario counts as proven when a test of any feature carries a Scenario with the same ID. `python3 -m unittest discover -s tests` still passes: 49 of 49.
- **Not an equivalent mutant**: on a repository built from fixture `same-id-alpha-tested` (alpha and beta both define REV-01.S1 with different text; only alpha has a test), the real code prints `ERROR Scenario REV-01.S1 of feature beta has no test proving it` and exits 1. The mutant prints "2 test Scenario(s) in every feature; 2 proven" and exits 0.
- **Why it matters here**: this repository has six Scenario IDs that two features share (REV-01.S1 to REV-06.S1 in `integrate-skills` and `prevent-overengineering`). Under the mutant, deleting one feature's test for any of them would pass the cross-feature check, which is the break DRIFT-01 exists to catch.
- **Cause**: DRIFT-04.S1 and .S2 prove matching by ID and text for a single-feature run only (`validate_scenarios.py:174`, killed as M12). The `--all` tests (DRIFT-01.S1 to .S3, XSPEC-01.S2) use fixtures whose IDs are unique to one feature. No Scenario covers a shared ID under `--all`.
- **Fix**: a new Scenario (for example DRIFT-04.S3: features alpha and beta each define test Scenario REV-01.S1 with different text, only alpha has a test, `--all` exits non-zero and names feature beta and REV-01.S1 as missing a test) and its test on fixture `same-id-alpha-tested` with `--all`. No production code changes. The new Scenario is a spec change the human should see.

---

## Discrimination Sensor

Scratch: a temporary worktree outside the repository (`git worktree add --detach <scratchpad>/wt HEAD`). Each mutation was applied alone, the full suite was run in the scratch, and the file was restored before the next. The worktree was removed with `git worktree remove --force` afterwards. `git status --porcelain` of the real tree was empty before the sensor and empty after it.

| Mutation | File:line | Description | Killed? |
| -------- | --------- | ----------- | ------- |
| M1 | `skills/spec-driven/scripts/validate_scenarios.py:149` | `--all` branch: `== "test"` → `!= "inspect"`, `retired` Scenarios also need a test (the round 2 survivor) | ✅ Killed by XSPEC-01.S2 |
| M2 | `skills/spec-driven/scripts/validate_scenarios.py:149` | `--all` branch: `== "test"` → `!= "retired"`, `inspect` Scenarios also need a test | ✅ Killed by DRIFT-01.S2 |
| M3 | `skills/spec-driven/scripts/validate_scenarios.py:149` | `--all` branch: proof-type filter removed | ✅ Killed by DRIFT-01.S2 and XSPEC-01.S2 |
| M4 | `skills/spec-driven/scripts/validate_scenarios.py:150` | `--all` branch: `unproven = []`, no missing-test error | ✅ Killed by DRIFT-01.S1 |
| M5 | `skills/spec-driven/scripts/validate_scenarios.py:151` | `--all` branch: drift errors no longer added | ✅ Killed by DRIFT-01.S3 |
| M6 | `skills/spec-driven/scripts/validate_scenarios.py:152` | `--all` branch: missing-test message omits the feature name | ✅ Killed by DRIFT-01.S1 |
| M7 | `skills/spec-driven/scripts/validate_scenarios.py:153` | `--all` branch: `sid not in unmatched` → `sid in unmatched` | ✅ Killed by DRIFT-01.S1 |
| M8 | `skills/spec-driven/scripts/validate_scenarios.py:150` | `--all` branch: a test of any feature with the same ID proves the Scenario | ❌ Survived → ranked gap 1 |
| M9 | `skills/spec-driven/scripts/validate_scenarios.py:166` | single feature: retired Scenario no longer skipped | ✅ Killed by XSPEC-01.S1 |
| M10 | `skills/spec-driven/scripts/validate_scenarios.py:138` | retired-claim error never raised | ✅ Killed by XSPEC-02.S1 |
| M11 | `skills/spec-driven/scripts/validate_scenarios.py:129` | a claim matches by ID only, text ignored | ✅ Killed by DRIFT-01.S3 and DRIFT-04.S1 |
| M12 | `skills/spec-driven/scripts/validate_scenarios.py:174` | single feature: a claim by any feature with that ID proves the Scenario | ✅ Killed by DRIFT-04.S2 |
| M13 | `skills/spec-driven/scripts/validate_scenarios.py:139` | retired-claim message omits the test's location and name | ✅ Killed by XSPEC-02.S1 |
| M14 | `skills/spec-driven/scripts/scenarios_lib.py:37` | `PROOF_RE` no longer reads `retired` | ✅ Killed by XSPEC-01.S1, XSPEC-01.S2 and XSPEC-02.S1 |
| M15 | `skills/spec-driven/scripts/scenarios_lib.py:151` | `## Unchanged Behavior` heading not parsed | ✅ Killed by UNCH-02.S1 |
| M16 | `skills/spec-driven/scripts/scenarios_lib.py:206` | index keeps only the first feature per Scenario ID | ✅ Killed by DRIFT-04.S1 |
| M17 | `skills/spec-driven/scripts/validate_state.py:118` | Verifier-line check removed | ✅ Killed by VERI-01.S1 |
| M18 | `skills/spec-driven/scripts/validate_state.py:118` | Verifier-line check inverted | ✅ Killed by VERI-01.S1 |
| M19 | `skills/spec-driven/scripts/validate_state.py:41` | required line shortened to `**Verifier**:` | ✅ Killed by VERI-01.S1 (through the asserted message) |
| M20 | `render-adapters.js:31` | Claude Code limit drops `Agent` | ✅ Killed by TOOLS-01.S1 |
| M21 | `render-adapters.js:31` | Claude Code limit also disallows `Write` | ✅ Killed by TOOLS-01.S1 |
| M22 | `render-adapters.js:76` | Claude Code limit not written | ✅ Killed by TOOLS-01.S1 |
| M23 | `render-adapters.js:34` | opencode rule effect `deny` → `allow` | ✅ Killed by TOOLS-02.S1 |
| M24 | `render-adapters.js:34` | opencode rule denies `edit` in place of `subagent` | ✅ Killed by TOOLS-02.S1 |
| M25 | `render-adapters.js:79` | opencode limit not written | ✅ Killed by TOOLS-02.S1 |
| M26 | `skills/spec-driven/scripts/prep_review.py:50` | `openspec/config.yaml` removed from the standard sources | ✅ Killed by INTEROP-01.S1 |
| M27 | `skills/spec-driven/scripts/prep_review.py:53` | `.kiro/steering/*.md` removed from the standard globs | ✅ Killed by INTEROP-01.S1 |
| M28 | `skills/spec-driven/scripts/prep_review.py:359` | current-spec condition flipped | ✅ Killed by INTEROP-02.S1 and .S2 |
| M29 | `skills/spec-driven/scripts/prep_review.py:358` | baseline looked up under the change folder | ✅ Killed by INTEROP-02.S1 and .S2 |
| M30 | `skills/spec-driven/scripts/prep_review.py:356` | OpenSpec baselines never listed | ✅ Killed by INTEROP-02.S1 and .S2 |

**Sensor depth**: expanded (30 mutations; 8 on the `--all` branch)
**Sensor outcome**: 29 of 30 killed, 1 survived - ❌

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
| Every `test` Scenario has its test; no test exists without a Scenario | ✅ (49 tests, 49 claimed `test` Scenarios across the three features) |
| Every test proves exactly one Scenario - no Unclaimed Tests touched | ✅ (`--since 3fba5a9` reports none) |
| Behavior Tests, not Implementation-Coupled | ✅ (each runs the real script or the real `install.sh` in a throwaway directory and asserts exit status and output; none fakes code its Scenario includes) |
| Repo Standards + Smell Baseline: `.specs/decisions/adopt-sdd-ideas.md` | ✅ (`agents/spec-reviewer.md:51` now agrees with D-adopt-sdd-ideas.17) |

One weakness by the test rule of `standards.md` section 3, question 1 ("would the test still pass under a plausible wrong implementation?"): the `--all` tests would, for the wrong implementation of M8. That is ranked gap 1.

---

## Edge Cases

The Spec has no `## Edge Cases` section.

---

## Gate Check

- **Gate command**: `python3 -m unittest discover -s tests`
- **Outcome**: 49 passed, 0 failed, 0 skipped
- **Test count before feature**: 34 (test functions in `tests/` at `3fba5a9`)
- **Test count after feature**: 49
- **Delta**: +15 (16 added by T1 to T28, 3 removed and 1 added by `a8513f2`, 1 added by `d3b8ebe`)
- `validate_scenarios.py --all --root .`: exit 0, 0 errors, 49 `test` Scenarios, 49 proven
- `validate_scenarios.py integrate-skills --root .`: exit 0, 83 Scenarios, 83 proven
- `validate_scenarios.py prevent-overengineering --root .`: exit 0, 95 Scenarios, 95 proven
- `validate_spec.py adopt-sdd-ideas --root .`: exit 0, 0 errors, 0 warnings
- `validate_tasks.py adopt-sdd-ideas --root .`: exit 0, 0 errors, 19 warnings
- `bash -n install.sh` and `node --check render-adapters.js`: exit 0

---

## Defects outside every Scenario

### 1. An unresolvable `--since` ref is accepted in silence and switches the Unclaimed-Test check off (listed in round 2) - still open

- **Reproduction** (throwaway repository from fixtures `two-features` + `two-features-beta-test`, with an unclaimed `test_unclaimed` appended to `tests/test_beta.py`): `validate_scenarios.py --all --since HEAD` exits 1 with `Unclaimed Test touched since HEAD`; `validate_scenarios.py --all --since nope` exits 0 with no message about the ref.
- **Where**: `skills/spec-driven/scripts/scenarios_lib.py:315` - `changed_lines` ignores the return code of `git diff`. The line is older than this Change, so it is not a regression.

### 2. Two descriptions lag behind the code (listed in round 2) - both still open

- `skills/spec-driven/scripts/validate_scenarios.py:38` describes `--all` as checking "for a missing test" only; it also reports drifted text (`:151`).
- `skills/spec-driven/references/validate.md:37` says every Scenario "has a proof type: `test` (the default) or `inspect`" and asks for "exactly one row per Scenario, whatever its proof type". It does not name `retired`, which needs no row (`specify.md:193`, `README.md:153`).

### 3. The fix Ticket for round 2 is named after round 1 (new) - open

- `.specs/features/adopt-sdd-ideas/tasks.md:94` reads `### K9: Fix Verifier round 1`, and commit `bccfc8e` says the same. The gaps it repairs came from Verifier round 2; round 1 passed. `validate.md` section 8 names the Ticket after the round (`Fix Verifier round <r>`). Wording only.

---

## Fix Plans

**Fix Ticket for this round**: not written by the Verifier. This was the third round, so by `validate.md` section 8 the gap is escalated to the user, who decides whether a further fix Ticket (`K10: Fix Verifier round 3` · Blocked by: K9 · Covers: DRIFT-04 with a new Scenario) is written.

### Fix 1: no test proves that `--all` matches a test to its own feature's Scenario

- **Root cause**: the Spec has no Scenario for a shared Scenario ID under `--all`.
- **Fix task**: add a Scenario under DRIFT-04 (or DRIFT-01) and its test on fixture `same-id-alpha-tested` with `--all`, asserting a non-zero exit and the message naming feature beta and REV-01.S1. No production code changes.
- **Priority**: Major

---

## Requirement Traceability Update

No status changes: all 29 requirements stay Verified by their Scenarios. The gap is a missing proof for one line of the `--all` branch, not an unmet Then step.

---

## Summary

**Overall**: ❌ Not Ready

**Spec-anchored check**: 33/33 live Scenarios matched the Spec outcome; 0 spec-precision gaps
**Sensor**: 29/30 mutations killed, 1 survived
**Gate**: 49 passed, 0 failed

**What works**: both round 2 gaps are closed; `--all` fails on any missing or drifted test with no base comparison and asks no proof of `inspect` or `retired` Scenarios; retired handling, single-feature matching by ID and text, the Verifier-line gate, the tool limits and the `prep_review.py` additions are proven by discriminating tests; the 18 prompt and documentation Scenarios are stated in their files, with no stale wording left.

**Issues found**: ranked gap 1 above.

**Next steps**: the orchestrator escalates to the user (third round). No lesson was recorded by this run: the Verifier's write limit for this round was this report only, so distilling the surviving mutant is left to the orchestrator.
