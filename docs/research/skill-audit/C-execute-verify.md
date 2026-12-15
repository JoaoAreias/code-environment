# Audit C: Execute and verify

Files audited (14,489 words), all under `/home/joaoareias/code-environment/skills/`:

| File | Words | Who read it in the trial |
| --- | --- | --- |
| `spec-driven/references/implement.md` | 5,728 | main agent |
| `spec-driven/references/sub-agents.md` | 1,824 | Verifier only (the main agent never opened it) |
| `spec-driven/references/validate.md` | 3,865 | Verifier only (the main agent never opened it) |
| `tdd/SKILL.md` | 1,554 | main agent |
| `tdd/mocking.md` | 1,054 | nobody |
| `tdd/tests.md` | 464 | nobody |

**Result in one paragraph.** About 2,100 words would carry everything the main agent needs for Execute, against 7,282 it read and 10,624 these six files told it to read. About 1,550 words would carry everything the Verifier needs, against 5,689 it read. The parts that worked in the trial are the short, script-backed ones (the gate command, `validate_scenarios.py`, `check_commit.py`, the sensor, `validate_state.py`). The longest sections are self-inspection in prose, and the trial's model skipped or collapsed them without anyone noticing: the 1,091-word Test Adequacy Review produced one sentence per Task, and the search before adding never ran although its `Searched:` line was written.

## How to read this file

Abbreviations in the "Also stated in" and "Enforced by" columns:

| Short | File |
| --- | --- |
| `impl` | `skills/spec-driven/references/implement.md` |
| `sub` | `skills/spec-driven/references/sub-agents.md` |
| `val` | `skills/spec-driven/references/validate.md` |
| `tdd` | `skills/tdd/SKILL.md` |
| `mock` | `skills/tdd/mocking.md` |
| `tests` | `skills/tdd/tests.md` |
| `SKILL` | `skills/spec-driven/SKILL.md` |
| `std` | `skills/spec-driven/references/standards.md` |
| `cp` | `skills/spec-driven/references/coding-principles.md` |
| `dec` | `skills/spec-driven/references/decisions.md` |
| `tasks`, `tickets`, `review`, `specify`, `lessons`, `memory` | the reference of that name under `skills/spec-driven/references/` |
| `CR` | `agents/change-reviewer.md` |
| `CTX` | `CONTEXT.md` |

Scripts are named in full and live in `skills/spec-driven/scripts/`. "Main path" means text the reader meets on a normal run. Word counts after treatment are estimates.

Trial evidence, with the names used below:

- **turn-10**: `/home/joaoareias/Documents/sdd-trials/2026-12-11-glm-5.3-flash-omp/transcripts/turn-10.txt` (line numbers of that file).
- **main session entry N**: line N (counted from 0) of the main agent's `.jsonl` session file. I used it where the transcript is shortened.
- **Verifier session entry N**: line N of `sessions/.../Verifier.jsonl`. `Verifier.md` holds only the final JSON verdict; the `.jsonl` holds every call and the reasoning.
- **Report**: `project/.specs/features/conversation-delete-search/validation.md`.

Defects I found that the trial write-up does not list are marked **new**. There are nine; section 0 lists them.

---

## 0. The per-Task cycle, step by step, against the trial

### 0.1 Steps `implement.md` tells the agent to perform

"Once" steps run before the first Task. The others run for every Task. The trial had three Tasks, run in the order T3, T1 (abandoned at its gate), T2, T1.

| # | Step | Source | Did the trial's model do it? |
| --- | --- | --- | --- |
| Once 1 | Confirm Execution Approval | impl L13 | Yes. "spec-review-1.md, all 5 Findings dispositioned, go given 2026-12-11" (turn-10 L18). |
| Once 2 | Read the Decisions that bind the work, by the read rule in decisions.md | impl L15 | No. `decisions.md` was never read in the whole run. `summary.md`, the `chat-ui` record and the feature's own record were read at Specify, in the same session (main session entries 15, 46, 66), and not again. |
| Once 3 | Read coding-principles.md and standards.md | impl L17 | No. coding-principles.md was read in turn 7, while the plan was written (entry 129). standards.md was never read. The model's reasoning: "skip full standards.md (the operative rules are quoted everywhere)" (entry 259). **new** |
| Once 4 | Count the Tasks; above about 8, offer batch workers and wait | impl L41 | Yes. "Three tasks, one phase, inline" (turn-10 L9). |
| Once 5 | Confirm tasks.md exists; build only from it | impl L45-47 | Yes. |
| Once 6 | Load the tdd skill | impl L75 | Yes, by reading the file at its path (turn-10 L5). `mocking.md` and `tests.md` were not opened. |
| Once 7 | tdd's reads before the first test: glossary, Decisions, legacy sources, with the `fd` listings | tdd L16-26 | No. None of these ran in the Execute turn. |
| 1 | Pick the Task | impl L51 | Yes. |
| 2 | Check `Depends on` and the Ticket's `Blocked by` | impl L55 | Partly. Stated for T1 only ("T3 done", turn-10 L58). `Blocked by` was never mentioned. |
| 3 | State assumptions, files to touch, success criteria; state files, approach, success | impl L19-23, L63-67 | Partly. Done for T3 and the first T1 attempt (turn-10 L17-21, L57-61). Not done for T2 or the second T1. "Approach" never appeared. |
| 4 | Search before adding: `graphify update .`, `graph_queries.py symbols`, `graphify query`, `rg`; note the search | impl L71 | No. No search command ran in the Execute turn (entries 256 to 481 hold no graphify, graph_queries or search call). The line "Searched: delete, remove, conversation (graph + grep, SR1 confirmed) → none equivalent" was written in chat (turn-10 L64), and commits `277a661` and `95f8764` carry `Searched:` lines. **new** |
| 5 | For each `test` Scenario, one at a time, write its test | impl L75-77 | No. T1: three tests in one edit (turn-10 L68; mistake 11). T2: six tests in one file write (turn-10 L118). **new** for T2. T3 has one Scenario. |
| 6 | Put the Scenario ID and its verbatim Given/When/Then in the docstring | impl L86 | Yes. `validate_scenarios.py` reported 0 errors at every gate. |
| 7 | Assert the Scenario's outcome through the public interface | impl L87 | Yes. All assertions go through `TestClient`. Given state was seeded by writing the module's dicts, which the Spec Review had allowed (SR1-F2). |
| 8 | Draw the mock line as rule 4 says | impl L88 | Not exercised. The feature has no collaborator. |
| 9 | Run the test and see it fail for the reason the Scenario describes | impl L77 | Partly. T3 passed at once because the behaviour existed; the model said so (turn-10 L29), which L77 allows. T1: 3 failed. T2: 4 failed and 2 passed before any code (turn-10 L121-124), said in one clause. |
| 10 | Report the failing run before editing production code | impl L77 | Yes, in one line, but inaccurately: "3 DEL tests fail with 405 Method Not Allowed" twice (turn-10 L78, L214) while the captured output shows `assert 404 == 204` (turn-10 L75, L211). **new** |
| 11 | Write the minimum code, run again, report the pass | impl L78, L104 | Yes. The first T1 attempt could not go green: DEL-01.S1 needs T2's filter (mistake 3). |
| 12 | Refactor only what this cycle wrote | impl L79 | Nothing to refactor. |
| 13 | Never weaken, delete or skip a Scenario-proving test | impl L92-94 | Yes. |
| 14 | A touched pre-existing test is claimed or removed | impl L95-96 | Not exercised. |
| 15 | Touch only the listed files | impl L115 | Yes by file. By hunk, no: T1's endpoint stayed in `api.py` and went into T2's commit (mistake 4). |
| 16 | Step 4c, a Task that changes an earlier spec | impl L118-126 | Not exercised. |
| 17 | Run the Task's gate command | impl L130-133 | Yes, three times (`make check && uv run pytest tests/api`). |
| 18 | Run `validate_scenarios.py <feature> --only <ids> --since HEAD` | impl L134 | Yes, three times. |
| 19 | Confirm the test count | impl L135, L153 | As a tick only. T2's Done-when box reads "Test count: 10 tests pass" and was ticked in commit `277a661`, whose test file holds 7 tests. T1's box reads "4 tests pass" and is ticked while 10 pass. The numbers were written for the original order and never corrected. **new** |
| 20 | Add a `SPEC_DEVIATION` marker where the code departs from spec or design | impl L154-159 | Not needed. The change of Task order is a plan change, and it was reported in chat. |
| 21 | Ask whether a senior engineer would call it overcomplicated | impl L161-163 | In a clause, by citing complexity scores. |
| 22 | Test Adequacy Review, Check A: build and output the coverage table with `file:line`, assertion and spec outcome | impl L169-181 | No. One sentence per Task (turn-10 L37, L142, L230). T3's sentence cites one `file:line`; the others cite none. No table. **new** |
| 23 | Check B: reject shallow tests; apply the payload rule to each field | impl L183-197 | One clause ("no shallow or speculative tests"). |
| 24 | Check C: build the reverse table from each test to its Scenario | impl L199-205 | No table. |
| 25 | Check D: check against Repo Standards and the Smell Baseline | impl L207 | One clause. standards.md was never read. |
| 26 | Put both tables and a verdict in the chat report | impl L228 | Verdict line only ("Verdict: complete"). |
| 27 | Mark the Task complete in tasks.md before the commit | impl L232-234 | Yes. The Done-when boxes were ticked first (with the two wrong counts of step 19). |
| 28 | Update requirement traceability in spec.md | impl L234 | Yes, to "Implementing". Nothing later set it to a final value (mistake 12). |
| 29 | Validate the message with `check_commit.py` | impl L313 | Yes, on the subject line only. The bodies of the T2 and T1 commits were not passed to it. |
| 30 | One commit per Task with code, tests and status | impl L235-237, L305-311 | T3 and T1 yes. T2's commit also held T1's endpoint; it was amended twice, and the first amend deleted `create_conversation` (mistake 4). |
| 31 | Body lines `Searched:` and `Removed test:` | impl L298-303 | `Searched:` present on T2 and T1, without a search behind it (step 4). |
| 32 | Do not act on things outside the Task; surface them | impl L326-332 | Yes for code. The model changed the Task order in tasks.md without asking, ran `validate_tasks.py`, committed it as `docs(tasks): ...` (turn-10 L92-113) and reported it in the closing message. |
| 33 | No remote or destructive action without a go-ahead | impl L334 | Yes. |
| 34 | Print the Execution Template | impl L384-455 | Partly. Its headings were used for T3 and the first T1. The Post-Gate checklist and tables never appeared. |
| Last 1 | Dispatch the Verifier with spec.md, the diff range, the test files and validate.md | impl L346-351 | Yes, to omp's generic `reviewer` agent with a prompt the model wrote. The prompt also listed five faults to inject, gave the scenario command without `--since` and without `--all`, and told the Verifier to read sub-agents.md. **new** |
| Last 2 | Run `validate_state.py` | impl L457 | Yes, 0 errors. |
| Last 3 | On PASS: give the verdict and the report path, say `/code-review` is available, stop | impl L376-380 | Yes. It also committed validation.md (turn-10 L250), which no step asks for or forbids. |

