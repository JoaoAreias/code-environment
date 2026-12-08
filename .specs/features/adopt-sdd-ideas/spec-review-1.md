# Spec Review SR1 · adopt-sdd-ideas

- **Reviewed**: commit `80d18bc`
- **Inputs read**: spec.md, design.md, tasks.md, `.specs/decisions/adopt-sdd-ideas.md` (in full: Context, Session path Q1 to Q19, both shared-understanding checks, the Design question, D-adopt-sdd-ideas.1 to .33, Consequences, Related), `.specs/decisions/summary.md` (index is consistent with the folder: three records, three rows), `.specs/decisions/grill-in-spec-driven.md` (D-grill-in-spec-driven.7, .15, .20, .38, .42 read; the rest searched by keyword for the Verifier fallback, tool limits and fixtures), `.specs/decisions/prevent-overengineering.md` (D-prevent-overengineering.2, .5, .25, .26, .34, .40 read; the rest searched by keyword), `docs/adr/0003-one-source-generated-harness-adapters.md` (searched for tool limits; legacy), `CONTEXT.md`. No `CONTEXT-MAP.md`, no `.specs/STATE.md`, no `context.md` for this feature. `docs/adr/0001` and `0002` were not opened; the plan's use of them was not in question.
- **Outside sources**: `docs/research/sdd-comparison.md` (the source of the ten items, cited by the record); `https://opencode.ai/docs/agents/` fetched 2026-12-08 to re-check D-adopt-sdd-ideas.30. Discovery found no planning material from other flows.
- **Evidence**: graph refreshed 2026-12-08 14:20 (1972 nodes, 2478 edges) · Sonar: not used in a Spec Review · Structural checks: `validate_spec.py` 0 errors, `validate_tasks.py` 0 errors and 17 granularity warnings · `validate_scenarios.py` run on `integrate-skills` and `prevent-overengineering`: 0 errors each
- **Reviewer Lessons applied**: none

## Dimensions

| Dimension | Status | Findings |
| --- | --- | --- |
| Functional Correctness | not assessable (nothing built yet) | 0 |
| Practical Judgment | assessed | 0 |
| Thought Partnership | assessed | 2 |
| Verification | assessed | 3 |
| Engineering Craft | assessed | 0 |
| Truthful Reporting | assessed | 1 |
| Communication | assessed | 2 |
| Production Risk | assessed | 0 |
| Simplicity | assessed | 0 |

Notes on the dimensions with no Finding:

- **Practical Judgment**: not a Redundant Feature. `graph_queries.py symbols --match drift,verifier,independent,retired,retire,allowlist,disallowed,permission,steering,openspec,kiro,property,escalate,paraphrase,summary,baseline,unchanged` returned only `script_summary` (`prep_review.py:178`), which is unrelated. `rg` for `disallowedTools`, `permissions`, `.kiro`, `openspec` in the code found only the research note and ADR 0003. Every item extends the function the plan names.
- **Truthful Reporting**: the line citations in `## Existing Capabilities`, the design's reuse table and the record's Context were re-checked and hold (`scenarios_lib.py:35`, `:189-202`, `:287`, `:301`; `validate_scenarios.py:119-128`, `:137-150`; `validate_state.py:95-115`; `validate.md:242`; `SKILL.md:161`; `sub-agents.md:124`; `implement.md:98`; `render-adapters.js:41`, `:62-75`; `prep_review.py:48-53`, `:333`). `load_all_specs` has one caller. The counts hold: 178 Scenarios on `main`, 144 `inspect` and 34 `test`. The opencode docs confirm the `permissions` list, the `subagent` action and that `edit` covers write and patch.
- **Simplicity**: every criterion traces to a Session-path answer; the two additions the agent had made on its own (XSPEC-03, PBT-02) were already removed in the re-grill.

## Previous run

First run.

## Findings

