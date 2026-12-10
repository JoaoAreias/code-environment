# adopt-sdd-ideas Validation

**Date**: 2026-12-10
**Spec**: `.specs/features/adopt-sdd-ideas/spec.md`
**Diff range**: `3fba5a9..03986e7` (42 commits on branch `feat/integrate-open-spec`: Tasks T1 to T28, fix Ticket K8 with T29 to T31, fix Ticket K9 with T32 and T33, fix Ticket K10 with T34 `2cf7cb9` and T35 `03986e7`, and the planning and report commits between them)
**Verifier**: independent sub-agent (author ≠ verifier)
**Result**: ❌ FAIL

This is round 4, after fix Ticket K10 (T34 and T35), which the human approved after round 3.

- **Round 1** matched all 34 Scenarios of that time, killed 27 of 27 mutants and listed three defects outside every Scenario; Change Review CR1 turned them into Findings CR1-F1 to CR1-F4, which Ticket K8 repaired.
- **Round 2** matched all 32 live Scenarios of that time and failed on two gaps: a surviving mutant (`--all` demanding a test for a `retired` Scenario) and a stale rule in `agents/spec-reviewer.md:51`. Ticket K9 repaired both.
- **Round 3** matched all 33 live Scenarios of that time and failed on one surviving mutant: under `--all`, a test of any feature with the same Scenario ID counted as proof. Ticket K10 repaired it with Scenario DRIFT-04.S3 and its test.

Round 4: all 34 live Scenarios match their Spec outcome, every gate exits 0, and the round 3 gap is closed. The verdict is still negative, because the discrimination sensor left 8 of 54 mutants alive and none of the 8 is equivalent. Two of them (A8 and A15) break what criterion DRIFT-01 states, and one (S4) makes the VERI-01 gate reject every report. The other five change behavior that no criterion states.

Rounds 2, 3 and 4 each found a new survivor in the same few lines because each round drew different mutants. This round swept every line the Change added to the five code files, so the list under Ranked Gaps is meant to be the whole list, not one more sample.

---

## Task Completion

| Task | Status | Notes |
| ---- | ------ | ----- |
| T1 to T28 | ✅ Done | Tickets K1 to K7 |
| T29 to T31 | ✅ Done | Ticket K8 (Fix CR1) |
| T32, T33 | ✅ Done | Ticket K9 (Fix Verifier round 2): `d3b8ebe`, `e2d5746` |
| T34 | ✅ Done | Ticket K10: `2cf7cb9`, Scenario DRIFT-04.S3 and its test; no production code changed |
| T35 | ✅ Done | Ticket K10: `03986e7`, the `--all` help text and `validate.md` section 2 |

`tasks.md` has no unchecked box and its `**Status**` is `Done` (`tasks.md:16`).

---

## Scenario-Anchored Check

One row per live Scenario, `test` and `inspect` alike: 16 by tests, 18 by inspection. The 3 retired Scenarios have no row. Test line numbers are those of the assertions.