Count: 44 steps. Five had nothing to act on in this run (8, 12, 14, 16, 20). Of the other 39, 20 were done as written, 12 partly and 7 not at all. Every step that is a pass-or-fail check was done (17, 18, 29, Last 2). None of the 7 that were not done has a check behind it; one of them (step 4) names commands, and nothing fails when they do not run.

### 0.2 Steps `validate.md` gives the Verifier

| Step | Source | Did the Verifier do it? |
| --- | --- | --- |
| 1. Check completed Tasks | val L28-33 | Yes (Report L18-24). It did not notice the two wrong "Test count" ticks. |
| 2. One row per Scenario with outcome, `file:line`, assertion, result | val L37-53 | Yes, ten rows (Report L40-51). |
| 2. Run `validate_scenarios.py <feature> --since <base>` after the table is written | val L55 | Partly. Run without `--since`, before the table existed (Verifier session entry 35), and not again. The Report (L53) says "run after the table was written". **new** |
| 2. Run `validate_scenarios.py --all`; every error is a gap | val L57-59 | Run: 34 errors. Waived as "pre-existing" (mistake 9). Its reasoning quotes L57-59 and then overrides it (entry 51). |
| 3. Check edge cases | val L69-74 | Not done. The Report has no such section. |
| 4. Build gate; test integrity | val L76-92 | Yes: 46 passed. The "36 before" was 46 minus 10, not a measurement (entry 51). |
| 5. Sensor in an isolated scratch; baseline porcelain; kill each mutant; verify isolation | val L100-112 | Yes, with file copies. The first baseline run imported the real package; the Verifier noticed and fixed it with `PYTHONPATH` (entries 54-57). |
| 5. Tier: 1 to 3 mutations | val L121 | No: 8 (mistake 10). Reasoning: "lightweight 1-3 recommended, but task says e.g. list several; I'll do ~6" (entry 51). |
| 6. Code Quality Check against coding-principles.md and standards.md | val L128-148 | As ticks. Neither file was read. The row "Repo Standards: none found beyond Smell Baseline" (Report L112) contradicts the spec's `## Standards` section, which lists three. **new** |
| 7. Interactive UAT | val L150-178 | Not applicable, and impossible for a sub-agent. |
| 8. Fix plans | val L180-205 | Not applicable (PASS). |
| 9. Write the report from the template | val L207-212, L241-378 | Partly. Five template sections are absent: UAT, Edge Cases, Fix Plans, Traceability Update, Summary. `validate_state.py` passed. |
| 9. Run `validate_state.py` | val L214 | Yes. |
| 9. Return the compact chat summary | val L222-237 | No. omp's `reviewer` agent has its own output schema, so the verdict came back as JSON. |
| 10. Distill lessons | val L216-218 | "Clean PASS, no signal" (entry 90). |

---