### SR1-F1 · Sample tests under `tests/fixtures/` will be read as this repository's own tests
- **Dimension**: Verification · **Severity**: Major · **Confidence**: high
- **Where**: tasks.md:30 (fixture rule), tasks.md T1, T2, T4, T5, T6 (`fixture under tests/fixtures/`); design.md reuse table row "Test fixtures ... new case folders only"; Scenarios `XSPEC-01.S1`, `XSPEC-02.S1`, `DRIFT-01.S1`, `DRIFT-02.S1`, `DRIFT-02.S2`, `DRIFT-04.S1`, `DRIFT-04.S2`; spec.md Success Criteria line 611
- **Problem**: Seven `test` Scenarios need a fixture repository that holds sample test files claiming sample Scenarios. The plan stores them under `tests/fixtures/<case>/` and copies them in unchanged. In this repository those files are themselves picked up as tests, so every run of `validate_scenarios.py` here reports them, and the plan does not say how that is avoided.
- **Evidence**:
  - tasks.md:30: "sample specs, tests and reports are files under `tests/fixtures/<case>/`, copied in by `tests/fixtures.py`". design.md: "Test fixtures | ... `build_repo` | Reuse | new case folders only".
  - `scenarios_lib.py:43-48` `TEST_PATH_RE` matches any path under `tests/`; I ran `is_test_path('tests/fixtures/retired/tests/test_demo.py')` and it returns `True`.
  - `validate_scenarios.py:104` scans every tracked file that passes `is_test_path`, for whatever feature is being checked; `:119-121` raises `Scenario <id> is not defined in any spec` for a claimed ID this repository's specs do not define, and `:125-128` raises a drift error when the ID exists with other text. The `DRIFT-04` fixtures use `REV-01.S1`, which `integrate-skills/spec.md:579` defines.
  - Today no fixture holds a code file: `git ls-files tests/fixtures | rg -v '\.md$'` lists only `source.txt`. D-grill-in-spec-driven.38 covers "Fixture specs, tasks and validation files ... as `.md` files"; sample tests were never needed before.
- **Failure scenario**: T1 adds `tests/fixtures/<case>/tests/test_demo.py` claiming `DEMO-01.S1`. From that commit on, the Full gate of every Task, the Verifier's run and `validate_scenarios.py --all` fail in this repository with "not defined in any spec", so the Success Criterion "`--all` exits 0 on this repository" cannot hold. The same files also count as "a test at the base claimed the ID" for D-adopt-sdd-ideas.31.
- **Recommendation**: Decide in the plan how a sample test reaches the fixture repository without being a test here, and state it in the fixture rule of tasks.md. The need is the Success Criterion at spec.md:611 and the gates of T1 to T6. The smallest option I see: store sample tests under a name `is_test_path` rejects (for example `test_demo.py.txt`) and have `build_repo` drop the suffix when it copies; that changes `tests/fixtures.py`, so the reuse-table row is then "Extend", not "new case folders only".
- **Would change my mind**: a way to hold a sample test under `tests/fixtures/` that `is_test_path` rejects here and accepts in the fixture repository with `build_repo` unchanged.
- **Disposition**: accept
- **Grill notes**: contest not possible: `is_test_path` accepts any code file under `tests/`, and no fixture holds a code file today. The user chose to store sample tests with a `.txt` suffix that `build_repo` drops.

### SR1-F2 · The Full gate passes when the Task's Scenario has no test
- **Dimension**: Verification · **Severity**: Major · **Confidence**: high
- **Where**: tasks.md:39 (Gate Check Commands, Full); every Task with `Gate: full` (T1 to T7, T14, T15, T25, T26)
- **Problem**: The Full gate runs `validate_scenarios.py adopt-sdd-ideas --root . --no-missing --only <IDs>`. `--no-missing` switches off the only check `--only` narrows, so the command never fails for a Scenario that has no test. The Tasks' "Done when: ... proven by one test per Scenario" is then not checked by any gate.
- **Evidence**:
  - `validate_scenarios.py:140` `if check_missing:` wraps the whole loop over `wanted` (`:142-150`); `:170` passes `not args.no_missing`. With `--no-missing`, `--only` only produces the "names an ID the spec does not define" error (`:137-138`).
  - `references/implement.md:124` gives the per-Task command as `validate_scenarios.py <feature> --only <this task's test Scenario IDs> --since HEAD`, with no `--no-missing`, and says "The command fails when a `test` Scenario has no test".
  - The gate also omits `--since HEAD`, so a test the Task touched that claims no Scenario is not reported (`validate_scenarios.py:129-132`).