| Scenario | Spec-defined outcome (Then) | `file:line` + assertion | Result |
| -------- | --------------------------- | ----------------------- | ------ |
| XSPEC-01.S1 | exit 0 | `tests/test_validate_scenarios.py:89` - `assertEqual(code, 0, out)` after `validate(self, "base", "retired-no-test")` at `:88`, run on `demo`; the fixture spec has DEMO-01.S1 `test` with its test (`tests/fixtures/retired-no-test/.specs/features/demo/spec.md:34`) and DEMO-02.S1 `**Proof**: retired` with none (`:45`) | ✅ PASS |
| XSPEC-01.S2 | exit 0 under `--all` | `tests/test_validate_scenarios.py:99` - `assertEqual(code, 0, out)` after `validate(self, "base", "retired-no-test", args=("--all",))` at `:98`; the same Given as S1 with the flag the When names | ✅ PASS |
| XSPEC-02.S1 | non-zero exit; output names the test and the Scenario ID as retired | `tests/test_validate_scenarios.py:110` - `assertNotEqual(code, 0, out)`; `:111` - `assertRegex(out, r"ERROR .*test_rows_are_exported_as_csv: Scenario DEMO-02\.S1 is retired")`, on fixture `retired-claimed`, whose test carries the retired Scenario's text (`tests/fixtures/retired-claimed/tests/test_demo.py.txt:14-20`) | ✅ PASS |
| XSPEC-04.S1 | both templates offer `## Changes to Earlier Specs` with ID, new text or retired, and reason columns; the text says a fully retired criterion keeps its text | `skills/spec-driven/references/specify.md:299-306` (Small template) and `:492-499` (Medium and above) each hold the section with the header `ID`, `New text or retired`, `Reason`; `:207` says "A criterion whose Scenarios are all retired keeps its text and gets no row", so both Then steps are stated | ✅ PASS |
| XSPEC-05.S1 | one Task per changed earlier spec; its single commit holds the spec rewrite, the Changed line and the test updates or removals | `skills/spec-driven/references/tasks.md:149` - "write one Task for each earlier spec its rows name ... Its single commit holds the spec rewrite, its `Changed` line and the test updates or removals"; `skills/spec-driven/references/implement.md:120-126` - step 4c lists the same three parts and says "The Task's single commit holds all three" | ✅ PASS |
| XSPEC-06.S1 | inspect Scenario retired and restated, never rewritten in place; a retired Scenario returns only through a later row; rules apply to legacy plans; foreign plans never changed this way | `skills/spec-driven/references/specify.md:213` - "retired and restated as a Scenario of this feature, never rewritten in place"; `:214` - "returns only through a later feature's row"; `:215` - a legacy plan "is covered by the same rules"; `:216` - a foreign plan "is never changed this way"; each Then step has its own sentence | ✅ PASS |
| XSPEC-07.S1 | the reviewer checks each row against the earlier spec and the tests that claim the ID | `agents/spec-reviewer.md:49` - under Verification (`:44`): "check each row against the earlier spec and the tests that claim the ID", followed by how to find those tests; the Then step is stated in the dimension the When names | ✅ PASS |
| DRIFT-01.S1 | non-zero exit; output names feature beta and its Scenario ID as missing a test | `tests/test_validate_scenarios.py:168` - `assertNotEqual(code, 0, out)`; `:169` - `assertRegex(out, r"ERROR Scenario BETA-01\.S1 of feature beta has no test proving it")`, after `os.remove` of beta's test at `:166` and a `--all` run at `:167` | ✅ PASS |
| DRIFT-01.S2 | exit 0 | `tests/test_validate_scenarios.py:179` - `assertEqual(code, 0, out)` with `--all` on `base` + `proof-missing-row`: the only Scenario is `inspect` (`tests/fixtures/base/.specs/features/demo/spec.md:55`) and the table has a row for another ID only (`tests/fixtures/proof-missing-row/.specs/features/demo/validation.md:13`) | ✅ PASS |
| DRIFT-01.S3 | non-zero exit; output names beta's Scenario ID as drifted | `tests/test_validate_scenarios.py:191` - `assertNotEqual(code, 0, out)`; `:192` - `assertRegex(out, r"ERROR .*Scenario BETA-01\.S1 text drifted from the spec\n +spec \(beta\):")`, on `two-features` + `two-features-beta-drifted` ("count 4" in the test against "count 3" in the spec) | ✅ PASS |
| DRIFT-03.S1 | the Verifier runs `validate_scenarios.py --all`; each failure becomes a fix Task in the feature's fix Ticket | `skills/spec-driven/references/validate.md:57` - "Then run the cross-feature check: `... validate_scenarios.py --all`"; `:59` - "Each error is a gap ... it becomes a fix Task in this feature's fix Ticket for the round"; `skills/spec-driven/references/sub-agents.md:101` - "It then runs `validate_scenarios.py --all` ... each failure is a gap that becomes a fix Task in the feature's fix Ticket"; both files the Given names state both Then steps | ✅ PASS |
| DRIFT-04.S1 | exit 0 | `tests/test_validate_scenarios.py:125` - `assertEqual(code, 0, out)` on `same-id-alpha-tested` + `same-id-beta-tested`, run on `beta` (`:124`); both specs define REV-01.S1 with different text and each test carries its own | ✅ PASS |
| DRIFT-04.S2 | non-zero exit; output names REV-01.S1 as having no test proving it | `tests/test_validate_scenarios.py:137` - `assertNotEqual(code, 0, out)`; `:138` - `assertRegex(out, r"ERROR Scenario REV-01\.S1 has no test proving it")`, on `same-id-alpha-tested` alone, run on `beta` | ✅ PASS |
| DRIFT-04.S3 | non-zero exit under `--all`; output names REV-01.S1 of feature beta as having no test proving it | `tests/test_validate_scenarios.py:150` - `assertNotEqual(code, 0, out)`; `:151` - `assertRegex(out, r"ERROR Scenario REV-01\.S1 of feature beta has no test proving it")`, after `validate(self, "same-id-alpha-tested", args=("--all",))` at `:149`; only alpha has a test (`tests/fixtures/same-id-alpha-tested/tests/test_alpha.py.txt:8-11`) | ✅ PASS |
| VERI-01.S1 | non-zero exit; output names the missing `**Verifier**: independent sub-agent` line | `tests/test_validate_state.py:20` - `assertNotEqual(code, 0, out)`; `:21` - `assertRegex(out, r"ERROR demo: .*lacks the line '\*\*Verifier\*\*: independent sub-agent'")`; `:22` - `assertIn("validate_state: 1 error(s)", out)`, so the missing line is the only cause; fixture `state-no-verifier-line` has a PASS verdict and `file:line` evidence and no Verifier line | ✅ PASS |
| VERI-02.S1 | no same-agent or fresh-eyes fallback; Execute stops and the feature stays not done | `skills/spec-driven/SKILL.md:161` - "If none can be started for it, Execute stops, says that independent verification cannot run, and leaves the feature not done"; `skills/spec-driven/references/sub-agents.md:124` - "the agent that wrote the code never verifies it ... the feature stays not done"; `skills/spec-driven/references/validate.md:18` - the same, and "never works through this checklist in the Verifier's place"; a search of `skills/`, `agents/` and `README.md` for `fresh-eyes`, `fresh eyes`, `same-agent`, `same agent` and `self-verif` returns nothing, and the `fallback` hits in the three files are the sensor's file-copy method (`validate.md:102`) and the lessons script (`validate.md:216`) | ✅ PASS |
| TOOLS-01.S1 | rendered frontmatter excludes Edit, NotebookEdit and the sub-agent tool; names none of Read, Grep, Glob, Bash, Write as disallowed | `tests/test_install.py:154` - `assertEqual(len(disallowed), 1, lines)`; `:157` - `assertIn(tool, tools, name)` for `Edit`, `NotebookEdit`, `Agent`; `:159` - `assertNotIn(tool, tools, name)` for `Read`, `Grep`, `Glob`, `Bash`, `Write`; both reviewers, after a real `install.sh` run into a sandbox directory (`:149-150`) | ✅ PASS |
| TOOLS-02.S1 | each opencode reviewer holds a permissions rule denying `subagent`; neither denies `edit` | `tests/test_install.py:175` - `assertIn({"action": "subagent", "resource": "*", "effect": "deny"}, rules, name)`; `:176` - `assertNotIn("edit", [rule.get("action") for rule in rules if rule.get("effect") == "deny"], name)`; both reviewers | ✅ PASS |
| SUMM-01.S1 | a Spec Review report opens with both summary sections, two to five sentences each, before the dimension table | `agents/spec-reviewer.md:115` - "Open it with the two summary sections that file describes ... before the dimension table"; `skills/spec-driven/references/finding-format.md:14` and `:18` - the layout puts both sections above `## Dimensions` (`:25`); `:82` - "of two to five sentences each ... after the header lines and before the dimension table" | ✅ PASS |
| SUMM-02.S1 | a Change Review report opens with "What this Change does" before the dimension table | `agents/change-reviewer.md:87` - "Open it with the summary section that file describes, \"What this Change does\", before the dimension table"; `skills/spec-driven/references/finding-format.md:23` and `:82` - one section `## What this Change does` in the same place | ✅ PASS |
| SUMM-03.S1 | a summary the human calls wrong is recorded as a Finding that the plan can be misread, with a Disposition | `skills/spec-driven/references/review.md:29` - "the reviewer misread the plan, so the plan can be misread. Record that as a Finding ... It gets a Disposition like any other Finding", in the steps after a reviewer returns | ✅ PASS |
| UNCH-01.S1 | both templates offer an optional `## Unchanged Behavior` section with SHALL CONTINUE TO criteria carrying IDs, Scenarios and proof types, written only when the grill settled such a behavior | `skills/spec-driven/references/specify.md:284-297` (Small) and `:475-488` (Medium and above) - each has the section, the note "[Optional. Write this section only when the grill settled a behavior ...]", a `SHALL CONTINUE TO` criterion with an ID, a Scenario and a `**Proof**` line; `:170` states the same rule in the process text | ✅ PASS |
| UNCH-02.S1 | non-zero exit; output names the criterion's ID | `tests/test_validate_spec.py:104` - `assertNotEqual(code, 0, out)`; `:105` - `assertRegex(out, r"ERROR .*DEMO-02 has no Scenario")`, on `spec-unchanged-no-scenario` (Small, native; `tests/fixtures/spec-unchanged-no-scenario/.specs/features/demo/spec.md:38` holds one SHALL CONTINUE TO criterion with no Scenario) | ✅ PASS |
| UNCH-03.S1 | the hand-off lists the repro, the root cause, the seam and the behaviors the fix could break, each with a concrete case; each becomes a grill question, never a criterion by default | `skills/diagnosing-bugs/SKILL.md:152-155` - the four inputs; `:155` - "Give each one with a concrete case: the caller or input, and what it produces today"; `:168` - "becomes a grill question in Specify, never a criterion by default" | ✅ PASS |
| PBT-01.S1 | both files allow a property-based test as a `test` proof under the four conditions | `skills/spec-driven/references/standards.md:73-80` - allowed for a Given that ranges over many inputs, with the four numbered conditions (one Scenario, fixed seed, Scenario text in the docstring, the project's own library); `skills/tdd/SKILL.md:41` - the same four conditions in one sentence | ✅ PASS |
| INTEROP-01.S1 | the Review context lists both files as Repo Standard sources | `tests/test_prep_review.py:258` - ``assertRegex(out, r"(?m)^- Repo Standard sources: `\.kiro/steering/tech\.md`, `openspec/config\.yaml`$")``, after a Spec Review preparation of native feature `demo` (`:256`) | ✅ PASS |
| INTEROP-02.S1 | the Review context lists `openspec/specs/auth/spec.md` as the current spec for auth | `tests/test_prep_review.py:273` - ``assertRegex(out, r"(?m)^- Current spec for `auth`: `openspec/specs/auth/spec\.md`$")`` | ✅ PASS |
| INTEROP-02.S2 | the Review context names otp as a new capability with no current spec | `tests/test_prep_review.py:285` - ``assertRegex(out, r"(?m)^- New capability `otp`: no current spec$")`` | ✅ PASS |
| INTEROP-03.S1 | section 1 lists `.kiro/steering/` and `openspec/config.yaml` among the Repo Standard sources | `skills/spec-driven/references/standards.md:14` - "Rule files of other planning tools: `.kiro/steering/` ... and `openspec/config.yaml`", an item of the "Look in" list of section 1 | ✅ PASS |
| REQS-01.S1 | the gate runs the two checks defined once in the file; a surprising behavior is a question naming the concrete case, never a criterion by default | `skills/spec-driven/references/specify.md:32-37` - the list is defined once ("They are defined here once"); `:232` - gate check 4 runs "the two checks defined in \"Requirement-Set Checks\" above" and says "one question that names the concrete case ... never added as a criterion by default" | ✅ PASS |
| REQS-02.S1 | the reviewer runs the checks from `specify.md`; a conflict is a Finding naming the criterion IDs; a surprising behavior is a Thought Partnership Finding naming the concrete case | `agents/spec-reviewer.md:56` - "run the two requirement-set checks that `SD/references/specify.md` defines ... a Finding that names both criterion IDs ... a Thought Partnership Finding that names the concrete case" | ✅ PASS |
| CONTEST-01.S1 | a disagreement without evidence the reviewer could have read is not offered as an argument | `skills/spec-driven/references/review.md:33` - "A disagreement you cannot back that way is not offered as an argument", in the grill step | ✅ PASS |
| CONTEST-02.S1 | the ESCALATE marker is described; the Grill notes line records contest or escalation | `skills/spec-driven/references/review.md:34` - "mark it `ESCALATE: <what only the human knows>` and put it to the human as a question, without arguing either side"; `:35` - the `**Grill notes**:` line "records which of the two it was: `contest` ... or `escalation`" | ✅ PASS |
| DOC-02.S1 | the README describes retired Scenarios, the `--all` check, the independent-only Verifier and the tool-limited reviewers | `README.md:148-154` - a retired Scenario needs no test and no row; `:136-140` - `validate_scenarios.py --all`, an error "whenever the break happened"; `:126-131` - always a separate sub-agent, Execute stops otherwise; `:156-161` - `disallowedTools: Edit, NotebookEdit, Agent` and the opencode `subagent` denial; all four sit in the section "Spec-driven workflow and reviews" (`:65`) | ✅ PASS |

No spec-precision gap: every `test` Scenario names an exit status or an output, and its test asserts that value.

`validate_scenarios.py adopt-sdd-ideas --root . --since 3fba5a9` (run after this table was written): 0 errors, exit 0 - "37 Scenario(s) in adopt-sdd-ideas; 34 proven"

`validate_scenarios.py --all --root .` (every feature's `test` Scenarios): 0 errors, exit 0 - "50 test Scenario(s) in every feature; 50 proven"

`validate_state.py adopt-sdd-ideas --root .` (run after this report was written): exit 1, as it must with this verdict - "validation.md verdict is FAIL"

**Status**: ❌ Gaps present (none in the table; see Ranked Gaps)

### Retired Scenarios

DRIFT-02.S1, .S2 and .S3 carry `**Proof**: retired` and a `**Changed**` line (`spec.md:272-298`). `grep -rn "DRIFT-02" tests/` returns nothing, so no test claims any of them, and the single-feature run reports no retired-claim error.

### Stale wording check

Searched every file under `skills/`, `agents/` and `README.md` for `pre-existing`, `--all --since`, `base commit`, `warning`, `no longer applies` and `retired`:

- A pre-existing warning for `--all`: none. The `pre-existing` hits are about tests and dead code (`skills/spec-driven/SKILL.md:31`, `implement.md:88`, `:95`, `:410`, `coding-principles.md:35`).
- An `--all --since` comparison with a base commit: none. Neither phrase occurs. `validate.md:57` says "the check makes no comparison with an earlier commit".
- Rewriting a fully retired criterion to say it no longer applies: none. The two `no longer applies` hits (`review.md:87`, `skills/domain-modeling/GRILLING-RECORD-FORMAT.md:129`) are the rule for Decisions, which this feature does not change.
- A row required for a fully retired criterion: none. `specify.md:207` says it "gets no row" and `agents/spec-reviewer.md:51` says it "needs no row".

### The round 3 gap

**Closed.** The mutant `unproven = [c for c in checked if c[1] not in {s for _, s in claimed_by}]` at `skills/spec-driven/scripts/validate_scenarios.py:151` is killed by `test_another_features_test_does_not_prove_a_scenario_with_other_text_under_all` (`tests/test_validate_scenarios.py:140-151`, sensor A2). The round 2 mutant is still killed (sensor A1).

---

## Ranked Gaps

Every gap below is a surviving mutant that is not equivalent. Each entry shows the input that tells the mutant from the real code; all inputs were built from the repository's own fixtures in a throwaway directory.

Gaps 1 and 2 break behavior a criterion states. Gaps 3 to 7 break behavior that no criterion states: the code does something on purpose that the Spec never promised, so no test may exist for it today (D-prevent-overengineering.40: no test without a Scenario). For those the human decides whether the behavior gets a Scenario or is accepted as unproven.

### 1. `--all` is only ever tested with the missing test in the last feature, and with one `test` Scenario per feature (DRIFT-01)

- **Where**: `skills/spec-driven/scripts/validate_scenarios.py:151`, `unproven = [c for c in checked if c not in claimed_by]`.
- **Mutant A8**: `c not in claimed_by` → `c[0] not in {f for f, _ in claimed_by}`. A feature with one proven Scenario counts as fully proven. Suite: 50 of 50 pass.
- **Mutant A15**: `checked` → `checked[1:]`. The first Scenario in sort order is never checked. Suite: 50 of 50 pass. (The mirror image `checked[:-1]`, A16, is killed.)
- **Input that tells them apart**: fixture `retired-no-test` with DEMO-02.S1 changed from `retired` to `test`, and a test file that holds only DEMO-02.S1's test, so feature `demo` has two `test` Scenarios and the first has no test. The real code prints `ERROR Scenario DEMO-01.S1 of feature demo has no test proving it` and exits 1. A8 and A15 both exit 0. A15 alone is also told apart by `two-features` + `two-features-beta-test` with alpha's test deleted instead of beta's: real exit 1 naming ALPHA-01.S1, mutant exit 0.
- **Why it matters**: DRIFT-01 says `--all` reports "each one whose test is missing". The usual break is one deleted test in a feature that keeps its other tests; under A8 that break passes the cross-feature check in this repository, where every feature has many `test` Scenarios.
- **Cause**: all `--all` fixtures have features with a single `test` Scenario, and the unproven one always sorts last (`beta`).
- **Fix**: one new Scenario under DRIFT-01 with its test: a feature with two `test` Scenarios where only the second has a test; `--all` exits non-zero and names the first Scenario and its feature. That one test kills both mutants. No production code changes.

### 2. No test runs `validate_state.py` on a report it must accept (VERI-01)

- **Where**: `skills/spec-driven/scripts/validate_state.py:118`.
- **Mutant S4**: the condition `not any(ln.strip().startswith(VERIFIER_LINE) ...)` → `True`. The "lacks the line" error is raised for every report. Suite: 50 of 50 pass.
- **Input that tells them apart**: fixture `state-no-verifier-line` with the line `**Verifier**: independent sub-agent (author ≠ verifier)` added. Real: `validate_state: 0 error(s)`, exit 0. Mutant: the "lacks the line" error, exit 1.
- **Why it matters**: under the mutant the completion gate fails every feature. `tests/test_validate_state.py` holds one test, for the failing side, and `tests/fixtures/base/.specs/features/demo/validation.md` has no Verifier line, so nothing in the suite runs the gate on a good report. By `standards.md` section 3 the test passes under a wrong implementation. In practice the fault would show at the first real PASS report, because the Verifier procedure runs the gate itself.
- **Note**: VERI-01 states only the failing side, so this needs a new Scenario (a report with a PASS verdict, evidence and the line exits 0) and its test. No production code changes.

### 3. `--all --no-missing` (no criterion; `design.md:29` lists the flag)

- **Where**: `validate_scenarios.py:154`. **Mutant A11**: `if check_missing and sid not in unmatched` → `if sid not in unmatched`.
- **Input**: fixture `two-features` (beta has no test), `--all --no-missing`. Real: exit 0. Mutant: `ERROR Scenario BETA-01.S1 of feature beta has no test proving it`, exit 1.

### 4. `--all` with a feature name is a usage error (no criterion; `design.md:29` says "`--all` takes no feature")

- **Where**: `validate_scenarios.py:197-198`. **Mutant A14**: the guard removed.
- **Input**: fixture `base`, `--all demo`. Real: exit 2 with "--all checks every feature: it takes no feature and no --only". Mutant: runs the cross-feature check and exits 0.

### 5. Only a `retired` Scenario makes a claiming test an error (the other side of XSPEC-02)

- **Where**: `validate_scenarios.py:139`. **Mutant P8**: `== "retired"` → `!= "test"`.
- **Input**: fixture `base` plus a test that carries the text of the `inspect` Scenario DEMO-01.S1, run on `demo`. Real: exit 0. Mutant: `ERROR ... Scenario DEMO-01.S1 is retired; remove the test or the claim`, exit 1.

### 6. Under `--all` a drifted Scenario is reported once (no criterion)

- **Where**: `validate_scenarios.py:154`. **Mutant A10**: `and sid not in unmatched` removed.
- **Input**: `two-features` + `two-features-beta-drifted`, `--all`. Real: 1 error (drifted). Mutant: 2 errors (drifted, and "has no test proving it" for the same Scenario). Exit 1 in both; only the output differs.

### 7. The Verifier-line error on a report that is not PASS (VERI-01, outside its Scenario)

- **Where**: `validate_state.py:118`. **Mutant S5**: the line is required only when the verdict is PASS.
- **Input**: fixture `state-no-verifier-line` with the verdict changed so it is no longer PASS. Real: 2 errors (verdict, and the missing line). Mutant: 1 error (verdict). Exit 1 in both; only the output differs.

---

## Discrimination Sensor

Scratch: a temporary worktree outside the repository (`git worktree add --detach <scratchpad>/wt HEAD`). Each mutation was applied alone, the full suite (`python3 -m unittest discover -s tests`, 50 tests) was run in the scratch, and the file was restored before the next. The worktree was removed with `git worktree remove --force`. `git status --porcelain` of the real tree was empty before the sensor and empty after it.

Line numbers are those of `HEAD` (`03986e7`).

| Mutation | File:line | Description | Killed? |
| -------- | --------- | ----------- | ------- |
| A1 | `skills/spec-driven/scripts/validate_scenarios.py:150` | `--all`: `== "test"` → `!= "inspect"`, `retired` Scenarios also need a test (the round 2 survivor) | ✅ Killed by XSPEC-01.S2 |
| A2 | `skills/spec-driven/scripts/validate_scenarios.py:151` | `--all`: a test of any feature with the same ID proves the Scenario (the round 3 survivor) | ✅ Killed by DRIFT-04.S3 |
| A3 | `skills/spec-driven/scripts/validate_scenarios.py:150` | `--all`: `== "test"` → `!= "retired"`, `inspect` Scenarios also need a test | ✅ Killed by DRIFT-01.S2 |
| A4 | `skills/spec-driven/scripts/validate_scenarios.py:151` | `--all`: `unproven = []` | ✅ Killed by DRIFT-01.S1, DRIFT-04.S3 |
| A5 | `skills/spec-driven/scripts/validate_scenarios.py:152` | `--all`: drift errors no longer added | ✅ Killed by DRIFT-01.S3 |
| A6 | `skills/spec-driven/scripts/validate_scenarios.py:153` | `--all`: the missing-test message omits the feature | ✅ Killed by DRIFT-01.S1, DRIFT-04.S3 |
| A7 | `skills/spec-driven/scripts/validate_scenarios.py:154` | `--all`: `sid not in unmatched` → `sid in unmatched` | ✅ Killed by DRIFT-01.S1, DRIFT-04.S3 |
| A8 | `skills/spec-driven/scripts/validate_scenarios.py:151` | `--all`: a feature with any proven Scenario counts as fully proven | ❌ Survived, not equivalent → ranked gap 1 |
| A9 | `skills/spec-driven/scripts/validate_scenarios.py:150` | `--all`: only the first feature that defines an ID is checked (`defs[:1]`) | ✅ Killed by DRIFT-04.S3 |
| A10 | `skills/spec-driven/scripts/validate_scenarios.py:154` | `--all`: a drifted Scenario is also reported as missing | ❌ Survived, not equivalent → ranked gap 6 |
| A11 | `skills/spec-driven/scripts/validate_scenarios.py:154` | `--all`: `--no-missing` ignored | ❌ Survived, not equivalent → ranked gap 3 |
| A12 | `skills/spec-driven/scripts/validate_scenarios.py:151` | `--all`: `not in claimed_by` → `in claimed_by` | ✅ Killed by DRIFT-01.S1, DRIFT-04.S3, XSPEC-01.S2 |
| A13 | `skills/spec-driven/scripts/validate_scenarios.py:149` | `if all_features` → `if not all_features` | ✅ Killed by 9 tests |
| A14 | `skills/spec-driven/scripts/validate_scenarios.py:197` | the usage guard for `--all` with a feature or `--only` removed | ❌ Survived, not equivalent → ranked gap 4 |
| A15 | `skills/spec-driven/scripts/validate_scenarios.py:151` | `--all`: off-by-one, the first checked Scenario is skipped (`checked[1:]`) | ❌ Survived, not equivalent → ranked gap 1 |
| A16 | `skills/spec-driven/scripts/validate_scenarios.py:151` | `--all`: off-by-one, the last checked Scenario is skipped (`checked[:-1]`) | ✅ Killed by DRIFT-01.S1, DRIFT-04.S3 |
| P1 | `skills/spec-driven/scripts/validate_scenarios.py:167` | single feature: a retired Scenario is no longer skipped | ✅ Killed by XSPEC-01.S1 |
| P2 | `skills/spec-driven/scripts/validate_scenarios.py:139` | the retired-claim error is never raised | ✅ Killed by XSPEC-02.S1 |
| P3 | `skills/spec-driven/scripts/validate_scenarios.py:130` | a claim matches by ID only, text ignored | ✅ Killed by DRIFT-01.S3, DRIFT-04.S1 |
| P4 | `skills/spec-driven/scripts/validate_scenarios.py:175` | single feature: a claim by any feature with that ID proves the Scenario | ✅ Killed by DRIFT-04.S2 |
| P5 | `skills/spec-driven/scripts/validate_scenarios.py:140` | the retired-claim message omits the test's location and name | ✅ Killed by XSPEC-02.S1 |
| P6 | `skills/spec-driven/scripts/validate_scenarios.py:138` | a claim is credited to the first feature that defines the ID | ✅ Killed by DRIFT-04.S1 |
| P7 | `skills/spec-driven/scripts/validate_scenarios.py:133` | text that matches no Scenario is no longer handled as drift | ✅ Killed by DRIFT-01.S3 |
| P8 | `skills/spec-driven/scripts/validate_scenarios.py:139` | the retired-claim error is also raised for an `inspect` Scenario | ❌ Survived, not equivalent → ranked gap 5 |
| P9 | `skills/spec-driven/scripts/validate_scenarios.py:167` | single feature: `test` Scenarios are skipped like retired ones | ✅ Killed by DRIFT-04.S2 |
| L1 | `skills/spec-driven/scripts/scenarios_lib.py:37` | `PROOF_RE` no longer reads `retired` | ✅ Killed by XSPEC-01.S1, XSPEC-01.S2, XSPEC-02.S1 |
| L2 | `skills/spec-driven/scripts/scenarios_lib.py:151` | the `## Unchanged Behavior` heading is not parsed | ✅ Killed by UNCH-02.S1 |
| L3 | `skills/spec-driven/scripts/scenarios_lib.py:206` | `load_all_specs` keeps only the first feature per Scenario ID | ✅ Killed by DRIFT-04.S1, DRIFT-04.S3 |
| L4 | `skills/spec-driven/scripts/scenarios_lib.py:200` | `load_all_specs` reads only the first feature folder | ✅ Killed by DRIFT-01.S1, DRIFT-01.S3, DRIFT-04.S1, DRIFT-04.S3 |
| L5 | `skills/spec-driven/scripts/scenarios_lib.py:206` | `load_all_specs` keeps only the last feature per Scenario ID | ✅ Killed by DRIFT-04.S1, .S2, .S3 |
| L6 | `skills/spec-driven/scripts/scenarios_lib.py:126` | `parse_spec` reads `retired` as `test` | ✅ Killed by XSPEC-01.S1, XSPEC-01.S2, XSPEC-02.S1 |
| S1 | `skills/spec-driven/scripts/validate_state.py:118` | the Verifier-line check removed | ✅ Killed by VERI-01.S1 |
| S2 | `skills/spec-driven/scripts/validate_state.py:118` | the Verifier-line check inverted | ✅ Killed by VERI-01.S1 |
| S3 | `skills/spec-driven/scripts/validate_state.py:41` | the required line shortened to `**Verifier**:` | ✅ Killed by VERI-01.S1 (through the asserted message) |
| S4 | `skills/spec-driven/scripts/validate_state.py:118` | the Verifier-line error is always raised | ❌ Survived, not equivalent → ranked gap 2 |
| S5 | `skills/spec-driven/scripts/validate_state.py:118` | the line is required only on a PASS report | ❌ Survived, not equivalent → ranked gap 7 |
| R1 | `render-adapters.js:31` | the Claude Code limit drops `Agent` | ✅ Killed by TOOLS-01.S1 |
| R2 | `render-adapters.js:31` | the Claude Code limit also disallows `Write` | ✅ Killed by TOOLS-01.S1 |
| R3 | `render-adapters.js:76` | the Claude Code limit is not written | ✅ Killed by TOOLS-01.S1 |
| R4 | `render-adapters.js:34` | the opencode rule's effect `deny` → `allow` | ✅ Killed by TOOLS-02.S1 |
| R5 | `render-adapters.js:34` | the opencode rule denies `edit` in place of `subagent` | ✅ Killed by TOOLS-02.S1 |
| R6 | `render-adapters.js:79` | the opencode limit is not written | ✅ Killed by TOOLS-02.S1 |
| R7 | `render-adapters.js:34` | a second opencode rule also denies `edit` | ✅ Killed by TOOLS-02.S1 |
| R8 | `render-adapters.js:31` | the Claude Code limit drops `Edit` | ✅ Killed by TOOLS-01.S1 |
| R9 | `render-adapters.js:49` | `frontmatter` drops the extra lines | ✅ Killed by TOOLS-01.S1, TOOLS-02.S1 |
| Q1 | `skills/spec-driven/scripts/prep_review.py:50` | `openspec/config.yaml` removed from the standard sources | ✅ Killed by INTEROP-01.S1 |
| Q2 | `skills/spec-driven/scripts/prep_review.py:53` | `.kiro/steering/*.md` removed from the standard globs | ✅ Killed by INTEROP-01.S1 |
| Q3 | `skills/spec-driven/scripts/prep_review.py:359` | the current-spec condition flipped | ✅ Killed by INTEROP-02.S1, .S2 |
| Q4 | `skills/spec-driven/scripts/prep_review.py:358` | the baseline is looked up under the change folder | ✅ Killed by INTEROP-02.S1, .S2 |
| Q5 | `skills/spec-driven/scripts/prep_review.py:356` | OpenSpec baselines are never listed | ✅ Killed by INTEROP-02.S1, .S2 |
| Q6 | `skills/spec-driven/scripts/prep_review.py:357` | capabilities are read from the change root, not its `specs/` folder | ✅ Killed by INTEROP-02.S1, .S2 |
| F1 | `tests/fixtures.py:32` | sample tests keep the `.txt` suffix | ✅ Killed by 6 tests (XSPEC-01.S1, .S2, XSPEC-02.S1, DRIFT-01.S1, .S3, DRIFT-04.S1) |
| F2 | `tests/fixtures.py:32` | the suffix strip also removes `.py` | ✅ Killed by the same 6 tests |
| F3 | `tests/fixtures.py:32` | every `.txt` fixture loses its suffix, not only `.py.txt` | ✅ Killed by `test_colliding_slugs_keep_separate_histories` |

**Sensor depth**: expanded (54 mutations; 16 on the `--all` path, 9 on the per-feature path, 6 on `scenarios_lib.py`, 5 on `validate_state.py`, 9 on `render-adapters.js`, 6 on `prep_review.py`, 3 on `tests/fixtures.py`)
**Sensor outcome**: 46 of 54 killed, 8 survived, 0 equivalent - ❌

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
| Every `test` Scenario has its test; no test exists without a Scenario | ✅ (50 tests, 50 claimed `test` Scenarios across the three features) |
| Every test proves exactly one Scenario - no Unclaimed Tests touched | ✅ (`--since 3fba5a9` reports none) |
| Behavior Tests, not Implementation-Coupled | ✅ (each runs the real script or the real `install.sh` in a throwaway directory and asserts exit status and output; none fakes code its Scenario includes) |
| Repo Standards + Smell Baseline: `.specs/decisions/adopt-sdd-ideas.md` | ✅ |

By the first question of `standards.md` section 3 ("would the test still pass under a plausible wrong implementation?"), two groups of tests are weak: the `--all` tests for the wrong implementations A8 and A15, and the one `validate_state.py` test for S4. Those are ranked gaps 1 and 2.

---

## Edge Cases

The Spec has no `## Edge Cases` section.

---

## Gate Check

- **Gate command**: `python3 -m unittest discover -s tests`
- **Outcome**: 50 passed, 0 failed, 0 skipped
- **Test count before feature**: 34 (test functions in `tests/` at `3fba5a9`)
- **Test count after feature**: 50
- **Delta**: +16, one per `test` Scenario of this feature
- `validate_scenarios.py --all --root .`: exit 0, 0 errors, 50 `test` Scenarios, 50 proven
- `validate_scenarios.py integrate-skills --root .`: exit 0, 83 Scenarios, 83 proven
- `validate_scenarios.py prevent-overengineering --root .`: exit 0, 95 Scenarios, 95 proven
- `validate_spec.py adopt-sdd-ideas --root .`: exit 0, 0 errors, 0 warnings
- `validate_tasks.py adopt-sdd-ideas --root .`: exit 0, 0 errors, 21 warnings
- `bash -n install.sh` and `node --check render-adapters.js`: exit 0

---

## Defects outside every Scenario

### 1. An unresolvable `--since` ref is accepted in silence and switches the Unclaimed-Test check off (rounds 2 and 3) - still open

- **Reproduction**: `python3 skills/spec-driven/scripts/validate_scenarios.py --all --since nope --root .` on this repository exits 0 and prints no message about the ref.
- **Where**: `skills/spec-driven/scripts/scenarios_lib.py:315` - `changed_lines` ignores the return code of `git diff`. The line is older than this Change, so it is not a regression.

### 2. Two descriptions lagged behind the code (rounds 2 and 3) - closed

- `skills/spec-driven/scripts/validate_scenarios.py:38-40` now reads "for a missing or drifted test ... `retired` ones need no proof".
- `skills/spec-driven/references/validate.md:37` now names `retired` and says such a Scenario "needs no proof and gets no row".

### 3. The fix Ticket for round 2 was named after round 1 (round 3) - closed

- `.specs/features/adopt-sdd-ideas/tasks.md:94` now reads `### K9: Fix Verifier round 2`. The message of commit `bccfc8e` still says "round 1"; a commit message is not rewritten.

### 4. The three defects round 1 listed - closed

- They became Findings CR1-F1 to CR1-F4 of `change-review-1.md`, and Ticket K8 repaired them: `run` makes no comparison with a base commit (`validate_scenarios.py:113`, `:149-157`), DRIFT-02.S1 to .S3 are retired, and a fully retired criterion keeps its text (`specify.md:207`).

### 5. A drifted test hides a missing test of another feature that uses the same Scenario ID (new) - open

- **Reproduction**: fixture `same-id-alpha-tested` with alpha's test text changed ("Then it lists three reviews"). `--all` and a run on `beta` both print only the drift error for alpha's test. Neither says that beta's REV-01.S1 has no test, although it has none.
- **Where**: `validate_scenarios.py:148` builds `unmatched` from Scenario IDs alone, and `:154` and `:175` skip the missing-test error for any Scenario whose ID is in it, whichever feature owns it.
- **Effect**: small. The run still exits 1, and the missing test is reported once the drift is repaired.

---

## Fix Plans

**Fix Ticket for this round**: not written by the Verifier. This was a fourth round, past the 3-round bound of `validate.md` section 8, so the gaps go to the user, who decides whether a further fix Ticket is written (`K11: Fix Verifier round 4` · Blocked by: K10 · Covers: DRIFT-01 and VERI-01 with new Scenarios).

### Fix 1: `--all` is not proven to check every Scenario of a feature (ranked gap 1)

- **Root cause**: the Spec has no Scenario for a feature with more than one `test` Scenario under `--all`, or for a missing test in a feature that does not sort last.
- **Fix task**: add one Scenario under DRIFT-01 and its test: a feature with two `test` Scenarios where only the second has a test; `--all` exits non-zero and names the first Scenario and its feature. No production code changes.
- **Priority**: Major

### Fix 2: `validate_state.py` is not proven to accept a good report (ranked gap 2)

- **Root cause**: VERI-01 has one Scenario, for the failing side.
- **Fix task**: add one Scenario under VERI-01 and its test: a report with a PASS verdict, `file:line` evidence and the Verifier line exits 0. No production code changes.
- **Priority**: Major

### Fix 3: behaviors no criterion states (ranked gaps 3 to 7)

- **Root cause**: the code handles `--all --no-missing`, `--all` with a feature name, a test that claims an `inspect` Scenario, the single report of a drifted Scenario, and the Verifier line on a report that is not PASS, and the Spec promises none of them.
- **Fix task**: a decision for the human, per behavior: write a Scenario and its test, or accept it as unproven. Gaps 6 and 7 change only the number of error lines, never the exit status.
- **Priority**: Minor

---

## Requirement Traceability Update

No status changes: all 29 requirements stay Verified by their Scenarios. The gaps are missing proofs, not unmet Then steps.

---

## Summary

**Overall**: ❌ Not Ready

**Spec-anchored check**: 34/34 live Scenarios matched the Spec outcome; 0 spec-precision gaps
**Sensor**: 46/54 mutations killed, 8 survived, none equivalent
**Gate**: 50 passed, 0 failed

**What works**: the round 2 and round 3 gaps are closed; retired handling, matching by ID and text on both paths, the Verifier-line gate's failing side, the tool limits, the `prep_review.py` additions and the fixture suffix handling are proven by tests that kill their mutants; the 18 prompt and documentation Scenarios are stated in their files, with no stale wording left.

**Issues found**: ranked gaps 1 to 7 above. Two new Scenarios with one test each close gaps 1 and 2; gaps 3 to 7 need a decision first.

**Next steps**: the orchestrator escalates to the user. No lesson was recorded by this run: the Verifier's write limit for this round was this report only, so distilling the surviving mutants is left to the orchestrator.
