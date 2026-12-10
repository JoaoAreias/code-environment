# Change Review CR1 · adopt-sdd-ideas

- **Reviewed**: `d49fc96418d7...d3cb221c865a` (36 commits, 56 files; Task commits `10b6a21` to `d77f63f`)
- **Inputs read**: spec.md, design.md, tasks.md (task ticks, Gate Check Commands), validation.md, spec-review-1.md, `.specs/decisions/summary.md` (index consistent with the folder: three records, three rows), `.specs/decisions/adopt-sdd-ideas.md` (in full: Session path Q1 to Q19, both shared-understanding checks, the Design question, the SR1 grill, D-adopt-sdd-ideas.1 to .33 with their `Changed` lines), `.specs/decisions/grill-in-spec-driven.md` and `.specs/decisions/prevent-overengineering.md` (both bind the project over the changed paths; read through the Decisions this Change touches: D-grill-in-spec-driven.15, .38, .42, .43 and D-prevent-overengineering.1, .2, .25, .34, .40), `CONTEXT.md`. Legacy: `docs/adr/0001` to `0003` (by title and by the Spec's `## Standards` lines; none is contradicted). No `CONTEXT-MAP.md`, no `.specs/STATE.md`, no `context.md` for this feature.
- **Outside sources**: `docs/research/sdd-comparison.md` (added by this Change; the source of the ten items). Discovery found no planning material from other flows.
- **Evidence**: graph refreshed 2026-12-09 16:52 · Sonar: analysis 2026-12-09 19:49 UTC of `code-environment`, branch `main`, no pull-request analysis; taken after the head commit, and its line numbers match the head (`render-adapters.js:41`, `validate_state.py:39`), so read as current · quality gate ERROR on `new_coverage` 0.0 only (no coverage report is imported: 0 of 151 lines of `validate_scenarios.py`), `new_violations` 0, no duplications in `validate_scenarios.py` · 24 open issues, all created before this Change and none on a line it adds · security hotspots: unverified (`search_security_hotspots` answered Error 400) · Scenario check: 0 errors
- **Reviewer Lessons applied**: none

## What this Change does

It changes the spec-driven validators so that a Scenario can be marked `**Proof**: retired`, a test is matched to a Scenario by ID and text (two features may share an ID), and `validate_scenarios.py --all [--since <base>]` checks the `test` Scenarios of every feature, calling a break a warning when no test at the base carried that Scenario. `validate_state.py` now fails a `validation.md` without the `**Verifier**: independent sub-agent` line, and the prompts drop the same-agent Verifier fallback. The renderer writes tool limits into both reviewer agents, and `prep_review.py` lists Kiro steering files, the OpenSpec config and the current specs of an OpenSpec change. The rest is prompt text: `## Changes to Earlier Specs` and `## Unchanged Behavior` sections, requirement-set checks, reviewer summaries, checkable contests and `ESCALATE`, property-based proofs, and the README.

## Dimensions

| Dimension | Status | Findings |
| --- | --- | --- |
| Functional Correctness | assessed | 2 |
| Practical Judgment | assessed | 1 |
| Thought Partnership | assessed | 0 |
| Verification | assessed | 0 |
| Engineering Craft | assessed | 1 |
| Truthful Reporting | assessed | 1 |
| Communication | assessed | 0 |
| Production Risk | assessed | 0 |
| Simplicity | assessed | 0 |

Notes on the dimensions with no Finding:

- **Thought Partnership**: the doubts the implementers settled alone are small and noted in commit bodies (`7129401` where a human-raised Finding is written, `ae3a388` the summary's length, `9a031c7` `--all` with a feature is a usage error). The harness Assumptions (opencode's `permissions` form, omp reading `disallowedTools`) are still logged as unconfirmed in the Spec.
- **Verification**: the 16 new tests each run the real script or the real `install.sh` on a fixture repository and assert the exit status and the output text their Scenario names. No test was deleted. `graph_queries.py test-only --since d49fc96418d7`: no production symbol is called only by tests. No Legacy Path.
- **Engineering Craft**: `dup-candidates` named `base_claims` against `resolve_base`, `changed_lines` and `tracked_and_untracked`; I read all three and none reads the test files of a commit. The `Searched:` lines of `2a80528`, `5193512`, `4cd1f8d` and `59355f6` hold.
- **Production Risk**: hotspots could not be pulled from Sonar (see Evidence). Reading the diff, the only new external call is `git` with an argument list, no shell.
- **Truthful Reporting**: 28 Task commits for T1 to T28, 67 ticked boxes, none open. Spot-checked `validation.md` rows DRIFT-01.S1 (`tests/test_validate_scenarios.py:145-146`), XSPEC-04.S1 (`specify.md:207`) and DRIFT-03.S1 (`validate.md:57`): each cites what the file holds. Since the Dispositions were applied (`6ce6539`), the plan changed only in ticks and traceability Status.

## Previous run

First run.

## Findings

### CR1-F1 · A drifted test of another feature that predates the Change still blocks it, against D-adopt-sdd-ideas.14
- **Dimension**: Practical Judgment · **Severity**: Major · **Confidence**: high
- **Where**: `skills/spec-driven/scripts/validate_scenarios.py:185`; D-adopt-sdd-ideas.14 (user) and D-adopt-sdd-ideas.31 in `.specs/decisions/adopt-sdd-ideas.md`; `skills/spec-driven/references/validate.md:55`; spec-review-1 SR1-F3 (accepted)
- **Problem**: The user decided that a break already present at the base "does not block". The Change built that rule only into `--all`. The per-feature run, which the Verifier runs first and every Task gate runs, still reports a drifted test of any feature as an error, whenever the drift happened.
- **Evidence**:
  - D-adopt-sdd-ideas.14: "A missing or drifted test that this Change introduced fails verification ...; one already present at the base is listed in `validation.md` as a warning and does not block."
  - `validate_scenarios.py:185`: `errors += [msg for _, msg in drifted]`. `drifted` is filled from every test file in the tree (`:126-150`), not from the feature's own tests, and `since` plays no part in it.
  - `validate.md:55` tells the Verifier to run `validate_scenarios.py <feature> --since <diff base>` and says "Any error is a gap"; `:57` then runs `--all --since`. `tasks.md:39` puts the per-feature form in every Full gate.
  - SR1-F3's failure scenario, accepted on 2026-12-08: "A teammate's merge leaves one test of feature beta with drifted text. Every later feature's Verifier run ... fails on it".
  - No Scenario covers it: DRIFT-02.S3 runs only `--all --since`.
- **Failure scenario**: A merge leaves one test of feature beta with drifted text. A later feature alpha, which touches nothing of beta, reaches its first Full gate: `validate_scenarios.py alpha --only ... --since HEAD` exits 1 on beta's test. Alpha is blocked by a break it did not make, while `--all --since` on the same tree prints the same test as a "pre-existing" warning.
- **Recommendation**: Put it to the user, because D-adopt-sdd-ideas.14 is theirs. Either (a) the per-feature run reports drift only for tests that carry an ID of its own feature and leaves the other features to `--all` (this needs CR1-F3 settled first, or a spec-side break goes unseen), or (b) rewrite D-adopt-sdd-ideas.14 to say that pre-existing drift keeps blocking through the per-feature run and that the warning class covers missing tests only. (b) changes no code.
- **Would change my mind**: a run of `validate_scenarios.py alpha --since HEAD` on fixtures `two-features` + `two-features-beta-drifted` that exits 0.
- **Disposition**: accept
- **Grill notes**: contest: none; the agent confirmed `validate_scenarios.py:185`. Resolved by the user's simplification: `--all` fails on any break, so old drift blocks everywhere, consistently, and D-adopt-sdd-ideas.14 is rewritten to say so.

### CR1-F2 · An unresolvable `--since` ref turns every break into a warning
- **Dimension**: Functional Correctness · **Severity**: Major · **Confidence**: high
- **Where**: `skills/spec-driven/scripts/validate_scenarios.py:106-114` (`base_claims`), `:164-169`
- **Problem**: `base_claims` ignores git's exit status. When `<base>` does not resolve, it returns an empty set, so no test "carried" anything at the base and every missing or drifted test is classed as older than the base. The cross-feature gate then exits 0.
- **Evidence**:
  - `:109` `_, out, _ = git(root, "ls-tree", "-r", "--name-only", since)`: the return code is dropped; on a bad ref `out` is empty.
  - `:169` `old = {c for c in unproven if since and c[1:] not in carried}`: with `carried` empty, every unproven Scenario is `old`.
  - `:177-178`: each one is printed as `WARN  pre-existing (no test carried it at <ref>)`, and `main` exits 0 when there are no errors.
  - Sonar: no rule covers it.
- **Failure scenario**: The Verifier is given a base that the checkout does not hold (a shallow clone, a branch name that was never fetched, a typo in the hash). A Change that deleted another feature's test runs `--all --since <base>`, gets "pre-existing" warnings and passes verification, which is the case Goal 2 of the Spec rules out.
- **Recommendation**: In `base_claims`, stop with a message naming the ref when `git ls-tree` exits non-zero. The need is DRIFT-02 ("SHALL fail ... for which a test at `<base>` carried the Scenario's ID and text"): without a readable base that question has no answer, and the script answers it "no".
- **Would change my mind**: a run of `validate_scenarios.py --all --since no-such-ref` on fixtures `two-features` (beta's test missing) that exits non-zero.
- **Disposition**: accept
- **Grill notes**: contest: none. Resolved by the same simplification: with the base comparison removed, `--all` no longer reads the `--since` ref, so an unresolvable ref cannot turn errors into warnings.

### CR1-F3 · `--all --since` calls a break "pre-existing" when this Change made it by editing the spec
- **Dimension**: Functional Correctness · **Severity**: Major · **Confidence**: high
- **Where**: `skills/spec-driven/scripts/validate_scenarios.py:169`; D-adopt-sdd-ideas.14 (user), D-adopt-sdd-ideas.31 (agent); validation.md "Defects outside every Scenario" item 3
- **Problem**: The base comparison looks only at the base's tests, and compares them with the Scenario's current text. A Change that edits another feature's spec (new Scenario text, a revived Scenario, a new `test` Scenario) and leaves the tests alone creates a break that no test at the base "carried", so it is labelled older than the base. The Verifier found this; I confirm it and narrow what it costs today.
- **Evidence**:
  - `:169`: `c[1:]` is `(Scenario ID, current steps)`; after a spec-side edit the base's tests hold the old steps, so the pair is not in `carried`.
  - D-adopt-sdd-ideas.14: "A missing or drifted test that this Change introduced fails verification".
  - What is caught anyway: when the edit leaves a test with the old text, the per-feature run reports that test as drifted, as an error, for any feature (`:185`, see CR1-F1). So validation.md's sentence that it "would pass as a warning" does not hold for that case while CR1-F1 stands as built.
  - What is not caught: a cross-spec Task revives a retired Scenario to `test`, or adds a `test` Scenario to an earlier spec, and writes no test. No test drifts, the per-feature run checks only its own feature's missing tests (`:186`, `wanted = set(own)`), and `--all --since` prints a "pre-existing" warning.
- **Failure scenario**: Feature gamma's cross-spec Task sets `integrate-skills` Scenario X back from `retired` to `test` (D-adopt-sdd-ideas.16) and forgets the test. Gamma's Verifier exits 0 on both commands; `validation.md` lists X under "breaks older than the base", which is false.
- **Recommendation**: The user decides, as the Verifier asked. Either the rule also reads the base's specs, so a break is pre-existing only when the Scenario was already unproven at the base, or D-adopt-sdd-ideas.14 and .31 are rewritten to record the limit. Decide it together with CR1-F1: if the per-feature run stops reporting other features' drift, this gap widens to every spec-side text edit.
- **Would change my mind**: a run on `two-features` + `two-features-beta-test` where beta's Scenario is changed from `retired` to `test` after the base, no test carries it, and `--all --since <base>` exits non-zero.
- **Disposition**: accept
- **Grill notes**: contest: none; the agent confirmed `validate_scenarios.py:169`. Resolved by the same simplification: a spec edited without its test fails under `--all`.

### CR1-F4 · Following the "no longer applies" rule makes the earlier spec fail `validate_spec.py`
- **Dimension**: Engineering Craft · **Severity**: Minor · **Confidence**: high
- **Where**: `skills/spec-driven/references/specify.md:207`; `skills/spec-driven/scripts/validate_spec.py:191`; D-adopt-sdd-ideas.17 (agent); validation.md "Defects outside every Scenario" item 2
- **Problem**: The new rule tells a later feature to rewrite a fully retired criterion "to say it no longer applies". The spec validator requires every criterion to contain SHALL. The rule and the validator contradict each other unless the rewritten sentence happens to keep the word.
- **Evidence**:
  - `specify.md:207`: "A criterion whose Scenarios are all retired is rewritten to say it no longer applies."
  - `validate_spec.py:191`: `{ac['id']} has no SHALL (not testable)`, raised for every parsed criterion, whatever the proof type of its Scenarios.
  - The first use already planned hits it: D-adopt-sdd-ideas.27 defers retiring `integrate-skills` GRILL-10.S1, the only Scenario of criterion GRILL-10 (`integrate-skills/spec.md:297-300`).
- **Failure scenario**: A later feature retires GRILL-10.S1 and rewrites GRILL-10 as the rule says. The next `validate_spec.py integrate-skills` (a re-review of that feature, for example) exits 1 on a spec that follows the documented procedure. Minor because nothing in the later feature's own gates runs that command.
- **Recommendation**: Make the two agree in one place. The smaller change is in the prose: have `specify.md:207` give the sentence form, one that keeps SHALL (for example "The system SHALL no longer ..."), so the validator stays as it is.
- **Would change my mind**: a line in `validate_spec.py` that skips the SHALL check for a criterion whose Scenarios are all retired.
- **Disposition**: accept
- **Grill notes**: contest: none; the rule (`specify.md:207`) and the check (`validate_spec.py:191`) contradict each other. The user chose to remove the rule: a criterion whose Scenarios are all retired keeps its text.

### CR1-F5 · validation.md's first "defect" does not occur in the flow this feature builds
- **Dimension**: Truthful Reporting · **Severity**: Minor · **Confidence**: medium
- **Where**: `.specs/features/adopt-sdd-ideas/validation.md:118-122`; `skills/spec-driven/scripts/validate_tasks.py:259-267`; fixtures `tests/fixtures/base/.specs/features/demo/tasks.md:46`, `tests/fixtures/retired-no-test/.specs/features/demo/spec.md:36-45`
- **Problem**: The report says that after a Task retires a Scenario, the earlier feature's `tasks.md` no longer passes `validate_tasks.py`. The reproduction shows something else: a Scenario that was never assigned to a Task. A retired Scenario of a real feature is still named by the Task that first built it, so the error does not appear.
- **Evidence**:
  - `validate_tasks.py:266-267` reports `known - assigned`: Scenarios in the spec that no Task's `**Scenarios**` field names. It does not read the proof type, and it does not need to for this case.
  - The fixture adds DEMO-02.S1 to the spec as already `retired`; the base `tasks.md` names only DEMO-01.S1 (`:46`). The error comes from the missing assignment, not from the retirement.
  - A cross-spec Task edits the earlier `spec.md` and its tests (`implement.md` step 4c), never the earlier `tasks.md`, so the original assignment stays.
  - Confidence is medium because I traced the code and did not run it.
- **Failure scenario**: The human spends a fix Task teaching `validate_tasks.py` about `retired` for a case that does not arise.
- **Recommendation**: Drop item 1 from the list of defects to decide on, or have the Verifier re-run it on a fixture whose `tasks.md` assigns the Scenario before it is retired. No code change follows from this Finding.
- **Would change my mind**: `validate_tasks.py` exiting non-zero on a feature whose `tasks.md` names a Scenario that the spec marks `**Proof**: retired`.
- **Disposition**: accept
- **Grill notes**: contest: none. The agent ran the case the reviewer named: a feature whose `tasks.md` names a Scenario that the spec marks `**Proof**: retired` passes `validate_tasks.py` with exit 0. The item is dropped from the defects to fix.
