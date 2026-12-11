# Execute: Validate & Verify

**Goal**: Verify implementation meets spec AND coding principles. This is NOT a separate phase - verification is part of every task's completion within Execute.

**Three levels of verification:**

1. **Per-task verification (always, author self-check):** After implementing each task, verify its "Done when" criteria before committing. This is mandatory and automatic. The implementer runs it.

2. **Feature-level validation (independent Verifier sub-agent, always-on, never prompted):** After all tasks for a feature (or priority group) are done, validation runs automatically - the orchestrator dispatches a **fresh Verifier sub-agent** (see [sub-agents.md](sub-agents.md)). Do NOT ask the user whether to run it; it is the safety net, not an opt-in. User interaction is limited to interactive UAT (for user-facing features) and acting on a FAIL verdict ("fix these gaps now?"). The Verifier:
   - Runs **read-only** over the real implementation and tests - mutations run in a scratch/throwaway state only (see Discrimination Sensor section)
   - Scopes coverage to the feature's **git diff surface** (not the full repository)
   - Re-derives coverage independently using **evidence-or-zero**: every AC must be traced to a `file:line` + assertion expression; a criterion with no `file:line` citation counts as NOT covered
   - Runs the **spec-anchored outcome check** and the **discrimination sensor** (both described below)
   - Writes `.specs/features/[feature]/validation.md` with the full evidence report
   - Returns a compact verdict + ranked gap list to the orchestrator in chat
   - Gaps become **fix tasks**, all in **one fix Ticket for that round** (section 8), routed back to an implementer; re-verification follows with a maximum of **3 fix→re-verify iterations** before escalating to the user
   - A PASS ends Execute. The orchestrator tells the human that `/code-review` is available and stops; neither the Verifier nor the orchestrator runs it
   - When no sub-agent can be started for the Verifier, Execute stops, says that independent verification cannot run, and leaves the feature not done. The agent that wrote the code never works through this checklist in the Verifier's place ([sub-agents.md](sub-agents.md))

3. **Interactive UAT (for user-facing features only):** The feature has complex user-facing behavior where human judgment matters (UI flows, interaction patterns, visual design). For backend-only or infrastructure work, automated checks are sufficient.

**Trigger for explicit validation:** "Validate", "verify work", "UAT", "test with me", "walk me through it"

---

## Process

### 1. Check Completed Tasks

Go through tasks.md:

- [ ] All tasks marked done?
- [ ] Any blocked or partial?

### 2. Scenario-Anchored Check

Every Scenario in `spec.md` has a proof type: `test` (the default), `inspect` or `retired`, set by the `**Proof**:` line after the Scenario. The Verifier checks every `test` and `inspect` Scenario and records each one in the Scenario-Anchored table below. This is the only results table: exactly one row per `test` or `inspect` Scenario. A `retired` Scenario needs no proof and gets no row; check only that no test still claims it.

For each Scenario, re-derive the **spec-defined expected outcome** from its Then steps, then:

- **`test` Scenario:** confirm the claiming test's actual assertion matches that outcome. The evidence cell holds the test's `file:line` and the assertion expression.
- **`inspect` Scenario:** read the final files the Scenario is about (prompts, configuration, infrastructure code) and decide whether they produce that outcome. The evidence cell holds the `file:line` read and a one-sentence reason, in place of a test assertion. Infrastructure code may cite command output instead. An `inspect` Scenario has no test by design; that alone is never a gap.

```markdown
### P1: [Story Title]

**Acceptance Criteria**:

| Scenario | Spec-defined outcome (Then) | `file:line` + assertion expression | Result |
| -------- | --------------------------- | ---------------------------------- | ------ |
| [FEAT]-01.S1 | [precise value/state from spec] | `path/to/test.ts:42` - `expect(result.field).toBe(expected)` | ✅ PASS / ❌ GAP / ⚠️ Spec-precision gap |
| [FEAT]-02.S1 | [precise value/state from spec] | `skills/demo/SKILL.md:12` - step 3 states the rule as the Then step requires | ✅ PASS / ❌ GAP |
```