- **Failure scenario**: T5 implements `--all` and adds one test for `DRIFT-01.S1` but none for `DRIFT-01.S2`. `unittest` passes, the gate exits 0, the Task is committed as done, and the gap shows only at the Verifier, as a fix round.
- **Recommendation**: Remove `--no-missing` from the Full gate and use the command `implement.md:124` already defines (`--only <IDs> --since HEAD`).
- **Would change my mind**: a run of `validate_scenarios.py <feature> --no-missing --only <ID>` that exits non-zero because `<ID>` has no test.
- **Disposition**: accept
- **Grill notes**: contest not possible: the missing-test loop sits behind `check_missing`, so `--no-missing --only` checks nothing about the Task. The gate takes the command `implement.md` defines.

### SR1-F3 · D-adopt-sdd-ideas.31 lets a break that predates the Change block it, against the answer to Q14
- **Dimension**: Truthful Reporting · **Severity**: Major · **Confidence**: high
- **Where**: `.specs/decisions/adopt-sdd-ideas.md` Q14 and D-adopt-sdd-ideas.14 (user), D-adopt-sdd-ideas.31 (agent, Design), D-adopt-sdd-ideas.23 (user); spec.md `DRIFT-01`, `DRIFT-02`; design.md `run(...)` description
- **Problem**: The user decided that only a break the Change introduced blocks, for missing and for drifted tests. The Design Decision that implements it departs from that in two cases, and `DRIFT-02` states the user's rule while the design builds the other one.
- **Evidence**:
  - D-adopt-sdd-ideas.14: "A missing or drifted test that this Change introduced fails verification ...; one already present at the base is listed in `validation.md` as a warning and does not block." `DRIFT-02`: "SHALL fail only on breaks introduced after `<base>`"; `DRIFT-01` defines a break as a test that "is missing or whose text drifted".
  - D-adopt-sdd-ideas.31: "Drifted text is reported as today, for every test in the tree", with the trade-off "a test that was already drifted at the base still fails". That is a break present at the base that blocks.
  - D-adopt-sdd-ideas.31 decides "missing" by whether "a test at `<base>` claimed that Scenario's ID", through "one `git grep`". D-adopt-sdd-ideas.23 says an ID no longer names one Scenario: "a reader needs the feature as well". When alpha and beta both define `REV-01.S1` as `test` and only alpha ever had a test, the base holds a claim of that ID, so beta's long-missing test is reported as a break this Change made.
  - No Scenario covers drifted text under `--all` or `--since`: `DRIFT-01.S1`, `DRIFT-02.S1` and `DRIFT-02.S2` all use a deleted test file.
- **Failure scenario**: A teammate's merge leaves one test of feature beta with drifted text. Every later feature's Verifier run of `--all --since <base>` fails on it, although the Change did not touch it, which is the freeze option (b) of Q14 that the user rejected.
- **Recommendation**: Put the choice to the user, because D-adopt-sdd-ideas.31 is `Decided by: agent` and changes what blocks a Change. Either rewrite D-adopt-sdd-ideas.31 so the base comparison uses the ID and the text (the rule D-adopt-sdd-ideas.23 already sets) and covers drifted tests as D-adopt-sdd-ideas.14 says, or narrow D-adopt-sdd-ideas.14 and `DRIFT-02` to missing tests only and say that pre-existing drift blocks. The second option removes nothing from the code but makes the Spec true.
- **Would change my mind**: a line in the Session path or in D-adopt-sdd-ideas.14 where the user accepted that a test already drifted at the base blocks a later Change.
- **Disposition**: accept
- **Grill notes**: the agent confirmed both points; its one counter-fact (pre-existing drift already blocks every run today, `validate_scenarios.py:119-128`) does not change what the user decided. The user handed the remaining Findings to the agent; it took fix (a): with `--since`, a missing or drifted test fails only when the base held a test carrying that ID and text.