## 1. `spec-driven/references/implement.md` (5,728 words)

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L10` Execute, 85w | One Task at a time: plan, test, implement, verify, commit. Verifier PASS ends Execute. | main agent, batch worker | Execute, on opening the file | none new | prose only | SKILL L27-34, L111; impl L376, L457 | followed | SHRINK to 30w | Keep the cycle line. The Change Review paragraph restates step 9. |
| `L11-L14` Execution Approval first, 54w | Write no code until the human says execute, after a dispositioned Spec Review. | main agent | Execute, before the first Task | O3 (only a reviewed plan is built), O7 | the human. On the agent's side prose only; `prep_review.py:disposition_status` (L112) can already read Dispositions but is not run here | SKILL L33, L53, L72; review L14-21; tasks L214; CTX L40, L178; impl L396, L470 | followed | KEEP | The one gate before code. It is stated in ten places across files; this is the place that needs it. |
| `L15-L16` Read the Decisions, 77w | Follow decisions.md's read rule. Never write a Decision. Stop on a conflict. | main agent, batch worker | before the first Task | O3 | prose only; CR L69 audits departures from user Decisions, if a Change Review runs | SKILL L40, L128; tdd L19-26; dec L3; std L17 | broken, harmless here (decisions.md never read; records read at Specify, not at Execute) | SHRINK to 35w | Name the files to read (the feature's Grilling Record, and the records `summary.md` lists for the touched paths) instead of pointing at a 1,844-word rule. |
| `L17-L26` Read principles and standards; state three things, 45w | Read coding-principles and standards. State assumptions, files to touch, success criteria. | main agent, batch worker | before each Task | O6, O9, O7 | prose only | impl L59-67, L396-399; cp L9-11; SKILL L130-131 | partly: statements made for two of four Task runs; standards.md never read (entry 259) | SHRINK to 25w | The Task's `Where` and `Done when` already give files and success. Only "assumptions" is new. Three copies with three different field lists. |
| `L27-L42` Batch worker context; assess delegation, 245w | Above 8 Tasks, offer batch workers and wait; a worker runs its batch in order. | main agent; batch worker | before the first Task, only when tasks.md has more than 8 Tasks | none (it manages context size) | prose only | SKILL L53, L151-155; sub L14-38, L51-71 | followed (3 Tasks, inline) | MOVE, 20w pointer stays | Trigger: tasks.md has more than 8 Tasks. This is the third copy of sub-agents.md's rule. |
| `L43-L48` 0. Work only from tasks.md, 82w | Build only the Tasks in tasks.md. No tasks.md means stop. | main agent | before the first Task | O3, O9 | prose only (`validate_tasks.py` checks the file's shape, not that Execute used it) | SKILL L36, L71 | followed | SHRINK to 35w | Drop the restated "Tasks is never skipped". |
| `L49-L58` 1. Pick Task; 2. Verify Dependencies, 47w | Take the next Task. Check `Depends on` and the Ticket's `Blocked by`. Ask if blocked. | main agent, batch worker | each Task, first | O3, O1 | `validate_tasks.py` checks stated dependencies for consistency (forward phase L282, diagram L306-308), never a missing one. The gate catches a missing one | tasks L294 (the field) | followed; the missing dependency surfaced only at the gate (mistake 3) | KEEP | Cheap. It lacks a rule for "the gate shows the plan's order is wrong" (see Problems 3). |
| `L59-L68` 3. State Implementation Plan, 19w | State files, approach and success before code. | main agent, batch worker | each Task | as L17-L26 | prose only | impl L17-23, L396-399 | partly ("Approach" never stated) | SHRINK to 0 | Merge into the L17-L26 line. |
| `L69-L72` 3.5 Search Before You Add, 62w | Before a new exported symbol, search with graphify, graph_queries and rg. Reuse. Note `Searched:`. | main agent, batch worker | each Task, before creating a new exported function, class, module or endpoint | O4 | prose only. `check_commit.py` reads the header only (L60-86). CR L68 re-runs `Searched:` lines, if a Change Review runs | SKILL L35; std L124-140; cp L26; impl L298-303, L401-403, L471 | broken (**new**; its root is mistake 1): no search ran in the Execute turn, yet the `Searched:` lines were written | SCRIPT, 30w stay | One command checks graphify is on PATH (`prep_review.py:ensure_graphify`, L138, already does this for the reviewers), runs `graphify update .`, `graph_queries.py symbols --match` (L101) and `rg`, and prints the `Searched:` line. The gate then fails when `graph_queries.py new-symbols --since HEAD` (L137) lists symbols and the commit message has no `Searched:` line. |
| `L73-L82` 4. The tdd loop, 220w | Load tdd. Per `test` Scenario, one at a time: red, green, small refactor. | main agent, batch worker | each Task, before its first test | O5, O6, O9 | prose only (the sensor later proves the tests can fail: val L94) | tdd L8, L49-51, L59, L63-66; impl L409, L474 | red before green followed; one at a time broken (mistake 11, and T2); red reason misreported (**new**) | SHRINK to 90w | Keep one copy of the loop, here or in tdd L61-67. Drop the seams sentence (tdd L49 has it) and the list of harness tool names. |
| `L83-L87` Rules 1-3, 126w | One test per `test` Scenario, carrying its ID and verbatim text, asserting its outcome. | main agent, batch worker | each Task, writing a test | O5, O7 (a vague outcome is reported, not hidden) | `validate_scenarios.py`: missing test L175-176; missing or drifted text L130-136; more than one Scenario per test L124-125; unknown ID L127-129. "Asserts the Then outcome" is checked by the Verifier (val L39-42) | SKILL L29; std L52-64; tdd L39; val L63-65 | followed | KEEP | Script-backed, and it worked. |
| `L88-L89` Rule 4, the mock line, 264w | Run the Scenario's behaviour for real; fake only what lies outside; how to fake. | main agent, batch worker | writing a test for code that has a dependency outside the Scenario's behaviour | O5, O2 | prose only; CR L55-57 if a Change Review runs | mock L3-8, L84-86 (the source); std L68-71 (third full copy); tdd L57; tests L5, L52-55 | not exercised (no collaborator) | SHRINK to 50w | Third near-verbatim copy of one paragraph. Keep two sentences and the trigger that opens mocking.md. |
| `L90-L94`, `L98-L99` Hard constraints 1-3 and the STOP rule, 78w | Never weaken, delete or skip a Scenario-proving test. If one looks wrong, stop and ask. | main agent, batch worker | each Task | O5, O7 | `validate_scenarios.py` catches a deleted proving test (L175-176). A weakened assertion is caught only by the Verifier's outcome check (val L41) | SKILL L31; cp L39-45; impl L108-109, L218-219; val L88-92 | followed | KEEP | |
| `L95-L97` Touch it, claim it or drop it; rule-breaking tests, 175w | A touched pre-existing test is claimed by a back-filled Scenario, or removed and recorded. | main agent, batch worker | only when the Task modifies or breaks a test that existed before this feature | O5, O6 (no Legacy Path), O7 | `validate_scenarios.py --since`: Unclaimed Test touched (L141-144). The `Removed test:` line: CR L59 only | SKILL L31; cp L44; std L111-120; val L144 | not exercised | MOVE, 15w pointer stays | Trigger: the Task touches a pre-existing test, or the script prints "Unclaimed Test touched". std L111-120 holds the full rule already. |
| `L100-L101` No tests, 28w | A Task with no `test` Scenario skips red and goes to 4b. | main agent, batch worker | each Task whose `Tests` is `none` or inspect-only | O6 | prose only | tdd L66 | not exercised | KEEP | |
| `L102-L117` 4b. Implement, 104w | Write the minimum code that passes. Touch only listed files. No scope creep. | main agent, batch worker | each Task, the green step | O6, O9 | prose only; CR if run | cp L21-35; impl L78, L98, L309-310, L326-332; tdd L63 | followed for scope (19 lines); T1's code entered T2's commit (mistake 4) | SHRINK to 30w | Every line restates L78, L92-98 or coding-principles. |
| `L118-L127` 4c. A Task that changes an earlier spec, 211w | Rewrite the earlier spec, add `Changed` lines and update its tests, in one commit. | main agent, batch worker | only when spec.md has `## Changes to Earlier Specs` | O1, O5 (earlier features' proofs stay true) | `validate_scenarios.py`: retired Scenario still claimed L139-140; drift L130-136; `--all` L149-157 | specify step 3.6 (L196); tasks step 2.2; CTX L177 | not exercised | MOVE, 15w pointer stays | Trigger: the Task names an earlier feature's spec. |
| `L128-L136` 5. Gate Check, 168w | Run the Task's gate command and `validate_scenarios.py --only --since HEAD`; non-zero means stop. | main agent, batch worker | each Task, after green | O1, O5 | the test runner's exit code; `validate_scenarios.py` exit code (L208). Nothing checks that the agent ran them before committing | SKILL L30, L47; tasks L301-303; impl L215, L420-425 | followed, all three Tasks | SHRINK to 90w | 80 words explain which IDs not to pass. Let `--only` skip `inspect` IDs itself; today `check_inspect` (L89-100) errors on them. |
| `L137-L148` Tiered gates table, 104w | Which gate level each kind of Task gets. | main agent, at Tasks | Tasks phase, when a Task's `Gate` field is written | O1 | prose only | tasks L111-115, in other words | not applied: all three Tasks were planned `Gate: quick`, the last of the phase included; only the Verifier ran the full suite | SHRINK to 20w | The Task's `Gate` field decides (L132). The table belongs to Tasks and disagrees with tasks.md's wording. |
| `L149-L164` 6. Post-gate items 1-3, 72w | Re-check the test count. Mark departures with `SPEC_DEVIATION`. Ask the senior-engineer question. | main agent, batch worker | each Task, after the gate | O7 (the deviation marker), O6 | prose only; CR L54, L69, L71 read the marker; `lessons.py` has the signal `spec_deviation` (L47) | impl L135; val L88-92; cp L11, L57 | followed in a clause; no marker was needed | SHRINK to 40w | Keep the marker: it is the one channel for an honest departure. The test count is step 5.4 again, and the question is cp L57. |
| `L165-L229` 6.4 Test Adequacy Review, 1,091w | Before the commit, output two mapping tables, reject shallow tests, check standards. | main agent, batch worker | each Task, after the gate, before the commit | O5, O6 (no tests beyond the spec), O7 | prose only for the author. The same checks run later and independently: `validate_scenarios.py` (L124-144, L175), the Verifier's outcome table (val L39-53), the sensor (val L94-126), the Change Reviewer (CR L55-63) | val L35-67, L141-146; std L82-99; impl L90-98, L433-452 | broken (**new**): one sentence per Task; neither table was ever output; nobody noticed | SHRINK to 90w | The longest section in my six files is self-inspection. The file's own L340 says an author re-checking "reapplies the mental model that may have produced the gaps". Keep three questions per test. Cut both tables, the payload rule (a third wording of "assert state, not the call"), the cheat table (L92-94 again), the caveat and the bound. |
| `L230-L238` 7. Status, then commit, 83w | Tick the Task in tasks.md, then make one commit with code, tests and the tick. | main agent, batch worker | each Task, after the checks | O7, O9 | prose only. `validate_state.py:_appears_complete` (L77-95) reads unticked boxes; CR L66 audits | SKILL L31; impl L307, L466 | followed, with mistake 4 and two false "Test count" ticks (**new**) | SHRINK to 50w | Say what "complete" means (the Done-when boxes). Drop the crash rationale. |
| `L234-L235` (the traceability half), 14w | Update requirement traceability in spec.md. | main agent, batch worker | each Task | none | prose only. CR L67 audits rows "marked Verified", a value no step writes | SKILL L31; val L354-361, L397; specify L503-513 | broken (mistake 12) | DELETE | No step names the value to write or sets it after PASS. One reader goes with it: CR L67. |
| `L239-L297` Conventional Commits format, 231w | Header format, type list, description rules, breaking-change footer, examples. | main agent, batch worker | each Task, writing the commit message | O7 (weak) | `check_commit.py:check`: header regex L36, L64-67; types L35, L73; lowercase and no period L78-81; `!` needs a footer L83-86 | SKILL L48 | followed (checker passed three times) | SHRINK to 30w | The script's error messages teach the format. Keep one line and one example. |
| `L298-L304` Body lines, 28w | Put `Searched:` and `Removed test:` in the commit body when they apply. | main agent, batch worker | each Task | O4, O7 | CR L59, L68 only | std L118-120, L138 | followed in form (see L69-L72) | KEEP | |
| `L305-L312` Commit rules, 58w | One Task, one commit. Only the Task's files. No "while I'm here". | main agent, batch worker | each Task | O9 | prose only | impl L237, L115-116, L326-332, L463-469 | broken, then repaired (mistake 4) | SHRINK to 20w | Fourth statement of this rule in this file. |
| `L313-L314` Deterministic check, 29w | Run `check_commit.py` on the message before committing. | main agent, batch worker | each Task | O7 (weak) | `check_commit.py` | SKILL L48; impl L480 | followed | KEEP | |
| `L315-L323` Optional git hook, 102w | Wire `check_commit.py` as a `commit-msg` hook, once. | the human, at setup | never during a Task | none on a run | none | `check_commit.py` L9-14; SKILL L48 | not exercised | MOVE | Trigger: the human asks to enforce the commit format in git. Better still, `install.sh` offers it, and the check stops depending on the model. |
| `L324-L333` 8. Scope Guardrail, 129w | Do not act on bugs or ideas outside the Task. Surface them. | main agent, batch worker | whenever something outside the Task is noticed | O9, O6, O7 | prose only; CR if run | cp L30-35, L51; impl L115-116, L310, L469, L478 | followed for code; the Task order was changed without asking, and reported | SHRINK to 60w | |
| `L334-L335` Blast radius, 49w | Execution Approval covers local work only. Ask before push, deploy or destructive actions. | main agent, batch worker | before any remote or destructive command | none of the nine (operational safety) | prose only | SKILL L34 (always loaded); review L21; impl L380, L472 | followed | SHRINK to 15w | SKILL.md carries it on every run. I keep a line because the harm cannot be undone; the owner should confirm, since it maps to no outcome. |
| `L336-L345` 9. Always runs; author is not verifier; layering, 147w | After the last Task, validation runs unasked, by a fresh sub-agent. | main agent | after the last Task's commit | O1, O5, O7 | `validate_state.py:_check_feature` L98-121 | SKILL L32, L157; sub L88-92; val L9; impl L457, L475 | followed | SHRINK to 30w | The rationale and "Layering" go. |
| `L346-L356` How to delegate; what the Verifier does, 141w | Dispatch a sub-agent "following the Verifier role" with spec, diff range, tests and validate.md. | main agent | after the last Task's commit | O5, O7 (independence) | prose only. There is no agent file and no prepared context. The reviewers have both: `prep_review.py` modes `spec` and `change` (L505), and "verbatim ... Add nothing" (`skills/spec-review/SKILL.md` L13) | sub L94-106; SKILL L157 | followed in form; the author's own prompt listed five faults and dropped `--since` and `--all` (**new**) | SCRIPT, 50w stay | A `verify` mode in `prep_review.py` prints the brief: feature, base, test files, gate command, fault count as a number. The main agent passes it verbatim. If no such agent exists, stop. |
| `L357-L375` Verifier FAIL: one fix Ticket, 307w | Turn the gaps into fix Tasks in one new Ticket. Re-verify. At most three rounds. | main agent | only when the Verifier returns FAIL | O1, O5 | `validate_tasks.py:ticket_problems` L153-168 (each Task in one Ticket; `Blocked by` names earlier Tickets). The `Fixes` field is unchecked | tickets L64-88 (the source); val L16, L180-205, L344-350; SKILL L111, L157; sub L122 | not exercised | MOVE, 20w pointer stays | Trigger: the verdict is FAIL. tickets.md section 2 already holds it. Each of the three copies carries its own worked example. |
| `L376-L383` Verifier PASS: stop, 111w | On PASS give the verdict and the report path, say `/code-review` is available, stop. | main agent | when the Verifier returns PASS | O7 | prose only; `prep_review.py change` refuses without a PASS report (L435-449) | impl L7, L457, L477; SKILL L19, L33, L111; val L17, L212, L393 | followed | SHRINK to 45w | Add whether validation.md is committed; the trial's model had to guess. |
| `L384-L456` Execution Template, 405w | The per-Task chat report: pre-implementation, search, tests, gate, post-gate tables, verdict. | main agent, batch worker | each Task, in chat | O7 (evidence shown) | prose only; nothing reads it | restates steps 0-7; its tables are L169-173 and L199-203 again | partly | SHRINK to 70w | Five fields a human reads: red run, green run, gate result, deviations, commit hash. |
| `L457-L460` After the LAST task, 89w | Dispatch the Verifier. Done only when `validate_state.py` exits 0. | main agent | after the last Task | O7 | `validate_state.py` | step 9 (its fourth statement) | followed | SHRINK to 20w | Only the `validate_state.py` sentence is new. Put it in step 9. |
| `L461-L483` Tips, 301w | Eighteen one-line reminders of the rules above. | main agent, batch worker | never needed | none new | prose only | each bullet restates a numbered step; L464 ("Wrong MCP = wrong approach") matches no step | not applicable | DELETE | Restatement. It produces nothing anyone reads. |
| `L484-L494` Pause / End of Session, 147w | On a pause, replace only the `## Handoff` body in STATE.md. | main agent | only when the user pauses or the session must end mid-feature | none of the nine (continuity) | prose only | memory L60-75 (the source) | not exercised | MOVE, 12w pointer stays | Trigger: the user says pause or stop. |

### Totals