After the table is written to `validation.md`, run the mechanics on all Scenarios: `python3 <skill-dir>/scripts/validate_scenarios.py <feature> --since <diff base>`. It reads the `Scenario` and `Result` columns of this table by header name, so keep those two header names. Any error is a gap: a `test` Scenario without a test, an `inspect` Scenario without exactly one row whose Result is `PASS`, an unknown ID, drifted text, a test claiming several Scenarios, or an Unclaimed Test the Change touched.

Then run the cross-feature check: `python3 <skill-dir>/scripts/validate_scenarios.py --all`. It checks the `test` Scenarios of every feature under `.specs/features/`, so a Change cannot break another feature's proof unnoticed. It does not re-check other features' `inspect` Scenarios. Every missing or drifted test is an error, whenever the break happened: the check makes no comparison with an earlier commit.

Each error is a gap, whichever feature owns the Scenario. Put it in the ranked gaps: it becomes a fix Task in this feature's fix Ticket for the round (section 8).

**Rules:**

- Where the spec defines a precise outcome (specific status code, field value, error message, state), the test assertion MUST target that exact outcome - not just that an assertion exists.
- Where the spec does NOT define a precise outcome, mark as **⚠️ Spec-precision gap** and flag it in the report. Do NOT silently pass a vague assertion.
- Evidence-or-zero: a criterion with no `file:line` citation counts as NOT covered. This holds for both proof types.
- One row per Scenario. Two rows for the same ID make `validate_scenarios.py` fail, whichever table they sit in, so keep every Scenario in this one table.
- An `inspect` Result is `PASS` or `GAP`. Interactive UAT (level 3 above) is a separate step for user-facing features; it is not a proof type.

### 3. Check Edge Cases

From spec.md edge cases:

- [ ] [Edge case 1] handled correctly
- [ ] [Edge case 2] handled correctly

### 4. Run Build-Level Gate Check (MANDATORY)

Run the Build-level gate check from the **Gate Check Commands** section in tasks.md. This is NOT optional.

1. Run: `[Build gate command from the Gate Check Commands section in tasks.md]`
2. Non-zero exit code = STOP. Do not proceed to Code Quality Check.
3. Record results:
   - Total test count: [N]
   - Passed: [N]
   - Failed: [list]
   - Skipped: [list - each skip must be justified]

**Test Integrity Check:**

- Compare current test count against the count before this feature was implemented
- If test count DECREASED: investigate why. Tests should only be deleted with explicit justification.
- If assertions were weakened (less specific than before): flag as potential regression

### 5. Discrimination Sensor (MANDATORY - always runs after gate check passes)

The sensor provides the empirical guarantee that the tests can actually detect regressions. It runs in a scratch/throwaway state - the real working tree is never modified.

**How it works:**