### SR1-F4 · Nothing proves an earlier `inspect` Scenario after a later feature rewrites it
- **Dimension**: Thought Partnership · **Severity**: Major · **Confidence**: high
- **Where**: `.specs/decisions/adopt-sdd-ideas.md` Q2, Q4, Q5, D-adopt-sdd-ideas.2, .4, .5; spec.md `XSPEC-05`, `DRIFT-01`, `DRIFT-03`; spec.md Problem Statement (Core)
- **Problem**: The plan says what happens to the tests of a changed earlier Scenario: they are updated in the same commit, and `--all` checks them. It says nothing about a changed earlier Scenario whose proof type is `inspect`. Its proof is a PASS row in the earlier feature's `validation.md`, written for the old text, and no step of the later feature re-reads it. The Session path never asked this branch, and it bears on the Core ("keeping Scenarios true and proven").
- **Evidence**:
  - `XSPEC-05` and D-adopt-sdd-ideas.4: the cross-spec Task "rewrites the earlier `spec.md` with the `Changed` line and updates or removes the affected tests". No mention of `validation.md`.
  - `DRIFT-01.S2` and D-adopt-sdd-ideas.5: `--all` skips `inspect` Scenarios. The later feature's Verifier checks only its own feature's Scenarios (`sub-agents.md:101`, `validate.md:54`).
  - `validate_scenarios.py:82-93` accepts an `inspect` Scenario when its feature's `validation.md` has exactly one PASS row for the ID, whatever text the row was written for.
  - 144 of this repository's 178 Scenarios are `inspect` (50 in `integrate-skills`, 94 in `prevent-overengineering`). The plan's own motivating case, `GRILL-10.S1`, is `inspect` (`integrate-skills/spec.md:300-307`), with its PASS row at `integrate-skills/validation.md:44`.
  - D-adopt-sdd-ideas.5 accepted that `inspect` Scenarios "can drift unseen on later Changes". That is a different case: there the files move under an unchanged Scenario. Here the Scenario's text itself is changed by a reviewed plan.
- **Failure scenario**: A later feature rewrites `integrate-skills` Scenario `GRILL-10.S1` to new Then steps. The cross-spec Task edits `spec.md`; `integrate-skills/validation.md:44` still says PASS and cites `specify.md:115-121` for the old steps. `validate_scenarios.py integrate-skills` exits 0, `--all` skips it, and the later feature's Verifier never reads it. The Spec now states a promise nobody checked against the files.
- **Recommendation**: Ask the user to grill this case. The options I see: the later feature's Verifier inspects each rewritten earlier `inspect` Scenario and replaces its row in the earlier `validation.md`; or the later feature restates the behavior as a Scenario of its own, so its own Verifier proves it, and only retires the earlier one; or the risk is accepted and recorded as a Decision.
- **Would change my mind**: a Session-path answer or Decision that says who proves a rewritten `inspect` Scenario, or that accepts leaving the old PASS row.
- **Disposition**: accept
- **Grill notes**: ESCALATE was not needed: the case is decidable from the record. Decided by the agent under the user's hand-over: a later feature does not rewrite an earlier `inspect` Scenario in place; it retires it and states the new behavior as a Scenario of its own, which its own Verifier proves.