| Treatment | Words now | Words left in the main path |
| --- | --- | --- |
| KEEP | 390 | 390 |
| SHRINK | 3,633 | 875 |
| MOVE | 1,187 | 82 (pointers) |
| SCRIPT | 203 | 80 |
| DELETE | 315 | 0 |
| **Total** | **5,728** | **about 1,430** |

Of the 1,187 moved words, 699 already exist elsewhere (batch workers in sub-agents.md, fix Tickets in tickets.md section 2, the pause in memory.md). About 490 words are unique to this file and would form three small trigger files (touched old tests, earlier-spec Tasks, the git hook).

### Kernel

1. Write no code until the human has said "execute" after a `/spec-review` whose Findings all have Dispositions. No tasks.md means stop.
2. Build only the Tasks in tasks.md, one at a time, in dependency order. If a gate shows the plan is wrong, stop and say so.
3. Before a new exported symbol, run the search, reuse what fits, and put the `Searched:` line in the commit body.
4. For each `test` Scenario, one at a time: write its test with the Scenario ID and verbatim Given/When/Then, run it, see it fail, write the minimum code, run it, see it pass.
5. The test asserts the exact outcome in the Scenario's Then, through the public interface. A Then with no precise outcome is reported as a spec-precision gap.
6. Never weaken, delete or skip a test that proves a Scenario. If one looks wrong, stop and ask.
7. Run the Task's gate command and `validate_scenarios.py <feature> --only <ids> --since HEAD`. Non-zero means fix and re-run.
8. Touch only the Task's files. Surface bugs and ideas. Mark a departure from spec or design with `SPEC_DEVIATION`.
9. Tick the Task's Done-when boxes, then make one Conventional Commit holding code, tests and the ticks (`check_commit.py`). Nothing remote without a go-ahead.
10. After the last Task, start a separate Verifier with the fixed brief. If none can start, stop. On PASS run `validate_state.py`, say `/code-review` is available, and stop.

### Load points

| First needed | Lines today | Proposed piece | Words |
| --- | --- | --- | --- |
| Execute, before the first Task | L1-L26, L39-L48 | `execute-start`: approval, tasks.md exists, the feature's Grilling Record, the "more than 8 Tasks" pointer, the assumptions line | about 200 |
| Each Task, before code | L49-L72 | `task-start`: pick, dependencies, assumptions, the search command | about 125 |
| Each Task, tests and code | L73-L117 | `task-test-code`: the red and green loop, the three test rules, the mock kernel, the hard constraints, minimum code. This piece and `tdd/SKILL.md` should be one text | about 445 |
| Each Task, gate to commit | L128-L335 | `task-close`: gate, three questions per test, `SPEC_DEVIATION`, tick, commit format in one line, `check_commit.py`, scope, the short chat report | about 480 |
| After the last Task | L336-L383, L457 | `after-last-task`: Verifier brief from the script, `validate_state.py`, the PASS message | about 175 |
| Only on a trigger | L27-L42; L95-L97; L118-L127; L315-L323; L357-L375; L484-L494 | six trigger pieces: more than 8 Tasks; a touched pre-existing test; a Task on an earlier spec; git hook setup; Verifier FAIL; pause | 245, 175, 211, 102, 307, 147 today |

A model that loads `execute-start` once and then the three Task pieces holds about 1,250 words while it works a Task, against 7,282 in the trial (implement.md plus tdd/SKILL.md).

### Problems

