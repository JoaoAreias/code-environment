# Execute

**Goal**: Implement ONE task at a time. Surgical changes. Verify. Commit. Repeat.

This is where code gets written. Every task follows the same cycle: plan → test first → implement → verify → commit. The test-first part is the `tdd` skill's loop, run once per Task (step 4). Verification is built into every task, not a separate phase.

Execute ends when the Verifier passes. The Change Review (`/code-review`) is the human's to start: you say it is available and stop (step 9).

---

## MANDATORY: Before Starting Any Implementation

**Execution Approval first.** Do not write code until the human has explicitly said to execute, after a `/spec-review` whose Findings all have Dispositions (fix tasks: after the Findings they fix have Dispositions). If no Spec Review exists, remind the human that `/spec-review` comes first, and wait. See [review.md](review.md).

**Read the Decisions that bind this work.** Follow the read rule in [decisions.md](decisions.md): discovery, the `active` Grilling Records that apply to the paths you touch or name this feature, and the legacy decision sources, including the feature's `context.md` when one exists. Execute only reads these files. It never writes a Decision, and it never creates or edits a per-feature `context.md`. If the work has to contradict an active Decision, stop and surface the conflict by Decision ID.

**Read [coding-principles.md](coding-principles.md) and [standards.md](standards.md), and state:**

1. **Assumptions** - What am I assuming? Any uncertainty?
2. **Files to touch** - List ONLY files this task requires
3. **Success criteria** - How will I verify this works?

⚠️ **Do not proceed without stating these explicitly.**

---

## Process

**Batch worker context:** When this task is executed as part of a phase-batch sub-agent, the worker
receives the task definitions for every phase in its batch, coding principles, the generated Test
Coverage Matrix and Gate Check Commands from tasks.md, and relevant spec/design context. A batch is
one or more consecutive whole phases packed to ~7 tasks. The worker executes ALL tasks in its
assigned batch in order - finishing every task in one phase before starting the next phase in the
batch - and each task follows every step below (implement → gate → atomic commit) before moving to
the next. After all tasks in the batch are complete, the worker reports a compact summary (tasks
done, commit hashes, test counts, deviations/blockers) to the orchestrator. See
[sub-agents.md](sub-agents.md) for the full model.

### Before implementing: assess sub-agent delegation (MANDATORY - before the first task)

Before implementing anything, **count the total tasks** in the Execution Plan of `tasks.md` and pack the phases into task-budgeted batches (~7 tasks per worker, whole phases - see [sub-agents.md](sub-agents.md)). If that yields **more than one batch** (> ~8 tasks), you MUST present the sub-agent offer to the user and wait for their choice before starting Execute - do not silently proceed inline. If the feature fits a single batch (≤ ~8 tasks, or the user declines), execute inline. Skip this check only when you are already a batch worker executing a delegated batch (the orchestrator already made the delegation decision).

### 0. Work only from `tasks.md`

Every feature has a `tasks.md`, whatever its scope: the Tasks phase is never skipped ([tasks.md](tasks.md)). Execute builds only the Tasks written there. Do not write an execution plan of your own in chat and build from it.

If `.specs/features/[feature]/tasks.md` does not exist, STOP. Write no code. Tell the user that the Tasks phase has to run first, and that the plan then needs a `/spec-review` (which the human runs) and Execution Approval before anything is built.

### 1. Pick Task

From `tasks.md`. User specifies ("implement T3") or suggest next available.

### 2. Verify Dependencies

Check the Task's `Depends on` field, and the `Blocked by` field of its Ticket.

❌ If blocked: "T3 depends on T2 which isn't done. Should I do T2 first?"

### 3. State Implementation Plan

Before writing code:

```
Files: [list]
Approach: [brief description]
Success: [how to verify]
```

### 3.5 Search Before You Add

Before creating any new exported function, class, module or endpoint, look for an existing equivalent ([standards.md](standards.md) section 4): `graphify update .`, then `python3 <skill-dir>/scripts/graph_queries.py symbols --match <concept words and synonyms>`, `graphify query`, `rg`. Reuse or extend what fits. Note the search for the commit body: `Searched: <terms> -> reused <symbol>` or `Searched: <terms> -> none equivalent`.