### SR1-F5 · On opencode the reviewers keep their edit tools, and the narrower rule that would remove them was not offered
- **Dimension**: Thought Partnership · **Severity**: Major · **Confidence**: medium
- **Where**: `.specs/decisions/adopt-sdd-ideas.md` Q7 and D-adopt-sdd-ideas.7 (user), D-adopt-sdd-ideas.20, .29, .30 (agent); spec.md `TOOLS-02`, Assumptions row 1
- **Problem**: The user chose that both rendered reviewers lose their file-editing tools, on both harnesses. D-adopt-sdd-ideas.30, decided by the agent in Design, keeps them on opencode and leaves edits "to the prompt rule", which is what exists today. Its reason is that `edit` also covers write and the reviewer must write its report. The opencode docs the Decision cites describe rules with a `resource` pattern, so denying `edit` everywhere except the report paths looks possible, and that option does not appear in the record. Separately, the Claude Code file is also what omp reads, and no Decision or assumption says whether omp accepts `disallowedTools`.
- **Evidence**:
  - D-adopt-sdd-ideas.7 Choice: "`render-adapters.js` renders both reviewer agents, for Claude Code and opencode, without file-editing tools". `TOOLS-02`: "SHALL deny the `subagent` action and SHALL leave file edits to the prompt rule".
  - `https://opencode.ai/docs/agents/` (fetched 2026-12-08): `permissions` is "an ordered list of matching rules" with `action`, `resource`, `effect`; resources take wildcards (example `{ "action": "read", "resource": "src/**", "effect": "allow" }`); "The last matching rule wins, so put broad rules before exceptions." The page shows no `edit` rule with a path, which is why confidence is medium.
  - The report paths are fixed: `.specs/features/<feature>/spec-review-<n>.md`, `change-review-<n>.md` and `.specs/reviews/<slug>/` (`finding-format.md`, "The report path").
  - `render-adapters.js:9`: "agents/<name>.md -> <claude-dir>/agents/<name>.md (Claude Code; omp reads it too)". The record's Context: "Everything must keep working in Claude Code, opencode and omp". D-adopt-sdd-ideas.29 cites only the Claude Code docs.
  - The Assumptions table calls opencode the harness used "at work", so this is the harness where reviews of shared repositories run.
- **Failure scenario**: An opencode reviewer applies a small "fix" to `spec.md` with its edit tool while reviewing. Nothing in the rendered agent stops it; only the post-review `git status` check (`review.md:112`) notices, after the fact, exactly as today.
- **Recommendation**: Put D-adopt-sdd-ideas.30 to the user with the path-scoped option beside it: deny `edit` for `*`, then allow it for the report paths. If the user keeps the current choice, D-adopt-sdd-ideas.7 should be rewritten to say opencode reviewers keep edit tools, so the user-decided text and `TOOLS-02` agree. Also state, as an assumption or a checked fact, what omp does with `disallowedTools`.
- **Would change my mind**: an opencode v2 run showing that an `edit` rule ignores its `resource` pattern, or a line in the Session path where the user accepted edit tools staying on opencode after seeing the path-scoped option.
- **Disposition**: accept
- **Grill notes**: contest, partly: the opencode docs read on 2026-12-08 show no `edit` rule with a path, so the path-scoped rule is unverified. Decided by the agent under the user's hand-over: D-adopt-sdd-ideas.7 is rewritten to say opencode reviewers keep their edit tool, the path-scoped rule becomes a deferred Out of Scope row, and omp reading `disallowedTools` is logged as an assumption.

### SR1-F6 · `TOOLS-02.S1` can only be set up on a machine that has opencode installed
- **Dimension**: Verification · **Severity**: Minor · **Confidence**: high
- **Where**: spec.md Scenario `TOOLS-02.S1`; tasks.md T15
- **Problem**: The Given is "a fresh OPENCODE_CONFIG_DIR with opencode on PATH". Whether `opencode` is on PATH is a fact of the machine, not of the fixture, so the test passes or fails by where it runs unless it plants a fake binary.
- **Evidence**:
  - `install.sh:71`: `if command -v opencode >/dev/null 2>&1 || [ -d "$OPENCODE_DIR" ]; then` renders opencode when the binary is found or when the config directory exists.
  - `tests/test_install.py:37` sets `OPENCODE_CONFIG_DIR` to a path under the temp directory that is never created, and inherits the caller's PATH.
  - D-grill-in-spec-driven.38 accepted that the tests need graphify; it says nothing of opencode.