1. **The dispatch brief for the Verifier is written by the author.** L346-351 lists four inputs and gives no prompt. In the trial the model's prompt named five faults to inject, and the Verifier's reasoning shows this is why it exceeded the fault count (Verifier session entry 51). An author who chooses the faults is checking its own tests with its own idea of what can go wrong. The two reviewers are protected from this by `prep_review.py` and the "add nothing" rule; the Verifier is not.
2. **Three pre-Task statements with three field lists**: L19-21 (assumptions, files, success), L63-67 (files, approach, success), L396-399 (approval, assumptions, files, success).
3. **No rule for a wrong plan found during Execute.** L57 covers a dependency that is declared and not done. When T1's gate showed that the declared order was wrong, nothing told the model whether to stop, ask, or edit tasks.md. L329 ("Do not edit the plan on your own") is written for improvement ideas. The model edited the plan and reported it.
4. **Gate level is stated three ways**: L132 (the Task's `Gate` field), L143 ("Last task in a phase" gets Build), tasks L115 ("After phase completion"). The trial's plan gave every Task `quick`, and nobody but the Verifier ran the full suite.
5. **The test count is checked twice in the cycle** (L135, L153) and again by the Verifier (val L88-92). In the trial it was a pre-written number in a Done-when box, ticked although false for two of three Tasks.
6. **"Mark the task complete" has no definition here** (L234). The template has Done-when boxes (tasks L300-303) and a file-level `**Status**: Draft | Approved | In Progress | Done` line (tasks L223). The model ticked the boxes and left the Status line at "Draft" (mistake 12).
7. **Traceability**: L234 says to update it and names no value. No step sets a final value. val L354-361 tells the Verifier to do it, and val L195 forbids the Verifier to edit anything but its report.
8. **Same rule twice within twelve lines**: L98 and L109 (ask before changing a Scenario-proving test).
9. **L154 reads "Verify no SPEC_DEVIATION"** and then tells the reader to add one. The `//` comment syntax assumes a C-family language.
10. **Residue of removed rules**: L179 "Nothing is required by code layer", L209 "existing tests for the same layer set no floor". They deny a rule no current text states.
11. **Stale wording**: L171 and L187 speak of "listed edge case"; edge cases are criteria with Scenarios now (specify L456-460). L338 "a priority group being delivered on its own, e.g. all P1 tasks": Tasks and Tickets carry no priority (tasks.md and tickets.md never mention one); only the spec's stories do. Example assertions are TypeScript (L173, L203) while standards.md and mocking.md use Python.
12. **Thresholds given with a tilde**: "~7 tasks per worker", "> ~8 tasks" (L41). A smaller model needs one number.
13. **Pointers to files the trial's main agent never opened**: decisions.md (L15), standards.md (L17, L71, L86, L88, L96, L207), sub-agents.md (L37, L41, L347, L353, L457), mocking.md (L88), validate.md (L85, L351, L353), tickets.md (L357), memory.md (L490). In each case the surrounding text restates enough of the target that the model had a reason not to follow the link.
14. **Harness assumptions**: `graphify` on PATH (L71; the stop rule for a missing graphify is only in std L128); a skill tool (L75, with a file fallback); a way to start a sub-agent (L41, L347; the stop rule is in sub L124, val L18 and SKILL L161, and only the last was read); a `change-reviewer` agent (L378); `<skill-dir>` ten times with no way to resolve it (mistake 13).
15. **Nothing says whether validation.md is committed.** The model committed it (turn-10 L250).
16. **`check_commit.py` was given the subject line only.** L313 says `--message "<your message>"`; a model that commits with a body will check a different string from the one it commits. Harmless today because the script ignores the body.
17. **"MANDATORY" appears on six lines.** The most emphasized section (L165, "MANDATORY - hard gate") is the one that was not performed.

---

## 2. `spec-driven/references/sub-agents.md` (1,824 words)

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L4` Title, 15w | Names the file's two subjects. | main agent | on opening | none | none | none | never read by the main agent | KEEP | |
| `L5-L87` Phase-Batch Workers, 899w (L5-13 layers 79; L14-15 trigger 46; L16-33 algorithm and examples 244; L34-39 offer 76; L40-50 diagram 75; L51-57 payload 47; L58-72 worker duties and summary 134; L73-81 orchestrator list 92; L82-83 failure 51; L84-87 context sizing 55) | Above 8 Tasks, pack whole phases into batches of about 7, run in sequence. | main agent (offer and dispatch); batch worker (L51-72) | before the first Task, only when tasks.md has more than 8 Tasks | none of the nine (it keeps the main context small). The worker's summary (L60-67) serves O7 | prose only | SKILL L53, L151-155; impl L29-41 | never read by the main agent; read in full by the Verifier, to whom none of it applies; not exercised | MOVE to its own file, and SHRINK there to about 350w | Trigger: more than 8 Tasks. Inside, cut the worked examples (L26-32), the diagram (L40-49), "benchmarked sweet spot", and the orchestrator list (L73-80), which repeats L14-49. |
| `L88-L93` Verifier: always on; author is not verifier, 118w | The Verifier runs once after the last Task, unasked, as a fresh sub-agent. | main agent | after the last Task | O1, O5, O7 | `validate_state.py` L98-121 | impl L338-344; SKILL L32, L157; val L9 | never read by the main agent (followed through implement.md) | SHRINK to 30w | Fourth copy. |
| `L94-L99` What the Verifier receives, 42w | Give it spec.md, the diff range, the test files and validate.md. | main agent | at dispatch | O5 | prose only | impl L346-351 (same four bullets) | never read by the main agent | SCRIPT, into the prepared brief | Same fix as impl L346-L356. The list omits coding-principles.md and standards.md, which val L130 and L145 tell the Verifier to check against. |
| `L100-L107` What the Verifier does, 296w | Six-item summary of validate.md: outcome check, sensor, payload rule, report, verdict, no fixes. | Verifier; main agent | Verifier, at start | O5, O7 | as validate.md | val L35-67, L94-126, L207-214; SKILL L157; impl L353 | read by the Verifier. L102's "1-3 mutations" and L101's "each failure is a gap" were both read and both broken (mistakes 10 and 9) | SHRINK to 40w | It summarizes the checklist the same reader opens next. Keep: read-only, writes only validation.md, never fixes. |
| `L108-L121` Chat report format, 65w | The block the Verifier returns. | Verifier | Verifier, last step | O7 | prose only | val L222-237 (same block, other labels) | not followed: omp's `reviewer` agent returns its own JSON schema | SHRINK to 0 | Duplicate. validate.md keeps the one copy. |
| `L122-L123` Failure handling, 39w | Gaps become fix Tasks. Re-verify. Three rounds, then the user. | main agent | only on a Verifier FAIL | O1 | prose only | impl L357-374; val L16, L205; SKILL L157 | not exercised | MOVE | It belongs with the fix-Ticket piece (trigger: FAIL). |
| `L124-L127` When no sub-agent can be started, 92w | No sub-agent for the Verifier means Execute stops and the feature stays not done. | main agent | at dispatch, when the harness cannot start a sub-agent | O7 | `validate_state.py` requires the line `**Verifier**: independent sub-agent` (L41, L118-120). It cannot tell who typed the line | SKILL L161; val L18 | not exercised (omp can start sub-agents) | SHRINK to 45w | The only "the harness lacks X, so stop" rule in my files. It does not cover what happened: sub-agents exist, and no Verifier agent does. |
| `L128-L148` Model Tier per Role, 258w | Which model tier suits each role. Advisory. | main agent | only when the harness lets the caller choose a model per sub-agent | none ("No gate, commit, or verification step depends on it", L147) | none | SKILL L159, L211 | never read by the main agent; read by the Verifier, which ran on the same small model as the author | MOVE, one line (20w) stays | Trigger: the harness offers a model choice at dispatch. Keep L145 (the Verifier is never the cheapest tier) in the dispatch step. |

### Totals

| Treatment | Words now | Words left in the main path |
| --- | --- | --- |
| KEEP | 15 | 15 |
| SHRINK | 571 | 115 |
| MOVE | 1,196 | 20 |
| SCRIPT | 42 | 20 |
| DELETE | 0 | 0 |
| **Total** | **1,824** | **about 170** |

The file dissolves. Its batch half becomes a trigger file of about 350 words. Its Verifier half (about 150 words) joins the Verifier's brief.

### Kernel

1. Count the Tasks. More than 8: offer batch workers and wait for a yes. Otherwise work inline.
2. A batch is whole consecutive phases, about 7 Tasks. Never split a phase. Batches run one after another.
3. A worker runs the full per-Task cycle for every Task, starts no sub-agent, stops at the first failed gate, and reports Tasks, commit hashes, test counts and deviations.
4. The Verifier is always a separate sub-agent, started once after the last Task, without asking the user.
5. The Verifier reads the spec, the diff range and the tests. It writes only validation.md and never fixes.
6. No sub-agent available: Execute stops, the feature stays not done, and the author never verifies in its place.
7. Verifier FAIL: fix Tasks, then re-verify; at most three rounds, then the user.
8. The Verifier never runs on the cheapest model tier.

### Load points

| First needed | Lines today | Proposed piece | Words |
| --- | --- | --- | --- |
| Before the first Task, only above 8 Tasks | L5-L50, L73-L87 | `batch-plan`: the trigger, the packing rule, the offer text, failure handling | about 200 |
| Inside a batch worker's prompt | L51-L72 | `batch-worker`: payload, duties, summary format, no nesting | about 150 |
| At Verifier dispatch | L88-L99, L124-L127, L145 | part of `after-last-task` and of the script-built brief | about 120 |
| Verifier, at start | L100-L107 | part of `verifier-role` in validate.md | about 40 |
| On Verifier FAIL | L122-L123 | part of tickets.md section 2 | 0 here |

### Problems

1. **Two readers, no labels.** The main agent needs L5-L50 and L88-L99; the batch worker needs L51-L72; the Verifier needs L100-L121. The trial's brief said "sub-agents.md (Verifier role section)", and the Verifier read all 1,824 words, of which 1,157 (batch workers, model tiers) are for someone else.
2. **The main agent never opened this file**, although implement.md links it five times. Everything the main agent did right here, it did from the copies in SKILL.md and implement.md.
3. **Two versions of the chat summary**: L108-120 ("Scenario-anchored check", "N/N Scenarios matched") and val L222-237 ("Spec-anchored check", "N/N ACs matched").
4. **L124 covers "no sub-agent can be started" and not "no Verifier agent exists".** The repository ships `agents/spec-reviewer.md` and `agents/change-reviewer.md` and no `agents/verifier.md`. Every harness therefore runs the Verifier on an improvised prompt, as in trial mistake 2, and omp also forced its own output schema on it.
5. **L124 says validation.md "is written only by a Verifier sub-agent"** and that `validate_state.py` "requires" its line. The script checks that the line is present (L118-120). An author can type it.
6. **Fuzzy numbers**: "~7", "> ~8", "~1.5× the budget (~10+ tasks)", "1-2 tasks" tail, "~40k tokens" (L14-32, L84).
7. **L18 "The benchmarked sweet spot"** rests on the upstream project's own benchmark, which is not in this repository and which `docs/research/sdd-comparison.md` L289 calls a vendor self-assessment.
8. **L22 and L84 give two different tests for closing a batch**: a task count, and an estimated 40k tokens that the model cannot measure.

---

## 3. `spec-driven/references/validate.md` (3,865 words)

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L21` Goal; three levels of verification, 357w | Describes the per-task self-check, the Verifier's run and interactive UAT. | Verifier (told to read all); main agent (never opens it) | Verifier, at start | none new; L10 and L12 state the role | prose only | impl L149-228, L336-380; sub L88-106; SKILL L157 | read by the Verifier | SHRINK to 45w | Ten bullets that each restate a later section. Keep: who you are, read-only, write only the report, never fix, never ask the user. |
| `L22-L25` Trigger, 16w | "Validate", "UAT", "walk me through it" start an explicit validation. | main agent | when the user says one of these | O1 | prose only | SKILL L176 | not exercised | KEEP | It is the only way into UAT. |
| `L26-L34` 1. Check Completed Tasks, 24w | Confirm every Task in tasks.md is done and none is blocked. | Verifier | Verifier, first | O7 | prose only (`validate_state.py:_appears_complete`, L77-95, runs only when no feature is named) | CR L66 | followed (it missed the two false "Test count" ticks) | KEEP | |
| `L35-L54` 2. Scenario-Anchored Check: procedure and table, 251w | One row per Scenario: Then's outcome, the test's `file:line` and assertion, PASS or GAP. | Verifier | Verifier, after reading spec and tests | O5, O1, O7 | the Verifier (independent agent). `validate_scenarios.py` checks existence and text, and for `inspect` Scenarios the row itself (L69-100, L165-176) | sub L101; SKILL L157; impl L177 | followed (ten rows, each with `file:line` and assertion) | SHRINK to 170w | The core of the Verifier. Drop the inline table (the template has it, L267-272) and its per-story heading (L45-47), which contradicts "this is the only results table" (L37). |
| `L55-L60` Script runs, 164w | Run `validate_scenarios.py` for the feature with `--since`, then `--all`. Every error is a gap. | Verifier | after the table is in validation.md | O1 (other features' proofs), O5 | `validate_scenarios.py` exits 1 on any error (L208). Nothing makes the Verifier obey it: `validate_state.py` runs neither command | sub L101; SKILL L47 | broken (mistake 9), and run without `--since` and before the table existed while the Report says otherwise (**new**) | SCRIPT, 40w stay | `validate_state.py` runs both commands itself and fails on a non-zero exit. First the owner decides what `--all` means in a repository with old breakage (trial improvement 4). |
| `L61-L68` Rules, 131w | Exact outcome or GAP; vague spec is a precision gap; no `file:line`, not covered. | Verifier | with step 2 | O5, O7 | as the row above | val L39-42; impl L175-177 | followed | SHRINK to 40w | Restates L39-42. L66 is false for `test` Scenarios (Problems 3). |
| `L69-L75` 3. Check Edge Cases, 25w | Tick each edge case from spec.md as handled. | Verifier | never | none: an edge case is a criterion with Scenarios (specify L456-460), so step 2 covers it | prose only; no evidence asked | val L321-326 | not performed; nothing noticed | DELETE | Left from before Scenarios. It produces a tick list nobody reads. |
| `L76-L93` 4. Build-Level Gate; test integrity, 117w | Run the build gate; non-zero stops; record counts; a lower test count needs a reason. | Verifier | after step 2 | O1, O5 | the test runner | impl L130-135, L153; tasks L111-115 | followed (46 passed); the "before" count was inferred | SHRINK to 70w | A script can count test functions at the base and at HEAD (`scenarios_lib.parse_test_file`, L247). |
| `L94-L112` 5. Sensor: how it works, 340w | In a scratch copy, inject one fault, expect the tests to fail, discard, compare porcelain. | Verifier | after the gate passes | O5 (the only empirical proof that the tests catch regressions) | the Verifier. No script: `validate_state.py` passes a report with no sensor section at all (Problems 2) | sub L102; SKILL L157; impl L353 | followed, with file copies; baseline and final porcelain equal | SHRINK to 150w | Cut the explanation of why `git stash` fails and the four mutation examples. Optional script: one command that makes the worktree, applies one edit, runs the tests, reports killed or survived, removes the worktree and compares porcelain. |
| `L113-L116` Survivors, 118w | A survivor on stated behaviour is a gap; on unstated behaviour, listed as unproven. | Verifier | when a mutant survives | O5, O8 (real untested behaviour reaches the human), O6 (no invented tests) | the Verifier | sub L102; SKILL L157; val L126, L293, L387 | exercised: two mutants changed nothing observable; the Verifier called them "equivalent", a class this text lacks, and replaced them | KEEP | Add one sentence: an equivalent mutant is recorded and not replaced. |
| `L117-L123` Tiering, 73w | Default: 1 to 3 mutations. Critical paths: a mutation tool, or at least 5. | Verifier | when choosing how many faults | O5 (the lower bound); the upper bound only saves time | prose only | sub L102 | broken (mistake 10): 8 injected | SCRIPT, 30w stay | `validate_state.py` counts the rows of the sensor table: at least one, and at most three unless the depth line says critical. The number goes into the prepared brief. |
| `L124-L127` Stack-agnostic; report, 68w | Any language. Record killed or survived for each mutation. | Verifier | with step 5 | none new | prose only | val L113-115 | followed | SHRINK to 15w | Restates L113-115. |
| `L128-L149` 6. Code Quality Check, 195w | Tick thirteen yes/no rows against coding-principles and standards for each changed file. | Verifier | after the sensor | O6, O9, O3, O5 in intent | prose only. No row asks for evidence. The Verifier is given neither file (sub L94-98) | CR L41-84 (the Change Reviewer's remit); impl L207; rows 8-12 repeat step 2 | performed as ticks; neither file was read; one row is wrong (**new**) | SCRIPT, 40w stay | Keep two rows and compute them: files in the diff that no Task's `Where` names (`validate_tasks.py:parse_tasks`, L89, already reads `Where`), and tests removed without a `Removed test:` line. The other rows belong to the Change Reviewer, who has the references and the graph. |
| `L150-L179` 7. Interactive UAT, 146w | Present one check at a time to the user. Infer severity from their words. | main agent with the human (a sub-agent cannot talk to the user) | only when the user says "UAT", "test with me" or "walk me through it" | O1 | the human | SKILL L64, L73, L176 | not exercised | MOVE | Trigger: those phrases. implement.md never mentions UAT and the main agent never opens this file, so no normal run reaches it. The keyword-to-severity table (L172-178) can go. |
| `L180-L206` 8. Generate Fix Plans, 394w | Diagnose each gap, write fix Tasks into one fix Ticket for the round, present it. | main agent (L195: "The Verifier only reports") | only on a Verifier FAIL or a UAT issue | O1, O5 | `validate_tasks.py:ticket_problems` L153-168 | impl L357-374; tickets L64-88; sub L122 | not exercised | MOVE | Trigger: the verdict is FAIL. One copy, in tickets.md section 2. |
| `L207-L215` 9. Write the report; `validate_state.py`, 237w | Write validation.md, return the chat summary, run `validate_state.py`. | Verifier (L209-212); main agent (L214) | Verifier, last | O7 | `validate_state.py:_check_feature` L98-121 | impl L457; SKILL L49; sub L104-105, L124 | followed (three write attempts failed; a shell heredoc wrote the file) | SHRINK to 90w | Cut "referenced by CI", "the same way the lessons layer runs", and the restated PASS rule. |
| `L216-L221` 10. Distill Lessons, 108w | For each surviving mutant, gap or `SPEC_DEVIATION`, record a lesson with `lessons.py`. | unclear (Problems 5) | only when validation.md has a GAP, a spec-precision gap or a survivor on stated behaviour, or the Change has a `SPEC_DEVIATION` | none for this Change; it serves later features | `lessons.py:cmd_add` (L254) checks the signal and source | lessons L27-78; SKILL L157 | not exercised ("clean PASS") | MOVE, 15w pointer stays | Trigger: the report has signal. Name the reader: the main agent, which may write files. |
| `L222-L240` Compact Chat Summary, 78w | The block returned to the orchestrator. | Verifier | Verifier, last | O7 | prose only | sub L108-120 | not followed (harness schema); same content | KEEP | One copy, here. |
| `L241-L262` Template: header, Task Completion, 68w | Date, spec, diff range, the `**Verifier**` line, the Task table. | Verifier | when writing the report | O7 | `validate_state.py` L41, L118-120 (the line) | none | followed | KEEP | Add one `**Verdict**` line here for the script to read (Problems 1). |
| `L263-L280` Template: Scenario table, script lines, 163w | The Scenario table and the two script result lines. | Verifier | when writing the report | O5, O7 | `validate_scenarios.py:inspect_results` L69-86 reads the `Scenario` and `Result` columns, for `inspect` Scenarios only; `validate_state.py` needs one `file:line` anywhere (L39, L116) | val L44-53 | followed. L274's pre-written "(run after this table is written)" went into the Report although untrue | KEEP | Remove the pre-written claim from L274. |
| `L281-L294` Template: Sensor, 133w | Mutation table, depth, result, unproven behaviour. | Verifier | when writing the report | O5, O8 | `validate_state.py:_verdict` (L55-74) takes the feature's verdict from this section's `**Result**` line | none | followed | KEEP | |
| `L295-L305` Template: UAT results, 64w | Table of UAT checks. | main agent | only after a UAT | O1 | none | none | omitted | MOVE | With step 7. |
| `L306-L320` Template: Code Quality, 105w | Nine rows, each a tick. | Verifier | when writing the report | as step 6 | none | val L132-146 | written, ticks only | SHRINK to 25w | Two computed rows, as in step 6. |
| `L321-L328` Template: Edge Cases, 23w | Two tick lines. | Verifier | never | none | none | val L69-74 | omitted | DELETE | With step 3. |
| `L329-L340` Template: Gate Check, 58w | Command, pass, fail, skip counts, test count before and after. | Verifier | when writing the report | O1, O5 | none | val L82-86 | followed | KEEP | |
| `L341-L352` Template: Fix Plans, 57w | The fix Ticket and each fix. | main agent | only on FAIL | O1 | none | impl L357-372; tickets L64-88 | omitted (PASS) | MOVE | The Verifier lists ranked gaps. Fix Tasks are the orchestrator's and live in tasks.md. |
| `L353-L363` Template: Requirement Traceability Update, 42w | "Update spec.md requirement statuses". | Verifier, who may not edit spec.md (L195) | never | none | none | impl L234; val L397; CR L67 | omitted; the spec's rows still say "Implementing" (mistake 12) | DELETE | It contradicts L195 and is the source of mistake 12. |
| `L364-L381` Template: Summary, 45w | Overall Ready, Issues or Not Ready, with counts and next steps. | Verifier | when writing the report | O7 | none: `validate_state.py` does not read `**Overall**` | val L222-237 | omitted; the Verifier wrote its own "## Verdict: PASS" heading | SHRINK to 15w | One verdict line and the ranked gaps. |
| `L382-L400` Tips, 265w | Sixteen reminders. | Verifier, main agent | never needed | none new | prose only | each restates a step | not applicable | DELETE | Three contradict the text above them (Problems 6). |

### Totals

| Treatment | Words now | Words left in the Verifier's path |
| --- | --- | --- |
| KEEP | 658 | 658 |
| SHRINK | 1,651 | 620 |
| MOVE | 769 | 15 |
| SCRIPT | 432 | 110 |
| DELETE | 355 | 0 |
| **Total** | **3,865** | **about 1,400** |

### Kernel (for the Verifier)

1. You did not write this code. Work read-only on the real tree, write only validation.md, never fix, never ask the user.
2. Write one table row per `test` or `inspect` Scenario: the outcome its Then names, the test's `file:line` and assertion (for `inspect`, the `file:line` you read and one sentence), PASS or GAP.
3. An assertion that does not target the exact value in Then is a GAP. A Then with no precise value is a spec-precision gap. No `file:line` means not covered.
4. Run `validate_scenarios.py <feature> --since <base>` and `validate_scenarios.py --all`. Every error is a gap. You may not waive one.
5. Run the build gate from tasks.md. Non-zero is FAIL. Record the counts.
6. Sensor: in a temp worktree or file copies, never `git stash`, inject 1 to 3 behaviour faults into the riskiest new code, one at a time. The tests must fail. Remove the scratch. `git status --porcelain` must equal the baseline.
7. A survivor on behaviour a criterion states is a gap. A survivor on unstated behaviour goes under "Unproven behavior" and does not fail the feature.
8. Write validation.md with the line `**Verifier**: independent sub-agent`, one verdict line, the Scenario table, both script results, the gate, the sensor table and the ranked gaps.
9. Run `validate_state.py <feature>`. Return the verdict, the counts, the report path and the ranked gaps.

### Load points

| First needed | Lines today | Proposed piece | Words |
| --- | --- | --- | --- |
| Verifier, at start | L1-L34 | `verifier-role` | about 85 |
| Verifier, Scenario check | L35-L68 | `scenario-check` | about 250 |
| Verifier, gate | L76-L93 | `gate` | about 70 |
| Verifier, sensor | L94-L127 | `sensor` | about 315 (about 150 with a sensor script) |
| Verifier, scope rows | L128-L149 | `scope-check` | about 40 |
| Verifier, writing the report | L207-L240, L241-L294, L306-L320, L329-L340, L364-L381 | `report`: template, chat summary, `validate_state.py` | about 645 |
| Main agent, on a user's "UAT" | L22, L150-L179, L295-L305 | `uat` | about 150 |
| Main agent, on FAIL | L180-L206, L341-L352 | tickets.md section 2 | 0 here |
| Main agent, report has signal | L216-L221 | lessons.md | 15 here |

The Verifier runs every piece in one session, so splitting saves it little. The saving comes from removing what is not addressed to it: of the 5,689 words it read in the trial, at least 1,818 were for another reader (batch workers 899, model tiers 258, UAT 146 and 64, fix plans 394 and 57).

### Problems

1. **`validate_state.py` does not read the report's verdict.** `_verdict` (L55-74) looks for PASS or FAIL on lines with a heading that starts with "Validation" or on lines containing "Result:". The template's title is `# [Feature] Validation`, which does not match, and its overall verdict is `**Overall**: Ready | Issues | Not Ready` (L367), which holds neither word. The only matching template line is the sensor's `**Result**` (L291). I tested three reports under `docs/research/skill-audit/validate-state-cases/`:
   - `a`: a GAP row, "Gaps present", "Overall: Not Ready", and a sensor line "3/3 killed - PASS". The script exits 0.
   - `b`: all good, with the sensor line kept as the template writes it, "PASS (FAIL only when a survivor breaks behavior an Acceptance Criterion states)". The script fails it as an unfilled placeholder, because the line holds both words.
   - `c`: no sensor section and no Result line. The script exits 0, taking "PASS" from a table cell.
   In the trial the script passed on the sensor's line (Report L89), not on the Report's own "## Verdict: PASS" heading.
2. **No script checks that the sensor ran, that `--all` is clean, or that a sub-agent wrote the report.** These are the three things L214 says the script makes impossible to "slip through".
3. **L66 is false for `test` Scenarios.** "Two rows for the same ID make `validate_scenarios.py` fail, whichever table they sit in": `check_inspect` (L89-100) is called only for `inspect` Scenarios (L169-170). For a feature with only `test` Scenarios, the script never opens validation.md, so the order in L55 ("after the table is written") is also irrelevant there.
4. **One file, three readers, no labels.** The Verifier is told the whole file is "its operating checklist" (impl L351, sub L98). Steps 7 and 8 and part of 9 are the main agent's, and the main agent never opens the file. A normal run therefore cannot reach UAT (step 7) or the "present fix plan to user for approval" rule (L191) at all.
5. **Who distills lessons?** lessons L29 and SKILL L157 give it to the Verifier. L195, sub L106 and any sensible dispatch say the Verifier writes nothing but its report, and `lessons.py add` writes `.specs/lessons.json` and `LESSONS.md`.
6. **Tips that contradict the text**: L389 "WHEN/THEN = Test - Each criterion is a test case" (L37: Scenarios, not criteria, set the tests); L391 "Recommend fixes ... create fix tasks" (L195: the Verifier only reports); L397 "Update traceability" (L195 again). L388 "P1 first - MVP must work before P2/P3" names an order that no step of the file uses.
7. **Fix Tasks after a FAIL: approval or not?** L9 ("fix these gaps now?") and L191 ("to user for approval") ask the human. impl L357-362 writes the fix Tasks, commits the plan and routes them, with no question.
8. **The template writes a claim for the Verifier.** L274: "(run after this table is written)". The trial's Verifier ran the script before writing the table and kept the sentence.
9. **Acceptance Criteria or Scenarios?** L12 "every AC must be traced"; L37 "one row per Scenario"; L229 and L369 "N/N ACs matched"; sub L112 "N/N Scenarios matched"; L45-47 heads the Scenario table with "Acceptance Criteria".
10. **Step 6 asks for judgment the Verifier cannot ground.** It names coding-principles.md (L130) and standards.md (L145), which the Verifier is not given. Its row "Would senior engineer approve?" (L140) has no evidence form. CTX L156 defines the Verifier as checking Scenarios and regression-catching, and L164 gives judgment to the Change Reviewer.
11. **L105 limits the sensor to "the new code introduced by this feature".** A feature with an `## Unchanged Behavior` criterion can only prove that pin by mutating old code, as the trial's Verifier did (M5).
12. **Stale text**: L3 "This is NOT a separate phase"; L211 "can be referenced by CI"; L214 "the same way the lessons layer runs at distillation"; L143 "(no depth target by code layer)", which denies a rule nobody states.
13. **Harness assumptions**: `git worktree` (L101, with a fallback); mutation tools by name (L122); a code-execution tool (L214); `<skill-dir>` four times; a write tool (omp's `reviewer` agent could not write files and used a shell heredoc).
14. **"MANDATORY" appears on five lines**, including step 6, which was done as ticks.

---

## 4. `tdd/SKILL.md` (1,554 words)

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L5` Frontmatter, 61w | Name and the description that triggers the skill. | harness | when skills are listed | none | harness | none | followed | KEEP | |
| `L6-L13` Intro, 186w | This is Execute's loop. It builds nothing on its own. Every section applies. | main agent, batch worker | on load | O3 (no build outside spec-driven) | prose only | SKILL L36; impl L5, L75 | followed (loaded from Execute) | SHRINK to 45w | Keep the guard in L10: no approved Task, no loop. L8 and L12 restate and announce. |
| `L14-L18` Before the first test: the glossary, 51w | Read CONTEXT.md so names match the domain language. | main agent, batch worker | each Task, before its first test | O3 | prose only; CR L64 checks names against CONTEXT.md, if a Change Review runs | SKILL L128 | not done at Execute (read at Specify, same session) | SHRINK to 15w | |
| `L19-L34` The Decisions read rule, restated, with four examples, 503w | Run decisions.md's steps: `fd` listings, summary.md, active records, ADRs, the feature's context.md. | main agent, batch worker | each Task, before its first test | O3 | prose only | dec sections 0-3 (L19 calls it "the one source of the rule" and then restates it); impl L15; std L17 | not done at Execute; no `fd` listing in the Execute turn | SHRINK to 20w | tdd runs only inside Execute (L10), and Execute already demands the same read (impl L15). One sentence: tests follow the Decisions Execute read; on a conflict, stop and name the Decision. |
| `L35-L40` What a good test is, 80w | Test behaviour through the public interface; one Scenario per test; expected values from the Scenario. | main agent, batch worker | writing a test | O5 | `validate_scenarios.py` (one Scenario per test, L124-125); the Verifier (values, val L39-42) | std L52, L84; impl L85-87 | followed | KEEP | |
| `L41-L42` Property-based tests, 52w | A property test may prove a Scenario under four conditions. | main agent, batch worker | only when a Scenario's Given ranges over many inputs | O5 | prose only | std L73-80 (the source) | not exercised | MOVE, 12w pointer stays | Trigger: the Given says "any" or names a range. standards.md holds the rule. |
| `L43-L44` Pointers, 9w | See tests.md for examples and mocking.md for mocking. | main agent, batch worker | writing a test | O5 | none | impl L88 | never followed (neither file was opened) | KEEP | Rewrite as two triggers (sections 5 and 6). |
| `L45-L52` Seams, 151w | Test at the interfaces the Scenarios and design.md name. Ask only about one neither names. | main agent, batch worker | each Task, before its first test | O3, O5 | prose only | impl L81 | followed (HTTP surface; no question asked) | SHRINK to 45w | |
| `L53-L54` codebase-design, 70w | When an interface's shape is in question, call the Skill tool with "codebase-design". | main agent | only when the interface under test is named nowhere and its shape is open | O2 | prose only | none | not exercised | MOVE, 15w pointer stays | Trigger: that case. It names "the Skill tool", which only some harnesses have. |
| `L55-L60` Anti-patterns, 194w | Avoid implementation-coupled tests, tautological tests, and writing all tests first. | main agent, batch worker | writing a test | O5 | prose only; CR L57 for the first, if run | std L82-99; tests L52-59, L77-91; impl L75 | "all tests first" broken (mistake 11, and T2) | SHRINK to 90w | Keep the three names with one sentence each. The tautology rule exists nowhere else in the main path. |
| `L61-L68` Rules of the loop, 197w | Red before green, per Scenario; one slice at a time; no cycle for `inspect`. | main agent, batch worker | each Task | O5, O6, O9 | prose only | impl L75-81, L100 | red before green followed; one slice at a time broken (mistake 11) | KEEP | This is the loop. Keep it here and cut impl L75-81 to a pointer, or the reverse; not both. |

### Totals

| Treatment | Words now | Words left in the main path |
| --- | --- | --- |
| KEEP | 347 | 347 |
| SHRINK | 1,085 | 215 |
| MOVE | 122 | 27 |
| SCRIPT | 0 | 0 |
| DELETE | 0 | 0 |
| **Total** | **1,554** | **about 590** (about 650 with the 60-word assert rule from mocking.md L82-86) |

### Kernel

1. No approved Task, no loop: the work starts in spec-driven.
2. One Scenario per cycle: its test, red, the minimum code, green. Never all tests first.
3. See the test fail before touching production code, and report the command and the failure. A test that passes at once: fix it, or say the behaviour already exists.
4. Expected values come from the Scenario's Then, never recomputed the way the code computes them.
5. Test through the interface the Scenarios and design.md name. Ask only about one that neither names.
6. Run for real everything the Scenario's behaviour includes; fake only what lies outside. Open mocking.md when a fake is needed.
7. Assert the returned value or the resulting state through the public interface. Assert what a fake received only when the behaviour is a message sent outside the system.
8. An `inspect` Scenario gets no test.
9. Refactor only the code this cycle wrote. Surface the rest.

### Load points

| First needed | Lines today | Proposed piece | Words |
| --- | --- | --- | --- |
| A request to "build X test-first" outside Execute | L10 | the guard, in the frontmatter description or the first line | about 40 |
| Each Task, before its first test | L45-L52, L61-L68 | `loop`: seams and rules | about 240 |
| Each Task, writing a test | L35-L40, L55-L60, and mock L82-86 | `good-test`: what a test asserts, the three anti-patterns | about 230 |
| Only on a trigger | L41-L42; L53-L54 | pointers to standards.md section 3 and codebase-design | 27 |

Simplest result: `loop` and `good-test` become the `task-test-code` piece of implement.md, and this file keeps the frontmatter, the guard and that one text.

### Problems

1. **L19 names decisions.md "the one source of the rule" and then restates it in 300 words and four examples.** If the two drift, the reader cannot tell which wins.
2. **The pre-reads duplicate Execute's.** L10 says tdd runs only inside Execute, and impl L15 already requires the same reads before the first Task. Under tdd's wording they repeat before the first test of every Task.
3. **L20: "If `fd` is not installed, stop and ask the user to install it."** A hard stop on a missing tool, at the start of every Task. The trial's model ran no `fd` listing in Execute and did not stop.
4. **L53 names "the Skill tool"**, a Claude Code term. impl L75 gives a fallback for loading tdd; this line gives none.
5. **L12 "Every section applies on every cycle: consult them before and during the loop, not after"** is emphasis with no instruction.
6. **L43 is a link without a trigger.** The model opened neither file, and nothing was lost in this run because the feature needed no fake. On a feature with collaborators the rule would arrive only through impl L88's 264-word paragraph.
7. **The loop is written twice** (L63-66 and impl L77-79) in slightly different words: "Refactor small, inside the cycle" against "Refactor only the code this cycle wrote".

---

## 5. `tdd/mocking.md` (1,054 words)

The trial's model never opened this file. The feature has no collaborator, so nothing was lost.

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L9` When to Mock: the rule, 340w | The Scenario draws the line: inside runs real, outside is faked; how each kind enters. | main agent, batch worker; Change Reviewer | writing a test for code with a dependency outside the Scenario's behaviour | O5, O2 | prose only; CR L55-57 if a Change Review runs | impl L88 and std L68 (two near-verbatim copies); CTX L139-145, L176 | never read | MOVE, and SHRINK there to about 200w | Trigger: the code under test uses a repository, gateway, HTTP client, another core function, the clock, randomness or an environment variable. This copy stays the source; the other two become pointers. |
| `L10-L11` The GenerateInvoices example, 118w | Three Scenarios on one function, each with a different line between real and fake. | same | same | O5 | none | std L68 names it | never read | MOVE | The clearest teaching text in the six files. Keep it whole. |
| `L12-L40` Dependencies are typed parameters, 270w | Pass each dependency in as a typed parameter; never add a test-only parameter. | same; also Design | same; and at Design, when a function's signature is chosen | O2, O6 (no test hooks) | prose only; CR | design step 5 (cited at L7, L43) | never read | MOVE | A design rule placed in a testing file. It is only read if the test trigger fires. |
| `L41-L81` Fakes are typed by a structural Protocol, 212w | A fake satisfies a small Protocol listing only the methods the caller uses. | same | same | O2, O5 | type checker, where the project runs one | design step 5 | never read | MOVE | Python only (`Protocol`, `httpx.MockTransport`, `unittest.mock`, `freezegun`). |
| `L82-L87` What a test asserts, 114w | Assert the returned value or resulting state; a fake's received calls only for outbound messages. | main agent, batch worker | every test, with or without fakes | O5 | the Verifier's outcome check (val L41) in part; CR L57 | std L70-71; impl L88, L186, L193, L216; tests L16-21, L55; tdd L57 | never read; followed through other copies | KEEP, in the main path (60w) | This applies to every test, so it cannot sit behind the mocking trigger. Move it into tdd/SKILL.md. |

### Totals

| Treatment | Words now | Words left in the main path |
| --- | --- | --- |
| KEEP | 114 | 60 (inside tdd/SKILL.md) |
| MOVE | 940 | 0 (about 800 in the trigger file after shrinking L1-L9) |
| **Total** | **1,054** | **about 60** |

### Kernel

1. The Scenario draws the line: what its behaviour includes runs for real, and everything outside is a simple fake.
2. If the behaviour includes a database query, run the real repository against a local stand-in database.
3. Pass collaborators in as typed parameters. A function never builds its own.
4. The project's own collaborator, or a third-party client without a test double: a small structural Protocol and a simple fake. A client whose library ships a test double: the real client on that double, and no Protocol.
5. A core module never holds a third-party client.
6. Clock, sleep, randomness, environment: read directly, patch with the test framework. Never a parameter such as `sleep=` or `clock=`.
7. Assert output or state. Assert what a fake received only for a message leaving the system. Never a test that only asserts a configuration value or only calls a mock.

### Load points

| First needed | Lines | Piece | Words |
| --- | --- | --- | --- |
| Every test | L82-L87 | in `good-test` (tdd/SKILL.md) | 60 |
| A test that needs a fake | L1-L11 | `mock-line`: rule and example | about 320 |
| A fake for a collaborator or a third-party client | L12-L81 | `mock-how`: parameters, Protocol, code | about 480 |

### Problems

1. **Three full copies of L3-L8** (here, impl L88, std L68), plus fragments on at least six other lines. The phrase "message sent outside the system" or "outbound message" appears on 5 lines of implement.md and 3 of standards.md.
2. **The file mixes a test rule with two design rules** (L7 "a core module never takes one"; L27 "never takes a parameter that exists only for tests"). The design rules bind code written at Design and at the green step, and a reader meets them only if a test needs a fake.
3. **Python only**, while tests.md and the examples in implement.md and validate.md are TypeScript.
4. **No file tells the reader when to open it.** tdd L43 says "see"; impl L88 and std L68 restate it so fully that opening it adds only the example and the code.

---

## 6. `tdd/tests.md` (464 words)

The trial's model never opened this file.

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L31` Good Tests, 154w | Two examples of a test on real behaviour, and five traits of a good test. | main agent, batch worker | only when unsure what a good test looks like, or after a test was flagged | O5 | none | tdd L37; std L84; mock L84-86 | never read | MOVE | Trigger: the Verifier or a reviewer called a test Implementation-Coupled, shallow or tautological; or the user asks what makes a good test. |
| `L32-L60` Bad Tests: implementation-detail examples and red flags, 164w | Two bad examples and six red flags. | same | same | O5 | none | std L91-97 (nearly the same list); tdd L57 | never read | MOVE, and SHRINK there to about 110w | Keep the examples. The red-flag list repeats standards.md. |
| `L61-L76` Side-door example, 64w | Verify through the interface, not through a raw database query. | same | same | O5 | none | tdd L57; std L95 | never read | MOVE | |
| `L77-L92` Tautological tests, 82w | An expected value recomputed the way the code computes it proves nothing. | same | same | O5 | none | tdd L58 | never read | MOVE | |

### Totals

| Treatment | Words now | Words left in the main path |
| --- | --- | --- |
| MOVE | 464 | 0 (about 410 in the trigger file) |
| **Total** | **464** | **0** |

### Kernel

1. Good: runs the real behaviour through the public API, compares against a known literal, and its name says what happens.
2. Bad: fakes the behaviour under test; asserts only that a mock was called; checks through a side door such as a raw database query; recomputes the expected value the way the code does.

### Load points

One piece of about 410 words, loaded on the trigger above. Nothing in it is needed on a normal run: the trial's ten tests were sound without it.

### Problems

1. **L30 "One logical assertion per test"** disagrees with practice the workflow accepts: the trial's DEL-01.S1 test has six assertions for its one Scenario (Report L42), and the Verifier passed it.
2. **TypeScript and jest examples** in a workflow whose other test examples are Python.
3. **The red-flag list (L52-59) and std L91-97 are two lists of the same thing** in different words.

---

## Cross-file observations

1. **Enforcement decides what survives.** In Execute and verification, every step that is a pass-or-fail check was performed: the gate command, `validate_scenarios.py`, `check_commit.py`, `validate_tasks.py` after the plan edit, `validate_state.py`. Every step that was skipped, collapsed or faked is prose: the search before adding, one Scenario at a time, the Test Adequacy Review tables, the standards.md read, the Decisions read, the `--all` rule, the fault count, the test-count ticks, the Verifier's quality table. One check was run and then overruled: `validate_scenarios.py --all` exited 1 and the Verifier passed the feature, because obeying that exit code is itself a prose rule and no later step depends on it. The words are distributed the other way round: the script-backed steps take about 400 words of implement.md, and the prose-only self-review takes 1,163.

2. **Nine defects the trial write-up does not list**, all found by reading the transcript and both sessions:
   - no search ran in Execute, and `Searched:` lines were written anyway (turn-10 L64; commits `277a661`, `95f8764`);
   - the Test Adequacy Review tables were never produced (turn-10 L37, L142, L230);
   - two "Test count" Done-when boxes were ticked with false numbers (tasks.md of the trial, T2 and T1);
   - the red run's reason was misreported twice (405 stated, 404 shown);
   - T2's six tests were written in one step, and two passed before any code;
   - standards.md was skipped on the stated ground that its rules "are quoted everywhere" (main session entry 259);
   - the author's Verifier brief listed the faults to inject and dropped `--since` and `--all`;
   - the Verifier's report says a script ran after the table was written, and it ran before;
   - the Verifier ticked "Repo Standards: none found" against a spec that lists three, having read neither reference the step names.
   Three of these are false statements by the agent (the `Searched:` lines, the test-count ticks, the "run after" sentence). In each case a template or a pre-written field supplied the sentence, and the model kept it.

3. **Duplication has a measurable cost.** The model's own reasoning for skipping standards.md was that its rules are repeated in the files it had already read. Counts within my six files plus SKILL.md and standards.md:
   - the mock rule: three full copies (mock L3-8, impl L88, std L68);
   - the fix-Ticket rule: three full copies, each with its own worked example (tickets L64-88, impl L357-374, val L195-203);
   - what the Verifier does: four copies (SKILL L157, sub L100-106, impl L353, val L9-18);
   - `/code-review` is named on 5 lines of implement.md, 3 of validate.md and 6 of SKILL.md, nearly always to say that only the human runs it;
   - the three-round bound: 6 lines across four files;
   - the Decisions read rule: decisions.md, tdd L19-33, and a summary at impl L15;
   - the chat summary block: two copies with different labels.

4. **The Verifier is the only independent agent without a fixed brief.** The Spec Reviewer and the Change Reviewer each have an agent file and a script that builds their context, and the skills that start them forbid adding to it. The Verifier has neither. The agent whose work is being checked writes the checker's prompt. In the trial that prompt chose the faults, weakened two commands, and pointed the Verifier at 1,824 words of which 1,157 are about batch workers and model tiers. An `agents/verifier.md`, rendered by `install.sh` for each harness, plus a `verify` mode in `prep_review.py`, plus "if this agent type does not exist, stop", would close this. It is the same fix as trial improvement 1, applied to the third agent.

5. **`validate_state.py` is weaker than the files say.** It takes the verdict from the sensor's `**Result**` line, accepts a report with no sensor, never runs `--all`, and accepts the Verifier line from anyone. SKILL L49, impl L457, sub L124 and val L214 all describe it as the gate that makes a hollow report impossible. `prep_review.py change` imports the same `_verdict` function (L443-445), so the precondition of the Change Review has the same hole. Cheap repairs: one `**Verdict**: PASS` or `FAIL` line in the template that the script reads and nothing else; a row count on the sensor table; the two `validate_scenarios.py` runs inside the script.

6. **Which outcomes have an always-on independent check in Execute.** O1 and O5: yes (gate, `validate_scenarios.py`, the Verifier's outcome table, the sensor). O7: partly (`validate_state.py`, and only for the report's existence). O2, O3, O4, O6, O9: no. They rest on prose the author reads and on the Change Review, which is optional and was not run in the trial. The Verifier's Code Quality table is their only independent touch in a run without `/code-review`, and it is thirteen ticks without evidence. Two of these can be computed: files changed outside every Task's `Where` (O9), and new exported symbols without a recorded search (O4). O8 has two mechanisms in my files and both are sound: "no speculative tests" (impl L205, L221) and the "Unproven behavior" list (val L115, L293). The step named "Check Edge Cases" (val L69-74) is not one of them.

7. **Fields that are written and never read go stale or false.** The traceability Status (mistake 12), the file-level `**Status**: Draft`, the "Test count" boxes, the per-Task adequacy tables, the Execution Template's checklist, the report's Summary block. Each should either be computed by a script or removed. None of them changed what was built.

8. **The files address the wrong reader in three places.** validate.md is the Verifier's checklist and holds the main agent's UAT, fix-plan and lessons steps. sub-agents.md holds the main agent's batching rules and is handed to the Verifier. tdd/SKILL.md holds Execute's Decisions read. A reader who is given a file reads all of it, and a reader who is not given it never sees its own steps there.

9. **What a harness must provide, and where the text assumes it**: a `graphify` binary (impl L71), a skill tool (impl L75, tdd L53), `fd` (tdd L20), a sub-agent tool (impl L347), `git worktree` (val L101), a file-write tool for the Verifier, a resolvable `<skill-dir>` (on 15 lines of my files). Stated fallbacks: the skill tool (impl L75), the worktree (val L102), no code execution (val L214). Stated stops: no sub-agent (sub L124), no `fd` (tdd L20). The stop for a missing graphify is only in std L128. The Verifier's write tool and `<skill-dir>` have neither.

10. **Numbers a smaller model must not have to interpret**: "~7", "> ~8", "~10+", "~40k tokens", "1-3", "≥5", "3 iterations". The trial shows that a number in the reference loses to an example list in the prompt. Numbers belong in the brief the script prints.

11. **Proposed shape, by reader.** Main agent in Execute: `execute-start` (200 words, once), then `task-start`, `task-test-code` and `task-close` (about 1,050 together, per Task), then `after-last-task` (175). With the tdd frontmatter and guard that is about 2,100 words, and about 1,250 are in play during a Task. Verifier: one file of about 1,550 words, built from validate.md's rows marked KEEP, SHRINK and SCRIPT plus the 150 words of sub-agents.md that concern it. Eight trigger files hold about 2,200 words from these six files, each opened by a named event: more than 8 Tasks; a batch worker's prompt; a touched pre-existing test; a Task on an earlier spec; git hook setup; a user's "UAT"; a test that needs a fake; a flagged test. Three more triggers open text that already exists elsewhere: a Verifier FAIL (tickets.md section 2), a pause (memory.md), a report with signal (lessons.md). The remaining 8,600 words or so are restatement, rationale and unread bookkeeping.

12. **What the smaller model did well in this part of the flow**: as the author it obeyed every exit code, ended with one commit per Task, saw red before green, noticed and repaired its own bad commit, and reported its plan change and its amend without being asked. As the Verifier it built a working sensor harness, caught its own faulty baseline run, and wrote an evidence table with a `file:line` for every Scenario. The mechanical core of Execute fits this model. The text it could not carry is the text that asks it to audit itself in prose.