### 4. Write Tests (one per Scenario, derived from the spec, test first)

**Run the `tdd` loop for every Task.** `tdd` is the test-first loop Execute runs per Task; steps 4 and 4b are that loop. Load the `tdd` skill by name with your harness's skill tool (the Skill tool in Claude Code, the `skill` tool in opencode) before the first Task of the session. If the harness offers no such tool, or the load fails, read `<skill-dir>/../tdd/SKILL.md` instead. Then, for each `test` Scenario of the Task, one Scenario at a time:

1. **Red.** Write that Scenario's test (rules below), run it, and see it fail for the reason the Scenario describes. Report the failing run before you edit any production file. A test that passes before the code exists proves nothing: fix the test, or surface that the behavior already exists.
2. **Green.** Write the minimum production code that makes it pass (step 4b), run it again, and report the passing run.
3. **Refactor** only the code this cycle wrote, with the test green. Wider restructuring is not part of the Task: surface it (step 8).

The seams are already agreed: the Task's Scenarios and `design.md` name the interfaces under test, so do not ask the user to confirm them again. Ask only about an interface that neither names.

If the task includes tests (per the Tests field and **Test Coverage Matrix** in tasks.md):

1. Write one test per `test` Scenario listed in the task's `Scenarios` field. Each test proves exactly one Scenario. A Scenario marked `**Proof**: inspect` in `spec.md` gets no test: the Verifier checks it once, after the last task ([validate.md](validate.md) section 2).
2. Put the Scenario's ID and its Given/When/Then text, **copied verbatim from `spec.md`**, in the test's docstring or a comment directly above it ([standards.md](standards.md) section 3).
3. The test asserts the outcome the Scenario names, through the public interface - **never** what the code currently does. Where the spec does not define a precise outcome, note it as a **spec-precision gap** rather than writing a vague assertion and passing silently.
4. The Scenario draws the line of what the test runs, as `<skill-dir>/../tdd/mocking.md` and [standards.md](standards.md) section 3 say. The test proves the behaviour the Scenario names, in the Core or in periphery code, by running it for real and asserting what it produces. When that behaviour includes a database query, the real repository runs against a local stand-in database (such as in-memory SQLite). Everything outside that behaviour is a simple fake. Collaborators (repositories, gateways, HTTP clients, other core functionality the Scenario is not about) are passed in. A collaborator the project owns, or a third-party client whose library ships no test double, is faked through a small structural `Protocol`. A third-party client whose library ships a test double (such as `httpx.MockTransport`) is passed in real with that double, and no `Protocol` or fake class is written for it. Only periphery code holds a third-party client: a core module never takes one, but reaches the outside system through a `Protocol` its tests fake, and the peripheral adapter that implements that `Protocol` takes the real client. Runtime facilities (the clock, sleeping, randomness, environment variables) are read directly in the code and mocked with the test framework, never passed as parameters. Never write a test that only asserts a configuration value or only calls a mock. Assert what a fake received only when the behaviour is a message sent outside the system. A test this task writes that fakes code the Scenario's behaviour includes is Implementation-Coupled; rewrite it. A pre-existing test the task touches that breaks this rule is removed instead, under "Rule-breaking tests are removed" below.

**HARD CONSTRAINTS (test integrity - never violate):**

- Do NOT weaken a test that proves a Scenario (making it less specific to pass more easily)
- Do NOT delete or skip a test that proves a Scenario
- Do NOT use the test framework's skip/disable/pending mechanism to bypass failing tests
- **Touch it, claim it or drop it:** a pre-existing test without a Scenario that this task modifies or breaks is either claimed by a Scenario you back-fill into `spec.md` (ask the user to confirm the new Scenario), or rewritten or removed as an Unclaimed Test. Never keep old production code alive just to keep such a test green (a Legacy Path). Record each removal in the commit body: `Removed test: <file>::<name> - unclaimed; asserted <what it checked>`.
- **Rule-breaking tests are removed:** a test this task modifies or breaks that does not follow rule 4 (it only asserts a configuration value, only calls a mock, or asserts what a fake received when the behaviour is not an outbound message) is removed, not repaired and not claimed by a back-filled Scenario. Record the removal in the commit body: `Removed test: <file>::<name> - breaks the test rule; asserted <what it checked>`. When the behaviour it touched is part of a Scenario, write a new test that follows rule 4 and proves that Scenario ([standards.md](standards.md) section 3).