- **Failure scenario**: The suite runs on a machine without opencode. `install.sh` skips the opencode agents, the files `TOOLS-02.S1` reads do not exist, and the test fails although the renderer is correct.
- **Recommendation**: Reword the Given to the branch a test can create anywhere: "Given an existing OPENCODE_CONFIG_DIR". This changes a Given and adds nothing.
- **Would change my mind**: a statement in the plan that the suite is only ever run where opencode is installed.
- **Disposition**: accept
- **Grill notes**: contest not possible: `install.sh:71` renders opencode when the config directory exists. The Given becomes "an existing OPENCODE_CONFIG_DIR".

### SR1-F7 · D-adopt-sdd-ideas.25 lets one test prove two Scenarios, which `CONTEXT.md` says cannot happen
- **Dimension**: Communication · **Severity**: Minor · **Confidence**: high
- **Where**: `.specs/decisions/adopt-sdd-ideas.md` D-adopt-sdd-ideas.25 (agent, binds project); `CONTEXT.md` Relationships, third entry; spec.md `XSPEC-02`, `DRIFT-04`
- **Problem**: D-adopt-sdd-ideas.25 settles two rules: one test proves both Scenarios when two features share an ID and its text, and a test fails for claiming a retired Scenario only when its text matches. The first contradicts a Relationship in `CONTEXT.md`, which the record's Related section does not list as changed. Neither rule has a Scenario, so nothing in the plan would show whether the built validator follows them.
- **Evidence**:
  - D-adopt-sdd-ideas.25: "when two features define a Scenario with the same ID and the same text, one test carrying that text proves both."
  - `CONTEXT.md`: "Each `test` **Scenario** is proven by exactly one **Behavior Test**, and each **Behavior Test** proves exactly one **Scenario**".
  - `XSPEC-02.S1` Given: "a feature whose retired Scenario is still claimed by a test"; it does not say whether the test's text matches. `DRIFT-04.S1` and `.S2` both use "different text".
- **Failure scenario**: A reader of `CONTEXT.md` builds or reviews on the rule that a test proves exactly one Scenario and reports the shared proof as an error, or the implementer of T4 picks either behavior for the same-text case and no test notices.
- **Recommendation**: Either correct the `CONTEXT.md` Relationship to say "within its Spec" (the need is the rule that `CONTEXT.md` holds what the session settled), or drop the same-text rule from D-adopt-sdd-ideas.25 and leave that case undecided until it occurs. The second removes a rule nobody asked for.
- **Would change my mind**: a `CONTEXT.md` entry that already limits the one-test-one-Scenario Relationship to a single Spec.
- **Disposition**: accept
- **Grill notes**: decided by the agent under the user's hand-over: the same-text rule is dropped from D-adopt-sdd-ideas.25, which removes a rule nobody asked for, and `XSPEC-02.S1` now says the test carries the retired Scenario's text.

### SR1-F8 · Stale bookkeeping in the Spec and the record
- **Dimension**: Communication · **Severity**: Cosmetic · **Confidence**: high
- **Where**: spec.md:571-603 (Requirement Traceability, Coverage line); `.specs/decisions/adopt-sdd-ideas.md:3` (Date) and `:385` (Consequences)
- **Problem**: Three statements no longer match the plan.
- **Evidence**:
  - spec.md:603: "29 total, 0 mapped to tasks, 29 unmapped ⚠️ (Tasks not written yet)", and every row says Phase "Design"; tasks.md maps all 29 criteria to T1 to T28.
  - The record's header says "Date: 2026-11-24 to 2026-12-03"; it holds a shared-understanding check, a Design section and two `Changed` lines dated 2026-12-08.
  - The record's Consequences say `validate_spec.py` changes; no Task names it (T3 changes `scenarios_lib.py` and tests `validate_spec.py` through its command line).
- **Failure scenario**: A reader takes the Coverage line as a sign that Tasks are missing, or looks for a `validate_spec.py` change that is not planned.
- **Recommendation**: Update the Coverage line and the Phase column, extend the record's date to 2026-12-08, and remove `validate_spec.py` from the list of changed scripts.
- **Would change my mind**: a rule in `references/tasks.md` saying the traceability table is updated only during Execute.
- **Disposition**: accept
- **Grill notes**: bookkeeping corrected.