1. **Prepare an isolated scratch.** Never mutate the real worktree. Choose one:
   - Preferred: a temporary git worktree (`git worktree add <scratch-path> HEAD`), mutate and run tests there, then `git worktree remove --force <scratch-path>`.
   - Fallback (no git / worktree unavailable): copy only the affected file(s) to a temp directory, mutate the copies, point the test runner at those copies (or restore originals from the copies' backups), then delete the temp directory.
   - **Forbidden:** `git stash` / `git stash pop`. A stash records state *before* the mutation; popping it does not reverse a mutation applied afterward, and on a clean tree `git stash` creates no entry at all - so the fault is left in the real worktree.
2. **Capture a baseline.** Record `git status --porcelain` (or equivalent) of the real worktree *before* any sensor work. It must be unchanged after cleanup.
3. **Inject a behavior-level fault** into the scratch copy of the new code introduced by this feature. Choose a mutation proportional to the code's risk:
   - Flip a boolean condition (`if (x)` → `if (!x)`, `>` → `>=`)
   - Change a return value (return a wrong status code, wrong field, zero instead of a computed value)
   - Off-by-one (shift a loop bound, change a slice index)
   - Remove a required side effect (delete a method call that the spec requires)
4. **Run the tests** that cover the mutated code (against the scratch). Use the Quick or Full gate command from tasks.md.
5. **Confirm the mutant is killed** (tests FAIL). Discard the scratch (remove worktree or delete temp copies).
6. **Verify isolation.** Re-run `git status --porcelain` on the real worktree and confirm it matches the baseline from step 2. If it differs, STOP - restore the real tree before continuing, and treat the sensor run as invalid.
7. **If a mutant survives** (tests still pass after the fault), ask which behavior the fault broke.
   - **Behavior an Acceptance Criterion of the Spec states:** the tests do not discriminate for it. Report it as a gap; it becomes a fix task in the round's fix Ticket (section 8), which strengthens the assertion or adds the Scenario and test that criterion lacks.
   - **Behavior no criterion states:** list it in `validation.md` as unproven behavior, with the mutation and the input that tells the two programs apart. It is not a gap and does not fail verification, because a test exists only to prove a Scenario ([standards.md](standards.md) section 3). The human decides whether that behavior deserves a criterion.

**Tiering (proportional, not optional):**

| Context | Sensor depth |
| ------- | ------------ |
| Default (all features) | Lightweight fault-injection: 1-3 targeted behavior-level mutations per feature, focused on the highest-risk new code |
| P0 / critical paths (payment, auth, data integrity) | Full mutation run: use language-appropriate mutation tooling if available (e.g., Stryker, mutmut, cargo-mutants, pitest); otherwise increase the number of manual fault-injection mutations to ≥5 covering all branches |

**Stack-agnostic:** The sensor targets behavior-level semantics (what the code does), not a specific tool. Any language, any framework.

**Report:** Record killed/survived for each mutation attempt, and for each survivor whether a criterion states the behavior it broke. A survivor on stated behavior → a fix task before the feature is marked done. A survivor on behavior no criterion states → a line under "Unproven behavior" in the report.

### 6. Code Quality Check (MANDATORY)

For each changed file, verify against [coding-principles.md](coding-principles.md):

| Check                                | Pass? |
| ------------------------------------ | ----- |
| No features beyond what was asked    |       |
| No abstractions for single-use code  |       |
| No unnecessary "flexibility" added   |       |
| Only touched files required for task |       |
| Didn't "improve" unrelated code      |       |
| Matches existing patterns/style      |       |
| Would senior engineer approve?       |       |
| Every test proves exactly one Scenario and is non-shallow (spot-check one story; `validate_scenarios.py` clean) | |
| Spec-anchored outcome check: each test's asserted value matches the spec-defined outcome (or gap flagged) | |
| The Scenarios set the tests: every `test` Scenario has its test, and no test exists without a Scenario (no depth target by code layer) | |
| No Unclaimed Test touched by the Change; removals carry a `Removed test:` line | |
| Tests are Behavior Tests, not Implementation-Coupled ([standards.md](standards.md) section 3) | |
| Repo Standards and Smell Baseline followed (cite the spec's `## Standards` sources, or "none found - Smell Baseline only") | |

❌ Any "No"? → Fix before marking complete.

### 7. Interactive UAT (if user-facing feature)

For each testable deliverable, present one test at a time:

```
Test [N]: [Test Name]

Expected: [What should happen - specific and observable]

→ Does this work? Describe what you see.
```

Wait for user response:

| User says                      | Interpret as            |
| ------------------------------ | ----------------------- |
| "yes", "pass", "works", "next" | ✅ Pass                 |
| "skip", "can't test", "n/a"    | ⏭️ Skip                 |
| Anything else                  | ❌ Issue - log verbatim |

**Severity inference (never ask the user for severity):**

| User description contains               | Inferred severity |
| --------------------------------------- | ----------------- |
| crash, error, exception, fails, broken  | Blocker           |
| doesn't work, wrong, missing, can't     | Major             |
| slow, weird, off, minor, small          | Minor             |
| color, font, spacing, alignment, visual | Cosmetic          |
| (unclear)                               | Major (default)   |

### 8. Generate Fix Plans (if issues found)

For each issue found during UAT or from the Verifier:

1. **Diagnose** - Analyze the codebase to find root cause
2. **Create fix task** - Write a task definition with:
   - What: The specific fix
   - Where: File paths
   - Verify: How to prove the fix works
   - Done when: Acceptance criteria for the fix
3. **Put the round's fix tasks into one fix Ticket** - see below
4. **Present fix plan** - Show the fix Ticket and all its fix tasks to user for approval

Fix tasks follow the same format as regular tasks and can be executed with the implement phase.

**One fix Ticket per round.** The Verifier only reports: it lists the ranked gaps in `validation.md` and in its chat summary, and edits nothing else. The orchestrator (the main session) then writes the fix work into `tasks.md`, following [tickets.md](tickets.md) section 2:

- Every gap of the round becomes a fix task appended to the Task Breakdown, with a `**Fixes**` field naming the gap.
- All fix tasks of the round go into **one new Ticket**, appended to `## Tickets` with the next free `K` number and named after the round: `### K<n>: Fix Verifier round <r>`. Its `**Tasks**` field lists every fix task of the round.
- The fix Ticket is `**Blocked by**` the Tickets it repairs (the ones whose Scenarios have the gaps), and its `**Covers**` field names the Scenarios it repairs.
- A finished Ticket is never reopened, and no fix task stays outside a Ticket: `validate_tasks.py` fails a task that is listed in no Ticket.
- A later round that still finds gaps adds its own fix Ticket (`Fix Verifier round 2`).

Example: `tasks.md` has Tickets `K1` and `K2`. Verifier round 1 reports two gaps, in two Scenarios that `K2` covers. The orchestrator appends two fix tasks and the Ticket `### K3: Fix Verifier round 1`, whose `**Tasks**` lists both fix tasks, whose `**Blocked by**` is `K2`, and whose `**Covers**` names the two Scenarios. Issues found in interactive UAT in the same round join that Ticket.

**Guardrail:** Maximum 3 diagnostic iterations per issue. If root cause isn't found after 3 attempts, flag for human investigation. The same 3-iteration bound applies to the Verifier's fix→re-verify cycle: if gaps persist after 3 rounds, escalate to the user rather than continuing to loop.

### 9. Write Validation Report File + Return Chat Summary (MANDATORY)

After all checks complete, the Verifier MUST:

1. **Write the persisted report** to `.specs/features/[feature]/validation.md` (see template below). This file is the evidence artifact - it survives the session and can be referenced by CI, reviewers, or future agents.
2. **Return a compact summary in chat** to the orchestrator (see Compact Chat Summary section below). The orchestrator surfaces it to the user and turns any ranked gaps into fix tasks in one fix Ticket for the round (section 8). On PASS, the orchestrator tells the human that `/code-review` is available and stops; it never runs `/code-review` or dispatches the Change Reviewer ([implement.md](implement.md) step 9).

**Deterministic backing (run it, do not eyeball it).** After writing the report, run `python3 <skill-dir>/scripts/validate_state.py <feature>`. It confirms the report is real - present, verdict filled to PASS, backed by at least one `file:line` evidence citation, and carrying the template's line `**Verifier**: independent sub-agent` - so a missing, hollow, placeholder, or FAIL report, or one no Verifier sub-agent wrote, cannot slip through as done. A non-zero exit means the feature is NOT done: repair the report or route the FAIL gaps to fix tasks, then re-run. This is the closing gate of Execute and runs automatically, the same way the lessons layer runs at distillation; it is never a manual step. If no code-execution tool is available, confirm the same by reading `validation.md`.

### 10. Distill Lessons (MANDATORY when validation.md has signal)

This is the closing action of validation - not a separate phase. Immediately after the report is written, turn its grounded failures into reusable, project-local guidance by following [lessons.md](lessons.md). In short: for each surviving mutant, spec-precision gap, failed/uncovered AC, or `// SPEC_DEVIATION`, record one terse general lesson via `python3 <skill-dir>/scripts/lessons.py add` (the script enforces grounding and owns all bookkeeping). A clean PASS with no signal → record nothing. Run the self-check: if there was signal but no lesson was recorded, say so in chat. See [lessons.md](lessons.md) for the exact commands, phrasing rules, scope discipline, and the no-script fallback.

---

## Compact Chat Summary (returned in chat after validation)

The Verifier returns this block to the orchestrator after completing all checks:

```markdown
## Validation: [Feature] - [PASS ✅ | FAIL ❌]

**Spec-anchored check**: [N/N ACs matched spec outcome | M spec-precision gaps flagged]
**Gate**: [X passed, 0 failed]
**Sensor**: [N mutations injected, N killed, N survived]
**Report**: `.specs/features/[feature]/validation.md`

**Ranked gaps** (if FAIL):
1. [Gap description] - [AC or criterion] - [file:line or "no evidence"]
2. ...
```

---

## Validation Report Template (`.specs/features/[feature]/validation.md`)

```markdown
# [Feature] Validation

**Date**: [YYYY-MM-DD]
**Spec**: `.specs/features/[feature]/spec.md`
**Diff range**: [commit range or branch..HEAD]
**Verifier**: independent sub-agent (author ≠ verifier)

---

## Task Completion

| Task | Status     | Notes   |
| ---- | ---------- | ------- |
| T1   | ✅ Done    | -       |
| T2   | ✅ Done    | -       |
| T3   | ⚠️ Partial | [Issue] |

---

## Scenario-Anchored Check

One row per Scenario, `test` and `inspect` alike. An `inspect` row cites the `file:line` read and a one-sentence reason in place of a test assertion.

| Scenario | Spec-defined outcome (Then) | `file:line` + assertion | Result |
| -------- | --------------------------- | ----------------------- | ------ |
| PAY-01.S1 | [precise value/state from spec] | `path/to/test.ts:42` - `expect(result.field).toBe(expected)` | ✅ PASS |
| PAY-02.S1 | [expected value]     | `path/to/test.ts:88` - `expect(res.status).toBe(400)` | ✅ PASS |
| PAY-03.S1 | not precisely defined in spec | - | ⚠️ Spec-precision gap |
| PAY-04.S1 | [the rule the prompt must state] | `skills/pay/SKILL.md:12` - step 3 states the rule as the Then step requires | ✅ PASS |

`validate_scenarios.py <feature> --since <base>` (run after this table is written): [0 errors | list]

`validate_scenarios.py --all` (every feature's `test` Scenarios): [0 errors | list, each one a ranked gap]

**Status**: ✅ All Scenarios proven / ❌ Gaps present / ⚠️ Spec-precision gaps flagged

---

## Discrimination Sensor

| Mutation | File:line | Description | Killed? |
| -------- | --------- | ----------- | ------- |
| 1        | `src/service.ts:42` | Flipped condition `x > 0` → `x >= 0` | ✅ Killed |
| 2        | `src/service.ts:88` | Changed return value `status: 'active'` → `status: 'inactive'` | ✅ Killed |
| 3        | `src/handler.ts:15` | Removed side-effect call to `notify()`, which `ORD-03` requires | ❌ Survived → fix task created |

**Sensor depth**: [lightweight / P0-full]
**Result**: [N/N killed] - [PASS ✅ | FAIL ❌] (FAIL only when a survivor breaks behavior an Acceptance Criterion states)

**Unproven behavior** (survivors on behavior no criterion states; they do not fail verification): [none | one line per survivor: the mutation, `file:line`, and the input that tells the two programs apart]

---

## Interactive UAT Results (if performed)

| #   | Test        | Result   | Details                                         |
| --- | ----------- | -------- | ----------------------------------------------- |
| 1   | [Test name] | ✅ Pass  | -                                               |
| 2   | [Test name] | ❌ Issue | [Verbatim user response] - Severity: [inferred] |
| 3   | [Test name] | ⏭️ Skip  | [Reason]                                        |

---

## Code Quality

| Principle        | Status |
| ---------------- | ------ |
| Minimum code     | ✅     |
| Surgical changes | ✅     |
| No scope creep   | ✅     |
| Matches patterns | ✅     |
| Spec-anchored outcome check (asserted values match spec) | ✅ |
| Every `test` Scenario has its test; no test exists without a Scenario | ✅ |
| Every test proves exactly one Scenario - no Unclaimed Tests touched | ✅ |
| Behavior Tests, not Implementation-Coupled | ✅ |
| Repo Standards + Smell Baseline: [file(s) or "none found - Smell Baseline only"] | ✅ |

---

## Edge Cases

- [x] Edge case 1: Handled correctly
- [ ] Edge case 2: NOT handled - needs fix

---

## Gate Check

- **Gate command**: [Build gate command from the Gate Check Commands section in tasks.md]
- **Result**: [X] passed, [Y] failed, [Z] skipped
- **Test count before feature**: [N]
- **Test count after feature**: [M]
- **Delta**: [+(M - N) new tests]
- **Skipped tests**: [list with justification for each]
- **Failures**: [list with details]

---

## Fix Plans (if issues found)

**Fix Ticket for this round**: `K<n>: Fix Verifier round <r>` · Blocked by: [the Tickets it repairs] · Covers: [the Scenarios it repairs]

### Fix 1: [Issue description]

- **Root cause**: [What's actually wrong]
- **Fix task**: [Task definition, with `**Fixes**`; listed in the fix Ticket above]
- **Priority**: [Blocker/Major/Minor/Cosmetic]

---

## Requirement Traceability Update

Update spec.md requirement statuses:

| Requirement | Previous Status | New Status   |
| ----------- | --------------- | ------------ |
| [FEAT]-01   | Implementing    | ✅ Verified  |
| [FEAT]-02   | Implementing    | ❌ Needs Fix |

---

## Summary

**Overall**: ✅ Ready | ⚠️ Issues | ❌ Not Ready

**Spec-anchored check**: [N/N ACs matched spec outcome | M spec-precision gaps]
**Sensor**: [N/N mutations killed]
**Gate**: [X passed]

**What works**: [List]

**Issues found**: [Issue 1: How to fix]

**Next steps**: [Action]
```

---

## Tips

- **Validation is never prompted** - it always runs after the last task; do not ask the user whether to run it
- **Scenario-anchored, not just covered** - "there is an assertion" is not enough; the assertion must target the outcome the Scenario's Then names
- **Sensor in scratch only** - never mutate the real tree; use a temp worktree or file copies (never `git stash`), run, discard, then confirm porcelain matches the pre-sensor baseline
- **A surviving mutant on stated behavior is a fix task** - do not mark the feature done while one stands; a survivor on behavior no criterion states is listed as unproven and does not block
- **P1 first** - MVP must work before P2/P3
- **WHEN/THEN = Test** - Each criterion is a test case
- **Be specific** - "Doesn't work" isn't helpful
- **Recommend fixes** - Don't just report problems, create fix tasks
- **One fix Ticket per round** - all fix tasks of a Verifier round go into one new Ticket, Blocked by the Tickets it repairs
- **PASS ends Execute** - the human is told `/code-review` is available; nobody runs it for them
- **Quality check is mandatory** - Not optional
- **Infer severity** - Never ask the user "how bad is this?"
- **Max 3 diagnostic iterations** - Prevents infinite investigation loops
- **Update traceability** - Every verified requirement updates spec.md status
- **Always write the report file** - `.specs/features/[feature]/validation.md` is the persisted evidence artifact
- **Distill after writing** - turn grounded failures into lessons via `scripts/lessons.py` ([lessons.md](lessons.md)); clean PASS → no lesson