If a test that proves a Scenario looks wrong, the Scenario is the question: STOP and ask the user before changing either. Never silently change a Scenario-proving test.

If the task does NOT include tests (its `Tests` field is `none`, or all its Scenarios are `inspect`), there is nothing to run red: skip to Step 4b.

### 4b. Implement

Write the minimum implementation needed to satisfy the task's success criteria: pass all relevant tests (when present) and meet the defined verification/gate checks when there are no direct tests.

**HARD CONSTRAINTS:**

- The test-integrity rules from step 4 still hold. The Scenarios are the spec - implementation and tests conform to them, not the reverse.
- Modify a Scenario-proving test only to fix a genuinely wrong assertion, and ask the user first.
- Minimum code to pass - save structural improvements for a refactor task

Follow [coding-principles.md](coding-principles.md):

- Simplest code that works
- Touch ONLY listed files
- No scope creep

### 4c. A Task that changes an earlier spec

When the spec has a `## Changes to Earlier Specs` section, `tasks.md` holds one Task per changed earlier spec ([tasks.md](tasks.md) step 2.2). Such a Task applies every row for that spec in one commit:

1. **The spec rewrite.** In the earlier feature's `spec.md`, rewrite each criterion and Scenario the rows name, as [specify.md](specify.md) step 3.6 describes. A retired Scenario keeps its text, and its proof line becomes `**Proof**: retired`.
2. **Its `Changed` line.** After each rewritten criterion or Scenario, add `**Changed**: <YYYY-MM-DD> by <this feature>: <reason>`.
3. **The test updates or removals.** A test that carries a rewritten Scenario's ID is updated to carry the new text and to assert the new outcome. A test that claims a retired Scenario is removed, with a commit-body line `Removed test: <file>::<name> - Scenario <ID> retired; asserted <what it checked>`.

The Task's single commit holds all three. Committed apart, the earlier spec and its tests would disagree and `validate_scenarios.py` would fail in between. The reviewed plan declared these test changes, so the test-integrity rules of step 4 allow them without asking again. They allow nothing else: a change to another feature's spec or tests that no row declares is surfaced to the user (step 8).

### 5. Gate Check (VERIFY)

Run the gate check command from the task definition. This is MANDATORY - not "if applicable."

1. Look up the command for the task's Gate level (quick/full/build) in the **Gate Check Commands** section of tasks.md, then run it
2. Non-zero exit code = STOP. Fix the failure. Re-run. Do not proceed until it passes.
3. Run `python3 <skill-dir>/scripts/validate_scenarios.py <feature> --only <this task's test Scenario IDs> --since HEAD`. Pass only the IDs whose proof type is `test` (a Scenario with no `**Proof**:` line is `test`). Never pass an `inspect` ID here: its proof is a row the Verifier writes into `validation.md` after the last task, so it cannot pass yet. A task whose Scenarios are all `inspect` skips this command. The command fails when a `test` Scenario has no test, a test's Scenario text drifted, or a test this task touched claims no Scenario.
4. Confirm the test count matches expectations (no tests were silently deleted or skipped; removals carry a `Removed test:` line)

**Tiered gates (from the Gate Check Commands section of tasks.md):**

| Task includes                    | Gate level | What runs                |
| -------------------------------- | ---------- | ------------------------ |
| Unit tests only                  | Quick      | Unit test command        |
| E2E or integration tests         | Full       | Unit + E2E commands      |
| Last task in a phase             | Build      | Build + lint + all tests |
| No tests (`Tests: none`, or only `inspect` Scenarios) | Build | Build + lint + all tests |

The gate check is deterministic. The test runner decides if the code is correct,
not the agent's self-assessment.

### 6. Post-Gate Review

After the gate check passes:

1. Verify test count: Are there at least as many test cases as before? (prevents silent deletion)
2. Verify no SPEC_DEVIATION: If implementation diverged from spec/design, add a marker:

```
// SPEC_DEVIATION: [what diverged]
// Reason: [why the deviation was necessary]
```

3. Quick complexity check: "Would senior engineer flag this as overcomplicated?"
   - Yes → Simplify, re-run gate
   - No → Proceed

4. **Test Adequacy Review (MANDATORY - hard gate).**

   A task cannot be committed or marked done until all four checks below pass. Tests must be both **necessary** (every test traces to a requirement) and **sufficient** (every requirement is covered). The scope boundary is the feature spec - do not test beyond it.

   **Check A - Sufficient coverage (one test per `test` Scenario).** Build and output this table:

   | Done-when criterion / spec AC / listed edge case | `file:line` + assertion expression | Spec-defined outcome | Covered? |
   | ------------------------------------------------- | ---------------------------------- | -------------------- | -------- |
   | [criterion from task or spec] | `path/to/test.ts:42` - `expect(result.field).toBe(expected)` | [expected value from spec] | ✅ Yes / ❌ No / ⚠️ Spec-precision gap |

   **Evidence-or-zero rule:** Each covered cell MUST cite the exact `file:line` where the assertion lives AND reproduce the assertion expression (not just the `describe`/`it` name). A criterion with no located `file:line` evidence counts as **NOT covered**; the task cannot be marked done. Do not declare a criterion absent without first searching the test files - show the search before concluding it is missing (mirror: evidence or zero, never a guess).

   **Spec-anchored outcome check:** For each covered criterion, derive the expected outcome from `spec.md` (or the task's "Done when" field) and confirm the test's asserted value matches it - not just that an assertion exists. Where the spec defines a precise outcome (e.g., a specific status code, a specific field value, a specific error message), the test assertion MUST target that exact outcome. Where the spec does not define a precise outcome, mark the cell as **⚠️ Spec-precision gap** and add a note; do NOT silently pass a vague assertion as if it were covered.

   Every `test` Scenario the task names has its test, and every "Done when" criterion, spec.md acceptance criterion and listed edge case that applies to this task maps to a concrete assertion in one of those tests. Nothing is required by code layer: the Scenarios set the tests, and no test exists without a Scenario (Check C).

   No criterion left unverified.

   **Check B - Non-shallow litmus.** Reject each of the following shallow patterns:
   - Assertion-free tests or `expect(true)` / `expect(1).toBe(1)` style tautologies
   - "No error thrown" as the only assertion - unless not-throwing IS the specified behavior
   - Asserting only on mock call counts when the actual output/state is what the criterion demands; a call is the outcome only when the behaviour is a message sent outside the system
   - Happy-path only when the task's "Done when" or spec.md lists edge cases

   **Payload/conjunction rule.** For each named field in an emitted event, returned object, or persisted record, apply a separate check:
   1. Open the constructed object at its `file:line` and confirm the field is present in the assertion.
   2. Confirm the assertion targets the field's **value or state**, not just the call that produced it.
   3. A present `emit(...)` / `return ...` / `save(...)` call does NOT prove the field - only an assertion on the result does.
   4. Asserting a method was called (spy/mock) != asserting the resulting state. Assert the resulting state. Assert a call only when the outcome is a message sent outside the system, such as a charge sent to the payment gateway or an email sent.

   Apply this check to every payload-bearing criterion before marking it covered.

   **Stack-agnostic litmus:** An assertion is shallow if it would still pass under a plausible *wrong* implementation. If so, strengthen it before committing.

   **Check C - Necessary (no tests beyond the spec).** Reverse-map every test this task wrote or touched to the one Scenario it proves. Build this table:

   | `file:line` + assertion expression | Proves Scenario | Keep? |
   | ---------------------------------- | --------------- | ----- |
   | `path/to/test.ts:42` - `expect(result.field).toBe(expected)` | [FEAT]-01.S1 | ✅ Keep / ❌ Remove |

   Any test that proves no Scenario → remove it (or back-fill a Scenario with the user's OK). A test with no requirement is scope creep - it proves nothing about the feature and expands scope beyond the spec. Do not write speculative "what if" tests, do not test framework or library behavior, and do not duplicate an assertion that is already covered at another layer for the same scenario.

   **Check D - Standards conformance.** Check this task's production code and tests against the Repo Standards in the spec's `## Standards` section and the Smell Baseline ([standards.md](standards.md) sections 1-2), plus any testing guidelines found in step 0 of tasks.md step 1.5 (naming, file locations, coverage thresholds). Fix violations; note the standards files followed.

   **Bound:** Tests prove the work; they do not expand it. Thoroughness is scoped to the feature + spec: the Scenarios set the tests, and existing tests for the same layer set no floor. Do not invent requirements or tests that have no spec anchor.

   **Anti-patterns - known verification cheats (treat any of these as an automatic Check failure):**

   | Anti-pattern | Why it fails |
   | ------------ | ------------ |
   | Committing before the gate check passes | Skips the deterministic verifier - the gate is not optional |
   | Asserting call count / spy invocation instead of the resulting state, when the behaviour is not a message sent outside the system | Proves the method ran, not that it did the right thing |
   | Marking a criterion covered without a `file:line` citation | Violates evidence-or-zero; suspicion of coverage is not coverage |
   | Weakening an assertion (making it less specific) to force a pass | Moves the goalposts instead of fixing the code |
   | Deleting or skipping a test to make the suite pass | Destroys coverage permanently; a failing test is a signal, not noise |
   | "Tested elsewhere" deferral without citing where | Coverage gaps hide behind vague claims; cite the file:line or it doesn't count |
   | Speculative "what if" tests with no spec anchor | Expands scope beyond the ceiling; remove them in Check C |
   | Testing framework or library behavior | Tests a dependency, not the feature; remove them in Check C |

   **On any failure** → rewrite or remove the affected test(s), re-run the gate, then re-run this review.

   *Honest caveat:* This is an inspection-based review (model judgment), complementary to - not a replacement for - the deterministic gate. The gate confirms the test suite runs; the feature-level discrimination sensor (step 9) confirms the tests can detect regressions. This review confirms the suite is meaningful and bounded.

   Add the two mapping tables and a one-line adequacy verdict to the Execution Template's Post-Gate section.

### 7. Status + Atomic Commit (same commit)

After the gate is green, close the task record **before** creating the commit, then commit code and status together. Never leave `tasks.md` still open after a successful task commit - a crash between those steps is how resume redoes finished work.

1. Mark the task complete in `tasks.md`. Update requirement traceability in `spec.md` if requirement IDs are used.
2. Create **one** atomic commit that includes the implementation, its tests, and those status/traceability updates.

Each task gets its own commit immediately after verification. Never batch multiple tasks into one commit.

**Format ([Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/)):**

```
<type>(<scope>): <description>

[optional body]

[optional footer(s)]
```

**Types:**

| Type       | When to use                                             |
| ---------- | ------------------------------------------------------- |
| `feat`     | New feature or capability                               |
| `fix`      | Bug fix                                                 |
| `refactor` | Code change that neither fixes a bug nor adds a feature |
| `docs`     | Documentation only                                      |
| `test`     | Adding or correcting tests                              |
| `style`    | Formatting, missing semicolons, etc. (no code change)   |
| `perf`     | Performance improvement                                 |
| `build`    | Build system or external dependencies                   |
| `ci`       | CI configuration files and scripts                      |
| `chore`    | Maintenance tasks that don't modify src or test files   |

**Scope:** Feature name or module area, lowercase, e.g., `auth`, `cart`, `api`

**Description rules:**

- Imperative mood ("add", not "added" or "adds")
- Lowercase first letter
- No period at the end
- Complete the sentence: "If applied, this commit will _[your description]_"

**Breaking changes:** Append `!` after type/scope AND add `BREAKING CHANGE:` footer:

```
feat(api)!: change authentication endpoint response format

BREAKING CHANGE: login endpoint now returns JWT in body instead of cookie
```

**Examples:**

```
feat(auth): add email validation to login form
```

```
fix(cart): prevent negative quantity on item decrement
```

```
refactor(api): extract token refresh logic into service

Move token refresh from inline handler to dedicated AuthTokenService
for reuse across multiple endpoints.
```

**Body lines the reviewers audit (include when they apply):**

```
Searched: money,amount,parse -> reused Money.from_str
Removed test: tests/test_cart.py::test_total_calls_sum - breaks the test rule; asserted sum() was called
```

**Rules:**

- One task = one commit
- Description references what was DONE, not what was planned
- Include only files listed in the task - plus the `tasks.md` / `spec.md` status updates for this task
- Never sneak in "while I'm here" changes
- If tests are part of the task, include them in the same commit

**Deterministic check.** Validate the message before committing: `python3 <skill-dir>/scripts/check_commit.py --message "<your message>"`. A non-zero exit means fix the format first. This makes the format rule enforceable instead of memory-dependent.

**Optional git-level guard (git only, no agent dependency).** In a git repo the same check can run on every commit by wiring it as a `commit-msg` hook, so a malformed message is rejected regardless of who or what drives the commit:

```bash
# from the repo root, one time (resolve <skill-dir> to the directory that contains this skill's SKILL.md):
ln -sf <skill-dir>/scripts/check_commit.py .git/hooks/commit-msg && chmod +x .git/hooks/commit-msg
```

This is a plain git hook, not tied to any editor or assistant. Skip it if the project manages hooks its own way (for example a pre-commit framework); the manual check above still applies.

### 8. Scope Guardrail

During implementation, you will notice things that could be improved, refactored, or added. **Do not act on them.** Instead:

- If it's a bug: surface it to the user. Do not fix it inside this Task.
- If it's an improvement idea: surface it to the user, in chat or in the batch report. Do not edit the plan on your own. Add an Out of Scope row with reason `deferred` to `spec.md` only when the user gives a go-ahead for that idea. An idea the user does not answer is not recorded anywhere.
- If it's related to the current task: only include it if it's in the "Done when" criteria

**The heuristic:** "Is this in my task definition?" If no, don't touch it.

**Blast radius (approval ≠ remote authority):** Execution Approval authorizes local implementation and local commits only. Before `git push`, force-push, deploy, production DB migration, or any other remote / externally visible / destructive operation, STOP and get an explicit go-ahead for that action - even if Execute was already approved.

### 9. Feature-Level Validation (after the LAST task - MANDATORY, always runs)

When the task you just completed is the **last task of the feature** (or of a priority group being delivered on its own, e.g. all P1 tasks), you MUST run feature-level validation before reporting the work as done. **This is not optional and is never prompted - it runs automatically.** Do not stop at the final task's commit.

**Author ≠ verifier.** An author checking their own work reapplies the mental model that may have produced the gaps. The Verifier is a fresh sub-agent that re-derives coverage from the spec independently - this separation is the quality gate, not a style preference.

**Layering:**
- Per-task adequacy self-check (steps 5-6): cheap, always runs, author does it, confirms each task in isolation.
- Feature-level validation (step 9): one trustworthy independent gate at completion, always-on, Verifier sub-agent does it.

**How to delegate to the Verifier:**
Dispatch a fresh sub-agent following the **Verifier** role described in [sub-agents.md](sub-agents.md). Provide it with:
- `spec.md` (Scenarios = source of truth)
- The git diff surface for this feature (commit range)
- The test files in scope
- `validate.md` as its operating checklist

**What the Verifier does** (full procedure in [sub-agents.md](sub-agents.md); operating checklist in [validate.md](validate.md)): a spec-anchored coverage check (evidence-or-zero, each asserted value matched to the spec outcome) plus a discrimination sensor (behavior-level mutations run in a scratch state and then discarded), after which it writes `.specs/features/[feature]/validation.md` (PASS/FAIL, per-AC evidence, sensor result, diff range) and returns a compact verdict + ranked gaps in chat. It runs read-only over the real tree and does NOT fix.

If you are unsure whether more tasks remain, check `tasks.md`: if every task is marked complete, dispatch the Verifier now.

**When the Verifier returns FAIL: one fix Ticket for that round.** The Verifier does not fix anything; the orchestrator turns its ranked gaps into fix tasks in `tasks.md`, following [tickets.md](tickets.md) section 2:

1. Append one fix task per gap to the Task Breakdown, in the usual Task shape, each with a `**Fixes**` field naming the gap (the Scenario ID and what is missing).
2. Append **one new Ticket for the round** at the end of `## Tickets`, with the next free `K` number and the title `Fix Verifier round <r>`, where `<r>` is 1 for the first failed round, 2 for the second, and so on. Its `**Tasks**` field lists every fix task of that round. Its `**Blocked by**` field names the Tickets whose Scenarios have the gaps. Its `**Covers**` field names the Scenarios the gaps are in. Never add a fix task to a finished Ticket, and never leave a fix task outside a Ticket.
3. Add a phase for the fix Ticket to the Execution Plan, run `python3 <skill-dir>/scripts/validate_tasks.py <feature>`, and commit the plan change on its own (`docs(tasks): add fix Ticket for Verifier round <r>`).
4. Route the fix tasks to an implementer. Each one runs the full per-task cycle above (steps 1-7). Then re-dispatch the Verifier.

Example: `tasks.md` has Tickets `K1` and `K2`, and the Verifier's first round reports two gaps, both in Scenarios that `K2` covers (`CSV-02.S1` and `CSV-04.S2`). You append fix tasks `T9` and `T10` and this Ticket:

```markdown
### K3: Fix Verifier round 1
**Delivers**: closes the two gaps of Verifier round 1 (CSV-02.S1 empty file, CSV-04.S2 rounding)
**Covers**: CSV-02.S1, CSV-04.S2
**Blocked by**: K2
**Tasks**: T9, T10
```

A second failed round adds a second fix Ticket (`Fix Verifier round 2`); it does not reopen the first. The fix→re-verify loop is bounded to **3 iterations** before escalating to the user.

**When the Verifier returns PASS: say `/code-review` is available, and stop.** Execute is finished. Your closing message to the human gives the verdict, the path of `validation.md`, and one sentence saying that the Change Review is available: they can run `/code-review` when they want one. Then stop and wait.

- Never run `/code-review` yourself, and never dispatch the `change-reviewer` agent. Only the human starts a Change Review ([review.md](review.md)).
- Do not create a `change-review-<n>.md` file, and do not write review Findings of your own in its place.
- Do not push, open a pull request or publish Tickets as part of finishing. Each of those needs its own explicit go-ahead.

---

## Execution Template

```markdown
## Implementing T[X]: [Task Title]

**Reading**: task definition from tasks.md
**Dependencies**: [All done? ✅ | Blocked by: TY]
**Tests**: [unit/e2e/integration/none]
**Gate**: [quick/full/build]

### Pre-Implementation (MANDATORY)

- **Execution Approval**: [spec-review-N.md, all Findings dispositioned, go given on <date>]
- **Assumptions**: [state explicitly]
- **Files to touch**: [list ONLY these]
- **Success criteria**: [how to verify]

### Search before adding

- New symbols: [list] · Searched: [terms] → [reused X | none equivalent]

### Tests: one per Scenario

- Test file(s): [paths]
- Scenarios proved: [IDs]; each test carries its Scenario text verbatim
- Red run (before any production edit): [command + the failure seen, per Scenario | none - no `test` Scenario]
- Touched pre-existing tests: [claimed by <ID> | removed (Removed test: line) | none]

### Implement

[Write minimum code to pass tests]

- Green run: [command + pass count]
- Tests modified: None
- Tests skipped/deleted: None

### VERIFY: Gate Check

- Command: [gate check command]
- Result: [X passed, 0 failed]
- `validate_scenarios.py --only [test Scenario IDs] --since HEAD`: [0 errors | skipped - only inspect Scenarios]
- Test count: [N - matches planned test count]

### Post-Gate

- [x] No SPEC_DEVIATION (or markers added)
- [x] No unnecessary changes made
- [x] Matches existing patterns

**Test Adequacy Review:**

*Check A - Sufficient (coverage mapping):*

| Done-when criterion / spec AC / listed edge case | `file:line` + assertion expression | Spec-defined outcome | Covered? |
| ------------------------------------------------- | ---------------------------------- | -------------------- | -------- |
| [criterion] | `path/to/test.ts:42` - `expect(result.field).toBe(expected)` | [spec value] | ✅ Yes / ⚠️ Gap |

*Check C - Necessary (reverse mapping):*

| `file:line` + assertion expression | Proves Scenario | Keep? |
| ---------------------------------- | --------------- | ----- |
| `path/to/test.ts:42` - `expect(result.field).toBe(expected)` | [FEAT]-01.S1 | ✅ Keep |

- [ ] Check A: every criterion covered with `file:line` evidence; spec-defined outcomes matched or gap flagged; one test per `test` Scenario
- [ ] Check B: no shallow assertions; payload/conjunction rule applied to every payload-bearing criterion
- [ ] Check C: every test proves exactly one Scenario - no speculative or Unclaimed Tests
- [ ] Check D: standards conformance - [Repo Standard files followed + Smell Baseline, or "none found - Smell Baseline only"]

**Verdict**: [All criteria covered, spec outcomes matched, no shallow assertions, all tests necessary] / [Rewritten: describe what was fixed]

**Status**: ✅ Complete | ❌ Blocked | ⚠️ Partial
```

**After the LAST task:** dispatch the Verifier sub-agent (see step 9 and [sub-agents.md](sub-agents.md)) for independent feature-level validation, including the spec-anchored check and discrimination sensor. Validation always runs automatically - never prompted. Execute is not done until the Verifier reports PASS and the validation report is written, confirmed deterministically by `python3 <skill-dir>/scripts/validate_state.py <feature>` (exit non-zero = not done); see [validate.md](validate.md). A FAIL round adds one fix Ticket holding that round's fix tasks. After PASS, tell the human that `/code-review` is available and stop; never run it yourself (step 9).

---

## Tips

- **One task at a time** - Focus prevents errors
- **Tools matter** - Wrong MCP = wrong approach
- **Reuses save tokens** - Copy patterns, don't reinvent
- **Status then commit, same commit** - Mark `tasks.md` complete before the atomic commit and include that update in it
- **Stay surgical** - Touch only what's necessary
- **Commit per task** - Clean git history enables bisect and rollback
- **Never "while I'm here"** - Scope creep during implementation is the #1 quality killer
- **Execution Approval first** - planning agreement is provisional; build only after `/spec-review` and an explicit go
- **Search before adding** - every new exported symbol gets a graph search and a `Searched:` line
- **Approval is local** - Push, deploy, and other remote/destructive ops need an explicit go-ahead
- **Learn from mistakes** - If something goes wrong, surface it to the user so it informs the next task
- **Red before green** - the `tdd` loop runs per Task: see each `test` Scenario's test fail before writing the code that passes it
- **Don't stop at the last commit** - Feature-level validation (step 9) is the final step of Execute, not optional
- **One fix Ticket per Verifier round** - gaps become fix tasks, and all of a round's fix tasks go into one new Ticket
- **`/code-review` is the human's** - after the Verifier passes, say it is available and stop; never run it or dispatch the reviewer
- **Ideas are surfaced, not added** - an Out of Scope row is written only on the user's go-ahead
- **Plain voice in prose** - Commit bodies and the validation summary follow the writing rules in [coding-principles.md](coding-principles.md): lead with what changed, no filler
- **Validate the commit message** - `python3 <skill-dir>/scripts/check_commit.py --message "..."` before committing

---

## Pause / End of Session

When work is interrupted, paused, or a session ends before the feature is complete:

1. Open `.specs/STATE.md`.
2. Locate the `## Handoff` section.
3. **Replace only that section's body** with the current snapshot (feature, phase/task, completed, in-progress `file:line`, next step, blockers, uncommitted files, branch). See [memory.md](memory.md) for the exact format.
4. Write nothing else to the file. `STATE.md` holds only the Handoff; Decisions live in Grilling Records under `.specs/decisions/`. An older `STATE.md` may still have a `## Decisions` section: it is a legacy decision source ([decisions.md](decisions.md) section 3), so leave it exactly as it is and never add to it.

**Section-scoped write (critical):** Replace the content between the `## Handoff` header and the next `##` header (or end of file). Never overwrite the full file - doing so would silently destroy a legacy `## Decisions` section that other sessions still read.
