# adopt-sdd-ideas Validation

**Date**: 2026-12-09
**Spec**: `.specs/features/adopt-sdd-ideas/spec.md`
**Diff range**: `3fba5a9..d77f63f` (28 Task commits, T1 to T28, branch `feat/integrate-open-spec`)
**Verifier**: independent sub-agent (author ≠ verifier)
**Result**: ✅ PASS

All 34 Scenarios are proven (16 by tests, 18 by inspection), 27 of 27 mutants were killed, and every gate exits 0. Three defects that lie outside every Scenario were confirmed and are listed under "Defects outside every Scenario". They do not change the verdict, but the third one works against a Goal of the Spec and needs a human decision.

---

## Task Completion

| Task | Status | Notes |
| ---- | ------ | ----- |
| T1 to T28 | ✅ Done | 28 commits in `3fba5a9..d77f63f`, one per Task; `tasks.md` has 67 checked boxes and no unchecked one |

---

## Scenario-Anchored Check

One row per Scenario, `test` and `inspect` alike. Test line numbers are those of the assertion. An `inspect` row cites the `file:line` read and a one-sentence reason. Paths that start with `references/` are under `skills/spec-driven/`.

| Scenario | Spec-defined outcome (Then) | `file:line` + assertion | Result |
| -------- | --------------------------- | ----------------------- | ------ |
| XSPEC-01.S1 | exit 0 for a feature with one tested Scenario and one retired Scenario without a test | `tests/test_validate_scenarios.py:89` - `assertEqual(code, 0, out)` on fixtures `base` + `retired-no-test` (spec has DEMO-02.S1 `**Proof**: retired`, no test for it) | ✅ PASS |
| XSPEC-02.S1 | non-zero exit; output names the test and the Scenario ID as retired | `tests/test_validate_scenarios.py:100` - `assertNotEqual(code, 0, out)`; `:101` - `assertRegex(out, r"ERROR .*test_rows_are_exported_as_csv: Scenario DEMO-02\.S1 is retired")` | ✅ PASS |
| XSPEC-04.S1 | both templates offer `## Changes to Earlier Specs` with ID, new text or retired, and reason columns; text says a fully retired criterion is rewritten to say it no longer applies | `skills/spec-driven/references/specify.md:299` and `:492` - both templates hold the section with the header row `ID / New text or retired / Reason` (`:303`, `:496`); `:207` states "A criterion whose Scenarios are all retired is rewritten to say it no longer applies" | ✅ PASS |
| XSPEC-05.S1 | one Task per changed earlier spec; its single commit holds the spec rewrite, the Changed line and the test updates or removals | `skills/spec-driven/references/tasks.md:149` - "write one Task for each earlier spec its rows name ... Its single commit holds the spec rewrite, its `Changed` line and the test updates or removals"; `skills/spec-driven/references/implement.md:120` and `:126` - step 4c repeats the rule and lists the three parts of the one commit | ✅ PASS |
| XSPEC-06.S1 | inspect Scenario retired and restated, never rewritten in place; a retired Scenario returns only through a later row; rules apply to legacy plans; foreign plans never changed | `skills/spec-driven/references/specify.md:213` (inspect: "retired and restated as a Scenario of this feature, never rewritten in place"), `:214` ("returns only through a later feature's row"), `:215` (legacy plan "covered by the same rules"), `:216` (foreign plan "is never changed this way") - each of the four Then steps is stated in its own bullet | ✅ PASS |
| XSPEC-07.S1 | the Verification dimension tells the reviewer to check each row against the earlier spec and the tests that claim the ID | `agents/spec-reviewer.md:49` - under the Verification dimension (`:44`): "check each row against the earlier spec and the tests that claim the ID", with the four soundness conditions at `:50-53` | ✅ PASS |
| DRIFT-01.S1 | non-zero exit; output names feature beta and its Scenario ID as missing a test | `tests/test_validate_scenarios.py:145` - `assertNotEqual(code, 0, out)`; `:146` - `assertRegex(out, r"ERROR Scenario BETA-01\.S1 of feature beta has no test proving it")`, after the test deletes `tests/test_beta.py` and runs `--all` | ✅ PASS |
| DRIFT-01.S2 | exit 0 under `--all` for an inspect-only feature with no validation row | `tests/test_validate_scenarios.py:156` - `assertEqual(code, 0, out)` on `base` + `proof-missing-row` with `--all` (the same fixture exits 1 without `--all`, `:38`) | ✅ PASS |
| DRIFT-02.S1 | exit 0; beta's Scenario listed as a pre-existing warning | `tests/test_validate_scenarios.py:170` - `assertEqual(code, 0, out)`; `:171` - `assertRegex(out, r"WARN  pre-existing.*Scenario BETA-01\.S1 of feature beta has no test proving it")` | ✅ PASS |
| DRIFT-02.S2 | non-zero exit; output names beta's Scenario as missing a test | `tests/test_validate_scenarios.py:184` - `assertNotEqual(code, 0, out)`; `:185` - `assertRegex(out, r"ERROR Scenario BETA-01\.S1 of feature beta has no test proving it")`, test committed at the base and deleted after it | ✅ PASS |
| DRIFT-02.S3 | exit 0; beta's Scenario listed as a pre-existing warning | `tests/test_validate_scenarios.py:196` - `assertEqual(code, 0, out)`; `:197` - `assertRegex(out, r"WARN  pre-existing.*Scenario BETA-01\.S1 text drifted from the spec\n +spec \(beta\):")` | ✅ PASS |
| DRIFT-03.S1 | the Verifier runs `validate_scenarios.py --all --since <base>`; failures become fix Tasks, warnings are listed in validation.md | `skills/spec-driven/references/validate.md:57` (the command), `:59` ("it becomes a fix Task in this feature's fix Ticket"), `:60` ("List it in `validation.md` under the table"); `skills/spec-driven/references/sub-agents.md:101` states the same in the Verifier's step 1 | ✅ PASS |
| DRIFT-04.S1 | exit 0 when beta's own test carries beta's text for the shared ID | `tests/test_validate_scenarios.py:115` - `assertEqual(code, 0, out)` on `same-id-alpha-tested` + `same-id-beta-tested`, run on `beta` | ✅ PASS |
| DRIFT-04.S2 | non-zero exit; output names REV-01.S1 as having no test proving it | `tests/test_validate_scenarios.py:127` - `assertNotEqual(code, 0, out)`; `:128` - `assertRegex(out, r"ERROR Scenario REV-01\.S1 has no test proving it")` | ✅ PASS |
| VERI-01.S1 | non-zero exit; output names the missing `**Verifier**: independent sub-agent` line | `tests/test_validate_state.py:20` - `assertNotEqual(code, 0, out)`; `:21` - `assertRegex(out, r"ERROR demo: .*lacks the line '\*\*Verifier\*\*: independent sub-agent'")`; `:22` - exactly 1 error, so the PASS verdict and the evidence of the fixture are not what fails | ✅ PASS |
| VERI-02.S1 | no same-agent or fresh-eyes fallback in the three files; Execute stops and the feature stays not done | `skills/spec-driven/SKILL.md:161`, `skills/spec-driven/references/sub-agents.md:124`, `skills/spec-driven/references/validate.md:18` - each says Execute stops, says independent verification cannot run, and leaves the feature not done; a search of the three files for fallback, fresh-eyes, same-agent and standalone finds only the sensor's file-copy fallback (`validate.md:103`) and the lessons no-script fallback (`validate.md:217`), neither a verification fallback | ✅ PASS |
| TOOLS-01.S1 | rendered Claude Code frontmatter of both reviewers excludes Edit, NotebookEdit and the sub-agent tool, and disallows none of Read, Grep, Glob, Bash, Write | `tests/test_install.py:154` - exactly one `disallowedTools` line; `:157` - `assertIn(tool, tools, name)` for Edit, NotebookEdit, Agent; `:159` - `assertNotIn(tool, tools, name)` for Read, Grep, Glob, Bash, Write; both agents, real `install.sh` in a sandbox | ✅ PASS |
| TOOLS-02.S1 | both rendered opencode reviewers hold a permissions rule that denies subagent; neither denies edit | `tests/test_install.py:175` - `assertIn({"action": "subagent", "resource": "*", "effect": "deny"}, rules, name)`; `:176` - `assertNotIn("edit", [denied actions], name)` | ✅ PASS |
| SUMM-01.S1 | a Spec Review report opens with both summary sections, two to five sentences each, before the dimension table | `skills/spec-driven/references/finding-format.md:14` and `:18` (both sections placed above `## Dimensions` at `:25`), `:82` ("of two to five sentences each ... before the dimension table"); `agents/spec-reviewer.md:115` tells the reviewer to open the report with them | ✅ PASS |
| SUMM-02.S1 | a Change Review report opens with "What this Change does" before the dimension table | `agents/change-reviewer.md:87` - "Open it with the summary section ... \"What this Change does\", before the dimension table"; `skills/spec-driven/references/finding-format.md:23` and `:82` state the same layout | ✅ PASS |
| SUMM-03.S1 | a summary the human calls wrong is recorded as a Finding that the plan can be misread, and gets a Disposition | `skills/spec-driven/references/review.md:29` - "the reviewer misread the plan, so the plan can be misread. Record that as a Finding ... It gets a Disposition like any other Finding" | ✅ PASS |
| UNCH-01.S1 | both templates offer an optional `## Unchanged Behavior` section with SHALL CONTINUE TO criteria carrying IDs, Scenarios and proof types; written only when the grill settled such a behavior | `skills/spec-driven/references/specify.md:284-297` (Small template) and `:475-488` (Medium and above): the section is marked optional, "Write this section only when the grill settled a behavior", and shows an ID, a Scenario and a `**Proof**` line; `:170` states the rule in prose | ✅ PASS |
| UNCH-02.S1 | non-zero exit; output names the criterion's ID | `tests/test_validate_spec.py:104` - `assertNotEqual(code, 0, out)`; `:105` - `assertRegex(out, r"ERROR .*DEMO-02 has no Scenario")` on a native Small spec whose `## Unchanged Behavior` holds DEMO-02 with no Scenario | ✅ PASS |
| UNCH-03.S1 | the hand-off lists the repro, the root cause, the seam and the behaviors the fix could break, each with a concrete case; each becomes a grill question, never a criterion by default | `skills/diagnosing-bugs/SKILL.md:150-155` - "give it these four things", item 4 "Give each one with a concrete case"; `:168` - "becomes a grill question in Specify, never a criterion by default" | ✅ PASS |
| PBT-01.S1 | both files allow a property-based test as a test proof under the four conditions | `skills/spec-driven/references/standards.md:75-80` - allowed for a Given that ranges over many inputs, with the four numbered conditions (one Scenario, fixed seed, Scenario text in the docstring, the project's own library); `skills/tdd/SKILL.md:41` names the same four | ✅ PASS |
| INTEROP-01.S1 | the Review context lists both files as Repo Standard sources | `tests/test_prep_review.py:258` - `assertRegex(out, r"(?m)^- Repo Standard sources: `\.kiro/steering/tech\.md`, `openspec/config\.yaml`$")` | ✅ PASS |
| INTEROP-02.S1 | the Review context lists `openspec/specs/auth/spec.md` as the current spec for auth | `tests/test_prep_review.py:273` - `assertRegex(out, r"(?m)^- Current spec for `auth`: `openspec/specs/auth/spec\.md`$")` | ✅ PASS |
| INTEROP-02.S2 | the Review context names otp as a new capability with no current spec | `tests/test_prep_review.py:285` - `assertRegex(out, r"(?m)^- New capability `otp`: no current spec$")` | ✅ PASS |
| INTEROP-03.S1 | section 1 lists `.kiro/steering/` and `openspec/config.yaml` among the Repo Standard sources | `skills/spec-driven/references/standards.md:14` - the "Rule files of other planning tools" bullet of section 1 names both | ✅ PASS |
| REQS-01.S1 | the closure gate runs the two checks defined once in the file; a surprising behavior is a question naming the concrete case, never a criterion by default | `skills/spec-driven/references/specify.md:32-37` defines the two checks once; `:232` (gate check 4) runs them and says "Put a surprising behavior to the user as one question that names the concrete case ... never added as a criterion by default" | ✅ PASS |
| REQS-02.S1 | the Verification dimension runs the checks from specify.md; a conflict is a Finding naming the criterion IDs, a surprising behavior a Thought Partnership Finding naming the concrete case | `agents/spec-reviewer.md:56` - under Verification: runs the checks specify.md defines, "a Finding that names both criterion IDs", "a Thought Partnership Finding that names the concrete case" | ✅ PASS |
| CONTEST-01.S1 | a disagreement without evidence the reviewer could have read is not offered as an argument | `skills/spec-driven/references/review.md:33` - "A disagreement you cannot back that way is not offered as an argument" | ✅ PASS |
| CONTEST-02.S1 | the grill step describes the ESCALATE marker; the Grill notes line records contest or escalation | `skills/spec-driven/references/review.md:34` - "mark it `ESCALATE: <what only the human knows>` ... without arguing either side"; `:35` - the Grill notes line records `contest` or `escalation` | ✅ PASS |
| DOC-02.S1 | the spec-driven workflow section of the README describes the four rules | `README.md:126-131` (the Verifier is always a separate sub-agent; Execute stops otherwise), `:136-144` (`--all --since <base>`, errors and warnings), `:151-157` (retired Scenarios and `## Changes to Earlier Specs`), `:159-164` (tool-limited reviewers) - all inside "Spec-driven workflow and reviews" (`:65`) | ✅ PASS |

`validate_scenarios.py adopt-sdd-ideas --root . --since 3fba5a9` (run after this table was written): 0 errors, 0 warnings, 34 of 34 proven. Before the report existed it reported the 18 `inspect` Scenarios as unproven and nothing else.

`validate_scenarios.py --all --root . --since 3fba5a9` (every feature's `test` Scenarios): 0 errors, 50 of 50 `test` Scenarios proven. The same run without `--since` also has 0 errors.

**Warnings from `--all`** (breaks older than the base; they do not block): none.

**Spec-precision gaps**: none. Every `test` Scenario names an exit status and, where it has a second Then step, the names the output must hold.

**Status**: ✅ All Scenarios proven

---

## Discrimination Sensor

Scratch: a temporary `git worktree` of `d77f63f` outside the repository. Each mutation was applied alone, the whole suite (`python3 -m unittest discover -s tests`, 50 tests) was run in the scratch, and the file was restored before the next one. Line numbers are those of the unmutated file.

| Mutation | File:line | Description | Killed? |
| -------- | --------- | ----------- | ------- |
| 1 | `skills/spec-driven/scripts/validate_scenarios.py:193` | retired: removed the skip of retired Scenarios in the missing-proof check | ✅ Killed by XSPEC-01.S1 |
| 2 | `skills/spec-driven/scripts/validate_scenarios.py:153` | retired: flipped `== "retired"` to `!= "retired"` | ✅ Killed by XSPEC-02.S1 and 4 others |
| 3 | `skills/spec-driven/scripts/validate_scenarios.py:154` | retired: removed the "is retired" error | ✅ Killed by XSPEC-02.S1 |
| 4 | `skills/spec-driven/scripts/scenarios_lib.py:37` | retired: the proof line no longer accepts `retired` | ✅ Killed by XSPEC-01.S1, XSPEC-02.S1 |
| 5 | `skills/spec-driven/scripts/validate_scenarios.py:152` | match: a claim is credited to the first feature that defines the ID, not to the one whose text matched | ✅ Killed by DRIFT-04.S1 |
| 6 | `skills/spec-driven/scripts/validate_scenarios.py:201` | match: the per-feature missing check accepts a claim of the same ID from any feature | ✅ Killed by DRIFT-04.S2 |
| 7 | `skills/spec-driven/scripts/validate_scenarios.py:144` | match: tests matched by ID only, text ignored | ✅ Killed by DRIFT-04.S1, DRIFT-02.S3 |
| 8 | `skills/spec-driven/scripts/validate_scenarios.py:167` | `--all`: only the first feature's Scenarios are checked | ✅ Killed by DRIFT-01.S1, DRIFT-02.S1, S2, S3 |
| 9 | `skills/spec-driven/scripts/validate_scenarios.py:166` | `--all`: `inspect` Scenarios are checked too | ✅ Killed by DRIFT-01.S2 |
| 10 | `skills/spec-driven/scripts/validate_scenarios.py:175` | `--all`: the missing-test messages are dropped | ✅ Killed by DRIFT-01.S1, DRIFT-02.S1, S2 |
| 11 | `skills/spec-driven/scripts/validate_scenarios.py:169` | `--since`: base comparison inverted (`not in carried` to `in carried`) | ✅ Killed by DRIFT-02.S1, S2, S3 |
| 12 | `skills/spec-driven/scripts/validate_scenarios.py:169` | `--since`: every break counts as pre-existing when a base is given | ✅ Killed by DRIFT-02.S2 |
| 13 | `skills/spec-driven/scripts/validate_scenarios.py:169` | `--since`: the base is compared by ID alone, not by ID and text | ✅ Killed by DRIFT-02.S3 |
| 14 | `skills/spec-driven/scripts/validate_scenarios.py:173` | `--since`: a drifted test is never pre-existing | ✅ Killed by DRIFT-02.S3 |
| 15 | `skills/spec-driven/scripts/validate_scenarios.py:110` | `--since`: the base commit's test files are not read | ✅ Killed by DRIFT-02.S2 |
| 16 | `skills/spec-driven/scripts/validate_state.py:118` | Verifier line: check removed | ✅ Killed by VERI-01.S1 |
| 17 | `skills/spec-driven/scripts/validate_state.py:118` | Verifier line: check inverted | ✅ Killed by VERI-01.S1 |
| 18 | `render-adapters.js:31` | renderer: Claude Code limit omits `Agent` | ✅ Killed by TOOLS-01.S1 |
| 19 | `render-adapters.js:31` | renderer: Claude Code limit also disallows `Write` | ✅ Killed by TOOLS-01.S1 |
| 20 | `render-adapters.js:76` | renderer: the `disallowedTools` line is not written | ✅ Killed by TOOLS-01.S1 |
| 21 | `render-adapters.js:34` | renderer: the opencode rule has effect `allow` | ✅ Killed by TOOLS-02.S1 |
| 22 | `render-adapters.js:34` | renderer: a second opencode rule denies `edit` | ✅ Killed by TOOLS-02.S1 |
| 23 | `skills/spec-driven/scripts/prep_review.py:53` | prep_review: the `.kiro/steering/*.md` glob is dropped | ✅ Killed by INTEROP-01.S1 |
| 24 | `skills/spec-driven/scripts/prep_review.py:50` | prep_review: `openspec/config.yaml` is dropped | ✅ Killed by INTEROP-01.S1 |
| 25 | `skills/spec-driven/scripts/prep_review.py:359` | prep_review: the current-spec and new-capability lines are swapped | ✅ Killed by INTEROP-02.S1, S2 |
| 26 | `skills/spec-driven/scripts/prep_review.py:356` | prep_review: OpenSpec baselines are never listed | ✅ Killed by INTEROP-02.S1, S2 |
| 27 | `skills/spec-driven/scripts/scenarios_lib.py:151` | spec parser: `## Unchanged Behavior` is not read as a criteria list | ✅ Killed by UNCH-02.S1 |

**Sensor depth**: expanded (27 manual mutations; the Core is `scenarios_lib.py`, `validate_scenarios.py` and `validate_state.py`, 17 of them there)
**Sensor outcome**: 27/27 killed, 0 survived
**Isolation**: `git status --porcelain` of the real tree was empty before the sensor and empty after the scratch worktree was removed (`git worktree list` shows only the main tree). `graphify-out/` was not touched.

---

## Defects outside every Scenario

Three cases the implementers reported were each reproduced in a throwaway repository built from the fixtures. None is a gap against one of the 34 Scenarios. All three are real.

### 1. `validate_tasks.py` fails an earlier feature whose Scenario was retired

- **Reproduced**: fixtures `base` + `retired-no-test`, then `validate_tasks.py demo`: exit 1, `ERROR Scenario DEMO-02.S1 is assigned to no task - nothing will prove it`.
- **Where**: `skills/spec-driven/scripts/validate_tasks.py:267` does not read the Scenario's proof type.
- **Classification**: outside every Scenario. XSPEC-01 names `validate_scenarios.py` only. It works against Goal 1 ("the validators follow") and the first user story ("the validators stay green"): after a Task retires a Scenario and removes it from nothing else, the earlier feature's `tasks.md` no longer passes its own gate. It shows only when `validate_tasks.py` is run again on the earlier feature (for example by `prep_review.py spec` on it).

### 2. A criterion rewritten to "no longer applies" fails `validate_spec.py`

- **Reproduced**: the same repository with criterion DEMO-02 rewritten to "No longer applies: CSV export was removed by later-demo.": `validate_spec.py demo` exits 1, `ERROR L36: DEMO-02 has no SHALL (not testable)`.
- **Where**: `skills/spec-driven/scripts/validate_spec.py:191`, against the rule at `skills/spec-driven/references/specify.md:207` (D-adopt-sdd-ideas.17).
- **Classification**: outside every Scenario. XSPEC-04.S1 only requires that the text states the rule, and it does. The rule and the validator contradict each other: following `specify.md:207` literally makes the earlier spec fail its own gate, unless the rewritten sentence keeps the word SHALL, which the rule does not say.

### 3. Under `--all --since <base>`, a Scenario whose text was edited after the base, with its test left alone, is a warning

- **Reproduced**: fixtures `two-features` + `two-features-beta-test`, commit as the base, then change beta's Then step in `spec.md` (uncommitted, and again committed after the base). `validate_scenarios.py --all --since <base>` exits 0 with `WARN  pre-existing (no test carried it at <base>): ... Scenario BETA-01.S1 text drifted from the spec`. Without `--since`, and with `validate_scenarios.py beta`, the same state is an error.
- **Where**: `skills/spec-driven/scripts/validate_scenarios.py:169` compares the base's tests with the Scenario's current text. No test at the base carried the new text, so the break is classed as older than the base.
- **Classification**: outside every Scenario, and consistent with the letter of DRIFT-02 and of D-adopt-sdd-ideas.31. It contradicts D-adopt-sdd-ideas.14 ("A missing or drifted test that this Change introduced fails verification") and Goal 2 ("No Change passes verification while it breaks another feature's `test` Scenario"): the Change did make this break, by editing the spec. This is the failure the cross-spec flow of this feature invites (a Task rewrites an earlier `test` Scenario and forgets its test), and the Verifier procedure runs only the `--since` form on other features (`skills/spec-driven/references/validate.md:57`), so it would pass as a warning labelled "pre-existing". The Spec defines the rule this way, so the fix starts with a decision by the human: either the rule compares what the base's spec said as well, or the limit is accepted and written down.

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
| Every `test` Scenario has its test; no test exists without a Scenario | ✅ (16 new tests for 16 `test` Scenarios; 0 tests without a Scenario) |
| Every test proves exactly one Scenario - no Unclaimed Tests touched | ✅ |
| Behavior Tests, not Implementation-Coupled | ✅ (each runs the real script or the real `install.sh` on a fixture repository and asserts exit status and output) |
| Repo Standards + Smell Baseline: `.specs/decisions/grill-in-spec-driven.md`, `.specs/decisions/prevent-overengineering.md`, `docs/adr/0001` to `0003` | ✅ |

Not judged here: whether Claude Code, opencode and omp honor the rendered tool limits. The tests prove what `install.sh` writes; the Spec lists the harness behavior as unconfirmed Assumptions.

---

## Edge Cases

The Spec has no `## Edge Cases` section.

---

## Gate Check

- **Gate command**: `bash -n install.sh && node --check render-adapters.js && python3 -m py_compile skills/spec-driven/scripts/*.py && python3 -m unittest discover -s tests && python3 skills/spec-driven/scripts/validate_spec.py adopt-sdd-ideas --root . && python3 skills/spec-driven/scripts/validate_tasks.py adopt-sdd-ideas --root .`
- **Outcome**: 50 tests passed, 0 not passing, 0 skipped; every part exits 0 (`validate_spec.py`: 0 errors, 0 warnings; `validate_tasks.py`: 0 errors, 17 warnings)
- **Test count before feature**: 34 (at `3fba5a9`)
- **Test count after feature**: 50
- **Delta**: +16 new tests, one per `test` Scenario; no test removed, no assertion weakened (the only deleted lines under `tests/` are the docstring and helper signature of `test_validate_scenarios.py` and one `copytree` call in `tests/fixtures.py`)
- **Other validators**: `validate_scenarios.py integrate-skills --root .` exits 0 (83 of 83 proven); `validate_scenarios.py prevent-overengineering --root .` exits 0 (95 of 95 proven)

---

## Fix Plans

No Scenario gap, so no fix Ticket for this round. The three defects above are outside the Scenarios; whether they become Tasks of this feature or of a later one is for the orchestrator and the human to decide.

---

## Requirement Traceability Update

The Verifier edits no file but this one; the orchestrator applies this to `spec.md`.

| Requirement | Previous Status | New Status |
| ----------- | --------------- | ---------- |
| XSPEC-01, -02, -04, -05, -06, -07 | In Tasks | ✅ Verified |
| DRIFT-01, -02, -03, -04 | In Tasks | ✅ Verified |
| VERI-01, -02 | In Tasks | ✅ Verified |
| TOOLS-01, -02 · SUMM-01, -02, -03 | In Tasks | ✅ Verified |
| UNCH-01, -02, -03 · PBT-01 · INTEROP-01, -02, -03 | In Tasks | ✅ Verified |
| REQS-01, -02 · CONTEST-01, -02 · DOC-02 | In Tasks | ✅ Verified |

---

## Summary

**Overall**: ✅ Ready, with three defects outside the Scenarios to decide on

**Spec-anchored check**: 34/34 Scenarios matched the Spec outcome, 0 spec-precision gaps
**Sensor**: 27/27 mutations killed
**Gate**: 50 passed

**What works**: retired Scenarios, matching by ID and text, `--all` and `--all --since`, the Verifier-line gate, the rendered tool limits, the Kiro and OpenSpec lines of the Review context, and the 18 prompt and README rules.

**Issues found**: none against a Scenario. Outside the Scenarios: `validate_tasks.py` does not know `retired`; the "no longer applies" rewrite fails `validate_spec.py`; a spec-side text edit is only a warning under `--all --since`.

**Next steps**: the human decides on the three defects, the third first. `/code-review` is available.

---

## Notes added after Change Review CR1 (2026-12-10, by the orchestrator, not the Verifier)

- Item 1 of "Defects outside every Scenario" (`validate_tasks.py` and a retired Scenario) does not occur in the real flow: a feature whose `tasks.md` names a Scenario that its spec marks `**Proof**: retired` passes `validate_tasks.py` with exit 0. See change-review-1 CR1-F5.
- Items 2 and 3 are fixed by fix Ticket K8 (change-review-1 CR1-F1 to CR1-F4). This report covers the Change up to `d77f63f`; a new Verifier round follows K8.
