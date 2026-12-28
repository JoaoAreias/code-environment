# Spec Review SR1 · fit-smaller-models

- **Reviewed**: commit `6bebd94`
- **Inputs read**: spec.md, design.md, tasks.md, `.specs/decisions/fit-smaller-models.md` (D-fit-smaller-models.1 to .51, Context, whole Session path, Design, Review), `.specs/decisions/grill-in-spec-driven.md` (D-grill-in-spec-driven.1 to .47), `.specs/decisions/adopt-sdd-ideas.md` (D-adopt-sdd-ideas.1 to .34), `.specs/decisions/prevent-overengineering.md` (D-prevent-overengineering.1 to .48), `.specs/decisions/summary.md` (four rows, four active records, index sound), legacy `docs/adr/0001` to `0003`, `CONTEXT.md` (there is no `CONTEXT-MAP.md`), and the three earlier specs under `.specs/features/` for the Changes to Earlier Specs check
- **Outside sources**: none from another planning flow. The research notes the record cites were read: `docs/research/small-model-trial-glm.md`, `docs/research/skill-audit.md`, and the section tables and per-file reports under `docs/research/skill-audit/`
- **Evidence**: graph refreshed 2026-12-15 12:18 (3118 nodes, 3710 edges) · `validate_spec.py` 0 errors, 0 warnings · `validate_tasks.py` exit 0, warnings only · the one "Repo Standard source" the context names is a research report, not a rule file (SR1-F14)
- **Reviewer Lessons applied**: none

## What this plan proposes

The plan rewrites the workflow's skill text, 28 files and about 56,000 words, into small files that the model opens one at a time, each at most 1,100 words and about 20,000 words together, and moves the parts a normal run does not need behind one-line triggers. A new script prints, at the start of each phase, the facts the author looks up by reading today: graphify, the rule files, the Decisions that bind the work and the file to open next. The Verifier becomes a rendered agent whose context a script builds, the completion gate reads the report's verdict line and runs the Scenario checks itself, and a failed verification is put to the user item by item. The Lessons layer is deleted, six neighboring skills are shortened, the earlier specs' `inspect` Scenarios are retired in bulk, and the feature ends with a second trial run by GLM 5.3 Flash.

## How the existing system works, according to this plan

Today the workflow is prose: a 3,900-word `SKILL.md` and sixteen reference files, which the model is told to read whole and which restate the same rules many times. In one recorded run a smaller model read about 33,000 words, never opened two files it was told to follow, and broke 13 rules that exist only as sentences, while every check a script ran was obeyed. `prep_review.py` already works out for the reviewers what the author is told to find by reading, and `render-adapters.js` already renders the two reviewer agents with tool limits. The Verifier has no agent file, so the agent it checks writes its prompt, and `validate_state.py` passes a report that says "Not Ready". The three earlier specs pin the skill text with 163 `inspect` Scenarios.

## Dimensions

| Dimension | Status | Findings |
| --- | --- | --- |
| Functional Correctness | not assessable (nothing built yet) | 0 |
| Practical Judgment | assessed | 2 |
| Thought Partnership | assessed | 7 |
| Verification | assessed | 4 |
| Engineering Craft | assessed | 2 |
| Truthful Reporting | assessed | 1 |
| Communication | assessed | 2 |
| Production Risk | assessed | 0 |
| Simplicity | assessed | 1 |

No Redundant Feature: `graph_queries.py symbols` over the concept words and `rg -n "Areas|Binds|Choice" skills/spec-driven/scripts` found nothing that prepares a phase for the author, reads a Decision's Choice from a record, or checks the size or layout of the skill files. The spec's line citations into `prep_review.py` and `render-adapters.js` hold, the figures 56,224 words, 28 files, 220 Scenarios and 163 `inspect` Scenarios hold, and the 61 high-confidence contradiction claims of the per-file audit are all covered by the 46 rows of design.md.

## Previous run

First run.

## Findings

### SR1-F1 · The retirement rows select 80 of the 163 Scenarios the grill counted, and none in `integrate-skills`
- **Dimension**: Verification · **Severity**: Major · **Confidence**: high
- **Where**: Spec `RETIRE-01` and `RETIRE-01.S1` (`spec.md:605-615`), the three rows of `## Changes to Earlier Specs` (`spec.md:805-807`), the Assumptions row at `spec.md:114`; D-fit-smaller-models.11 and Session path Q9 in `.specs/decisions/fit-smaller-models.md`; Tasks T39 to T41
- **Problem**: Each row retires "every `inspect` Scenario whose Given names a file under `skills/` or `agents/`". The grill counted all 163 `inspect` Scenarios of the three specs (record Context, Q9). Read as written, the selector matches 80 of them. The other 83 keep their `inspect` proof, among them Scenarios this plan makes false. Seven are about `README.md`, `CONTEXT.md` or `install.sh`; the Assumptions row says Design checks those one by one, and design.md holds no such check.
- **Evidence**:
  - Counting the `inspect` Scenarios whose Given (with its `And` lines) contains `skills/` or `agents/`: `integrate-skills` 0 of 50, `adopt-sdd-ideas` 11 of 19, `prevent-overengineering` 69 of 94 (an `awk` pass over the three `spec.md` files that keeps the Given of each Scenario and tests it at its `**Proof**: inspect` line)
  - `integrate-skills` Givens describe a situation, not a file: `.specs/features/integrate-skills/spec.md:172-180`, GRILL-01.S1, "Given a repository with spec-driven installed"
  - A file named without its folder: `.specs/features/adopt-sdd-ideas/spec.md:324-331`, DRIFT-03.S1, "Given the final references/validate.md and references/sub-agents.md ... Then it runs validate_scenarios.py --all And each failure becomes a fix Task". T27 deletes both files, and GATE-02 and FAIL-02 reverse both Then steps
  - `.specs/features/prevent-overengineering/spec.md:433-439`, DES-07.S1, "Given the final design.md ... it includes reading the Simplicity section of coding-principles.md". T25 deletes that file
  - Another file: `.specs/features/prevent-overengineering/spec.md:734-740`, FIX-09.S1, requires `CONTEXT.md` to point "to standards.md section 3". T14 deletes `standards.md` and T28 deletes `mocking.md`; `CONTEXT.md:132` and `CONTEXT.md:140` point at them, and no Task's `Where` names `CONTEXT.md` (`rg -n "CONTEXT\.md" tasks.md` finds nothing)
  - `rg -n -i "inspect" design.md` finds one line, row C30, so the one-by-one check of `spec.md:114` was not made
- **Failure scenario**: The Verifier of RETIRE-01.S1 looks for Givens that name a file under `skills/` or `agents/`, finds none in `integrate-skills`, and passes. Fifty Scenarios stay a live contract whose PASS rows cite files that no longer exist. Another Verifier retires all 163 and withdraws READ-04.S1, the installer's `fd` warning, which is still true. The same row gives two results.
- **Recommendation**: Give the selector one reading that matches Q9. The form that removes a condition: each row retires every `inspect` Scenario of that spec, except those listed by ID. List the seven about `README.md`, `CONTEXT.md` and `install.sh` and say for each whether it stays true or is retired. Add `CONTEXT.md` to the Task that deletes the files it points at. The need is D-fit-smaller-models.11, D-adopt-sdd-ideas.4, and the `CONTEXT.md` Rule that a Scenario changes only in the Spec that owns it.
- **Would change my mind**: a count showing that the Given of each of the 163 Scenarios names a path under `skills/` or `agents/`.
- **Disposition**: accept

### SR1-F2 · SCOPE-01 reverses the earlier criterion GRILL-05, and no row declares it
- **Dimension**: Verification · **Severity**: Major · **Confidence**: high
- **Where**: Spec `SCOPE-01.S1` (`spec.md:228-232`), `design.md:85`, Task T7 (`tasks.md:314-331`), `## Changes to Earlier Specs` (`spec.md:799-807`); `.specs/features/integrate-skills/spec.md:218` (GRILL-05) and its tests at `tests/test_validate_spec.py:15-39`
- **Problem**: GRILL-05 of `integrate-skills` promises that a native spec without a `## Decisions & Assumptions` section fails `validate_spec.py`. SCOPE-01.S1 makes a spec with an `Assumptions` section and no Decisions table exit 0, and every new native spec will have that shape (D-fit-smaller-models.42). The record rewrote D-grill-in-spec-driven.34, but the earlier spec's criterion and its two `test` Scenarios have no row. SCOPE-01.S1 also does not say whether its spec has a `**Grilling Record**:` line, which today decides between an error and a warning.
- **Evidence**:
  - `integrate-skills/spec.md:218`: "IF a native spec has no `## Decisions & Assumptions` section THEN `validate_spec.py` SHALL exit 1 and name that section, at every scope."
  - `tests/test_validate_spec.py:25-26` and `:38-39` assert `ERROR .*Decisions & Assumptions` and `validate_spec: 1 error(s)` for GRILL-05.S1 and GRILL-05.S2
  - `skills/spec-driven/scripts/validate_spec.py:47-66`: both section lists require `Decisions & Assumptions`
  - `SD/references/specify.md` step 3.6: "When this feature changes or withdraws behavior that an earlier feature's spec promises, this feature's spec declares it"
- **Failure scenario**: T7 changes the required section. If the new message names `Assumptions`, GRILL-05.S1 and GRILL-05.S2 fail inside T7's own gate (`python3 -m unittest discover -s tests`), and T7 has no row that lets it touch another feature's Scenario or its test. If the message keeps the old name, the tests pass while GRILL-05's sentence is false for every new spec.
- **Recommendation**: Add a row for `integrate-skills` GRILL-05 with its new EARS text, and rows for its two Scenarios if their text changes. Let the Task that changes `validate_spec.py` apply those rows and the test change in one commit. Say in SCOPE-01.S1 that the spec is native. The need is step 3.6 and D-adopt-sdd-ideas.4 and .17.
- **Would change my mind**: text in GRILL-05, or a `Changed` line under it, that already allows a native spec without that section.
- **Disposition**: accept

### SR1-F3 · The phase-start block and every checker's context carry about 10,000 words of Decisions in this repository
- **Dimension**: Thought Partnership · **Severity**: Major · **Confidence**: high
- **Where**: D-fit-smaller-models.45 and D-fit-smaller-models.51 (both `Decided by: agent`) against D-fit-smaller-models.7 (`Decided by: user`), in `.specs/decisions/fit-smaller-models.md`; Spec `CTX-01` (`spec.md:267`) and `REV-03` (`spec.md:506`); `design.md:70`; Tasks T3 and T13
- **Problem**: D-fit-smaller-models.7, the user's answer to Q6, says the script "prints a short block". D-fit-smaller-models.45 has it print the current Choice of every Decision that binds the paths, and D-fit-smaller-models.51 puts the same list into the `spec`, `change` and `verify` contexts. Here that is about 150 Decisions and about 10,000 words, at each of four phase starts and in each context. `PIECE-01` holds the whole Main path to 20,000 words, and no limit covers the block. This changes what the model reads on every run, which is the purpose of the feature, so it is the user's choice and not a default.
- **Evidence**:
  - `rg -N --no-filename '^- \*\*Choice\*\*:'` over the four records, piped to `wc -w`: 10,835 words in 180 Choice lines (8,035 without this feature's own record). About 150 of the 180 Decisions are marked `Binds: project`, and all four rows of `summary.md` have `skills/` in Areas
  - D-fit-smaller-models.7: "one script command that prints a short block". D-fit-smaller-models.45, Trade-off: "the binding Decisions come to several thousand words in every block"
  - `skills/spec-review/SKILL.md:13` and `skills/code-review/SKILL.md:14`: "Delegate ... with the Review context, verbatim, as its whole prompt", so the main agent writes the list out again
  - Record Context: the trial's main agent read "about 33,000 words" of skill text
- **Failure scenario**: A smaller model takes a feature under `skills/` through Specify, Design, Tasks and Execute. The four blocks give it about 40,000 words of Decision text, twice the Main path budget. At `/spec-review` it must copy a 10,000-word context into the sub-agent's prompt; it shortens it, and the "context verbatim" rule that mistake 2 of the trial broke is broken again.
- **Recommendation**: Put the choice to the user. The option that removes most: the block and the contexts list each binding Decision on one line, ID and title (about 1,500 words here), and name the record to open; the Choice text is printed only for the feature's own record; and a checking agent runs the command itself instead of receiving the list through the main agent. The other option keeps D-fit-smaller-models.45 and states the measured cost in its Trade-off.
- **Would change my mind**: a block for this repository, built as D-fit-smaller-models.45 describes, that measures under about 2,000 words.
- **Disposition**: accept
- **Grill notes**: escalation: the agent told the user that the question behind D-fit-smaller-models.7 had shown about 7,650 words of Decisions, a figure the record left out, and offered (a) one line per binding Decision with its ID and title, plus the full text of the feature's own record, or (b) the full Choice of every binding Decision. The user accepted with (a).

### SR1-F4 · Legacy decision sources and discovery leave every phase and every review, while the record says the read rule stands
- **Dimension**: Practical Judgment · **Severity**: Major · **Confidence**: high
- **Where**: D-fit-smaller-models.51 and D-fit-smaller-models.45, and the Consequences line on D-grill-in-spec-driven.17 to .19, in `.specs/decisions/fit-smaller-models.md`; `design.md:50` and `design.md:69-70`; Tasks T17 and T19; D-grill-in-spec-driven.17, .18 and .19 in `.specs/decisions/grill-in-spec-driven.md`
- **Problem**: The record says D-grill-in-spec-driven.17 to .19 "stand" and that "the scripts carry the rule out". The block and the contexts hold only the Decisions of active records. The two `fd` listings that find a teammate's plans, and the legacy sources (`docs/adr/`, the old `STATE.md` log, a feature's `context.md`), move to `triggers/decisions.md`, which is opened only when there is "no script-built block" or the block names a record it could not read. A phase or a review always has a block, so nothing leads the author, the reviewers or the Verifier to those sources.
- **Evidence**:
  - D-fit-smaller-models.51: "The read rule's text (what binds, the legacy decision sources, what to do when the index is broken) moves to the Trigger file ... which a consumer opens when it needs the Decisions that bind some paths and has no script-built block"
  - `design.md:69` lists the block's lines; none is a legacy source or a listing. `skills/spec-driven/scripts/prep_review.py:48-53`: the rule-file names and globs hold no `docs/adr`
  - `rg -n -i "legacy|discovery|docs/adr" design.md tasks.md` finds only the foreign-plan trigger and row C2
  - D-grill-in-spec-driven.17: "Legacy sources are checked when present, with or without `summary.md`". D-grill-in-spec-driven.19: "every consumer runs discovery as step 0 of the read rule"
  - This repository has `docs/adr/0001` to `0003`, which this spec cites as Standards (`spec.md:29`)
- **Failure scenario**: After this feature, someone plans a change to the review flow here. The block prints four records' Decisions and nothing names `docs/adr/0001`. At work, a teammate's `.kiro/specs/payments/` exists; Design, Tasks, Execute and both reviewers never list the repository, and the plan contradicts it unseen.
- **Recommendation**: Decide which holds. Either the block and the three contexts also print the legacy sources that exist, and the Piece that starts Specify keeps the two listings, with a Then step for it in CTX-01.S1 and REV-03.S1; the need is D-grill-in-spec-driven.17 to .19, which are active and which the record says stand. Or the user rewrites .17 and .19 to say where discovery and the legacy check no longer run, which removes instead of adding.
- **Would change my mind**: a line in design.md or in D-fit-smaller-models.45 that names the legacy sources among the block's facts, and the Piece that holds the two listings.
- **Disposition**: accept
- **Grill notes**: escalation: offered (a) the script prints the legacy decision sources that exist and the two listings run at the start of Specify and in the Spec Review, which narrows D-grill-in-spec-driven.19, or (b) every phase and review keeps running both. The user accepted with (a).

### SR1-F5 · One home per rule and no sideways link leave a step with a rule's name and no text
- **Dimension**: Thought Partnership · **Severity**: Major · **Confidence**: medium
- **Where**: D-fit-smaller-models.31 (`Decided by: agent`) against D-fit-smaller-models.6 (`Decided by: user`) and Session path Q5, in `.specs/decisions/fit-smaller-models.md`; Spec `PIECE-05` and `PIECE-05.S1` (`spec.md:189-197`) with `PIECE-02` (`spec.md:153`); `design.md:23`, `design.md:33` and `design.md:36`
- **Problem**: PIECE-05.S1 requires each of five rules to be "stated in full in exactly one file", every other mention being "at most one line that names the rule". PIECE-02 forbids a Piece to link the file that holds the rule. The two criteria collide for a rule that two moments need: the second moment gets a name and nothing it may open. D-fit-smaller-models.6, the user's answer to Q5, says a Piece "carries the sentences its step needs". D-fit-smaller-models.31 is the agent's, and its Trade-off says so: "A reader of one Piece no longer sees the rules that belong to another."
- **Evidence**:
  - The Need rule: `design.md:23` gives `SKILL.md` "the rules that hold in every phase", and `design.md:36` gives `review-rules.md` "what counts as a Need". The author never opens `review-rules.md`, the reviewers never open `SKILL.md`, and PIECE-05.S1 names the Need rule among the five
  - Search before adding is applied at Specify, at Design and at each Task (`docs/research/skill-audit/B-design-tasks.md:306`); `design.md:33` places it in `execute-2-task.md`
  - D-fit-smaller-models.6, Reason: the per-Task rules "were read once and half lost 75 tool calls later". Record Context: D-prevent-overengineering.1, the Need rule, was "broken in the trial as written"
- **Failure scenario**: At Specify the model meets "search before adding" as one line. The commands and the rule on recording the search are in the per-Task Piece, which it has not opened and may not be linked to. It improvises the search or skips it, as in mistake 1 of the trial.
- **Recommendation**: Ask the user which of the two holds when they collide. The smaller change is to PIECE-05: a rule has one home, and a Piece may repeat the sentences its own step needs, as D-fit-smaller-models.6 says. The other is to let a Piece link a rule's home, which changes PIECE-02.
- **Would change my mind**: a list in design.md that gives the home of each of the five rules and shows that no other Piece or agent file needs more than the rule's name.
- **Disposition**: accept

### SR1-F6 · The line Execution Approval is checked from has no criterion and no Scenario
- **Dimension**: Verification · **Severity**: Major · **Confidence**: high
- **Where**: D-fit-smaller-models.45 in `.specs/decisions/fit-smaller-models.md`; `design.md:32` and `design.md:69`; Task T3 (`tasks.md:226-243`); Spec `CTX-01` and `CTX-01.S1` (`spec.md:267-278`); legacy `docs/adr/0001-only-execution-approval-authorizes-building.md`
- **Problem**: `execute-1-start.md` has the agent check Execution Approval "from the phase-start block", and D-fit-smaller-models.45 has the `execute` block print the latest Spec Review and whether every Finding has a Disposition. CTX-01 does not name that line, and CTX-01.S1 runs only `specify`. Under D-prevent-overengineering.40 a behaviour without a Scenario gets no test, so the one script fact that guards `docs/adr/0001` is built unproven. The same holds for taking the paths from the record's Areas in `design`, `tasks` and `execute`.
- **Evidence**:
  - `design.md:32`: "checking Execution Approval from the phase-start block"
  - `skills/spec-driven/scripts/prep_review.py:112-115`: `disposition_status` returns `(0, [])` when there is no review file, so "no Spec Review" and "no open Finding" look the same unless the caller tells them apart, as `prep_change` does at `:473-479`
  - `docs/adr/0001`: "Execute reminds the human when no Spec Review exists for the feature."
  - T3 names one Scenario, CTX-01.S1 (`tasks.md:240`)
- **Failure scenario**: The user says "execute" before any `/spec-review`. The block reports no open Finding, the model takes that as approval, and builds. No test and no gate fails.
- **Recommendation**: Add the `execute` line to CTX-01 and one Scenario per case that matters: no review, a review with a pending Finding, every Finding decided. The need is `docs/adr/0001` and D-fit-smaller-models.45, and the failure case is the one above. If the user would rather keep the block small, remove the line and leave the Approval check to the Piece's text.
- **Would change my mind**: a Scenario in the spec whose When runs the command for `execute`.
- **Disposition**: accept

### SR1-F7 · `coding-principles.md` is deleted with no Decision, and the rules the audit kept have no stated home
- **Dimension**: Practical Judgment · **Severity**: Major · **Confidence**: medium
- **Where**: Task T25 (`tasks.md:694-695`); `design.md:21-41` and `design.md:62`; D-fit-smaller-models.2 and D-fit-smaller-models.14 in `.specs/decisions/fit-smaller-models.md`; D-prevent-overengineering.28 in `.specs/decisions/prevent-overengineering.md`; `docs/research/skill-audit/B-design-tasks.md:350-388`
- **Problem**: D-fit-smaller-models.2 says "A part is deleted only when a Decision of this record says so for that part." No Decision deletes `coding-principles.md`. The audit the cuts are taken from keeps about 290 of its words on the main path: the doubt rule with `SPEC_DEVIATION`, nothing beyond what was asked, touch only what the Task needs, never weaken a Scenario-proving test. T25 deletes the file and names a new home only for its writing rules (row C7). No "Holds" cell of the Pieces table names the others. D-prevent-overengineering.28, active and binding the project, still has Design read that file's Simplicity section, and the record does not list it among the Decisions it rewrote.
- **Evidence**:
  - `B-design-tasks.md:356-362`: the sections are marked KEEP or SHRINK; `:367-369`: "After: about 290 words in the main path"; `:373-380`: the eight kernel rules
  - `design.md:62`: "So are `lessons.md`, `context-limits.md` and `code-analysis.md`, with nothing in their place." `coding-principles.md` is not among them
  - `design.md:32-33`: `execute-1-start.md` and `execute-2-task.md` hold "checking Execution Approval", "`validate_tasks.py`", "the trigger for batch workers", "reading the Task; the search before adding; the `tdd` loop, by name; the gate; ticking the Task; the commit"
  - Record Consequences: the earlier Decisions rewritten are D-prevent-overengineering.19, .26 and .39; .28 is absent
- **Failure scenario**: The rewrite drops the surgical-change rules or the ban on weakening a test, because no row asks for them. No Scenario of this spec names them, since PIECE-05.S1 checks five other rules. The earlier Scenarios that pinned them are retired. D-fit-smaller-models.11's Trade-off says only the audit tables and the Spec Review would notice.
- **Recommendation**: Name in design.md the Piece that holds each of the eight kernel rules, or record a Decision that deletes the ones meant to go, and add the `Changed` line to D-prevent-overengineering.28. The need is D-fit-smaller-models.2 and D-fit-smaller-models.4.
- **Would change my mind**: a row or sentence in design.md that places these rules, or a Decision of this record that deletes the file.
- **Disposition**: accept

### SR1-F8 · The second trial changes the harness as well as the skills
- **Dimension**: Thought Partnership · **Severity**: Minor · **Confidence**: high
- **Where**: Spec `TRIAL-01` and `TRIAL-01.S1` (`spec.md:732-741`); D-fit-smaller-models.16 and Session path Q14 in `.specs/decisions/fit-smaller-models.md`; Task T43; `docs/research/small-model-trial-glm.md:8`
- **Problem**: The first trial ran on omp. The second runs on opencode, so two things change at once, and the report must say for each of the 13 mistakes whether it "came back". At least three of them depend on omp. Q14 offered the run "on opencode" and did not say that the first was not.
- **Evidence**:
  - `small-model-trial-glm.md:8`: "Harness: omp 18.1.20 ... It was not opencode"
  - `:31`, mistake 2: "omp has no `spec-reviewer` agent". `render-adapters.js:77-80` already renders both reviewers for opencode
  - `:42`, mistake 13: the guessed path `~/.omp/skills/...`. `:44`: "Two of these come from the harness and not the model: omp's line-addressed edit tool"
- **Failure scenario**: The row for mistake 2 reads "did not come back". A reader credits the missing-agent stop of AGENT-03, when opencode has had the reviewer agent since before this feature.
- **Recommendation**: Ask the user. The option that adds no run: the report marks the rows whose cause was the harness. The others: run today's skills once on opencode as the baseline (about a dollar and 20 minutes by D-fit-smaller-models.16's figure), or run the second trial on omp as well. The need is D-fit-smaller-models.16: "Only a run by the smaller model speaks to the purpose of this feature."
- **Would change my mind**: a recorded run of today's skills by GLM 5.3 Flash on opencode.
- **Disposition**: accept
- **Grill notes**: escalation: offered (a) one baseline run of the skills as they were, on opencode, or (b) only marking the mistakes the harness caused. The user accepted with (a).

### SR1-F9 · D-fit-smaller-models.33 fixes the sensor at three faults and drops the critical-path tier
- **Dimension**: Thought Partnership · **Severity**: Minor · **Confidence**: high
- **Where**: D-fit-smaller-models.33 (`Decided by: agent`) in `.specs/decisions/fit-smaller-models.md`; Spec `AGENT-02` and `AGENT-02.S1` (`spec.md:330-339`); `skills/spec-driven/references/validate.md:117-122`
- **Problem**: Today the sensor has two tiers: one to three faults by default, and a mutation tool or at least five faults for payment, auth and data-integrity paths. The Verifier's context will say "Faults to inject: 3" for every feature, and the Decision's Trade-off says "None". Verification gets weaker on the paths where a missed regression costs most, and the user was shown only "the fault count as a number".
- **Evidence**:
  - `validate.md:122`: "P0 / critical paths (payment, auth, data integrity) | Full mutation run ... otherwise increase the number of manual fault-injection mutations to ≥5 covering all branches"
  - `docs/research/skill-audit/C-execute-verify.md:305`: the audit kept the tier, "at most three unless the depth line says critical"
  - `rg -n -i "P0|critical path" .specs/decisions/fit-smaller-models.md spec.md design.md tasks.md` finds nothing
- **Failure scenario**: At work a feature changes a payment path. The Verifier injects three faults where today's rule asks for a mutation run, and a weak test on a branch goes unnoticed.
- **Recommendation**: Ask the user whether the critical-path tier goes. If it goes, write that into the Trade-off of D-fit-smaller-models.33. If it stays, the number in the context needs a source, and the grill settles which.
- **Would change my mind**: an answer or a Decision in which the user dropped the tier.
- **Disposition**: accept
- **Grill notes**: escalation: offered (a) three faults for every feature, or (b) the critical tier stays and the user names a feature as critical when approving execution. The user accepted with (b).

### SR1-F10 · The tool limits of the Verifier, and of all three agents on omp, were not decided
- **Dimension**: Thought Partnership · **Severity**: Minor · **Confidence**: medium
- **Where**: D-fit-smaller-models.8 and D-fit-smaller-models.47 and the "What Design found first" note of the first Design question, in `.specs/decisions/fit-smaller-models.md`; Spec `AGENT-01` (`spec.md:307`); `render-adapters.js:29-31` and `:75-76`; D-adopt-sdd-ideas.7, .20 and .29 in `.specs/decisions/adopt-sdd-ideas.md`
- **Problem**: Two limits follow from the renderer and not from a choice. On Claude Code every file in `agents/` gets the reviewers' ban on Edit, so the Verifier, which plants faults in a scratch worktree, gets it too, while AGENT-01 asks only that it cannot start sub-agents. On omp the three agents get no tool limit, although the record says omp's header has a `tools` field.
- **Evidence**:
  - `render-adapters.js:29-31`: "Every agent in agents/ is a reviewer: it writes one report and edits nothing else", then `disallowedTools: Edit, NotebookEdit, Agent`
  - D-adopt-sdd-ideas.29, Trade-off: "an agent added to `agents/` later that needs Edit has to change the renderer." The record's Design note: "a new `agents/verifier.md` needs no renderer change for those two"
  - `skills/spec-driven/references/validate.md:100-105`: the sensor edits code in a scratch worktree
  - The same note: omp's header has "name, description, tools, spawns". D-fit-smaller-models.47 writes `name` and `description` only and cites D-adopt-sdd-ideas.20, which covers a harness whose agent file "cannot express a tool limit"
- **Failure scenario**: On Claude Code the Verifier has no Edit tool and rewrites whole files, or uses `sed`, to plant a fault. On omp a reviewer can edit the plan it reviews, and only the prompt rule stands in its way, although D-adopt-sdd-ideas.7 was the user's decision to take those tools away.
- **Recommendation**: Ask the user both questions: does the Verifier keep the reviewers' Edit ban, and do the omp agents get a `tools` list. Each answer is one line in D-fit-smaller-models.8 or D-fit-smaller-models.47, and for the Verifier one clause in AGENT-01.
- **Would change my mind**: omp documentation showing that its `tools` field cannot keep writing while removing editing, and a Decision saying the Verifier works without Edit.
- **Disposition**: accept
- **Grill notes**: escalation: offered that the Verifier keeps the reviewers' ban on the Edit tool or gets Edit back, and that the omp agents get a `tools` list without editing or none. The user accepted with the ban kept and the list given.

### SR1-F11 · An Assumptions row lets a word limit be raised during Execute, and does not say who decides
- **Dimension**: Thought Partnership · **Severity**: Minor · **Confidence**: high
- **Where**: the Assumptions row at `spec.md:113`; D-fit-smaller-models.29 (`Decided by: agent`) and D-fit-smaller-models.12 (`Decided by: user`) in `.specs/decisions/fit-smaller-models.md`; Spec `PIECE-01` (`spec.md:131`); `design.md:19`, `:25`, `:28` and `:39`
- **Problem**: The row says "a limit is corrected once, by editing the test, if the rewrite shows it cannot be met". The limits are the measure of this feature's purpose, and PIECE-01 states them as numbers, so raising one changes a criterion. The row does not say that the user decides, and the headroom is small.
- **Evidence**:
  - The record's Design note: "the Main path comes to about 19,600 words against the limit of 20,000". `design.md:19` says the targets "sum to about 19,300"
  - `design.md:25`, `:28` and `:39`: three Pieces are planned at 1,050 or 1,100 words against a limit of 1,100
  - D-fit-smaller-models.22 lets the agent change a Decision it made, and D-fit-smaller-models.29 is the agent's
- **Failure scenario**: At T31 the total is 20,600 words. The agent raises the number in the test, names the change in a summary, and PIECE-01.S1 passes against a number the spec does not hold.
- **Recommendation**: Ask the user who decides. The simplest rule removes the special case from the row: a limit the rewrite cannot meet is put to the user, who shortens the text or changes PIECE-01.
- **Would change my mind**: text in the spec or the record saying the user approves a raised limit.
- **Disposition**: accept

### SR1-F12 · REV-02 will list the feature's own `.specs/` files and its fixtures in every Change Review
- **Dimension**: Thought Partnership · **Severity**: Minor · **Confidence**: high
- **Where**: Spec `REV-02` and `REV-02.S1` (`spec.md:494-502`); `design.md:80`; Task T11
- **Problem**: REV-02 lists "the files the Change touched that no Task's `Where` names". Read with how the workflow works, that list is never empty: every Task's commit ticks `tasks.md`, the Verifier writes `validation.md`, the grill edits the record and `CONTEXT.md`, and none of these is in a `Where`. The user may find that surprising in a check meant to show the one file that should not have changed.
- **Evidence**:
  - `skills/spec-driven/scripts/validate_tasks.py:50`: `FILE_HINT_RE` matches only names with an extension. `tasks.md:186` names fixtures by folder: "fixture under `tests/fixtures/`"
  - `prep_review.py:418`: the changed files come from `git diff --name-only`, with no path left out
- **Failure scenario**: In this feature's own Change Review the list holds `tasks.md`, `validation.md`, the record and dozens of fixture files. The one stray source file is a line among them, and the reviewer skims past it.
- **Recommendation**: Ask the user whether files under `.specs/`, and files under a folder that a `Where` names, belong in the list. No criterion is proposed by default.
- **Would change my mind**: a sentence in REV-02 or design.md that already leaves them out.
- **Disposition**: accept

### SR1-F13 · The list of moved functions leaves `phase_start.py` importing from `prep_review.py`
- **Dimension**: Engineering Craft · **Severity**: Minor · **Confidence**: high
- **Where**: D-fit-smaller-models.43 in `.specs/decisions/fit-smaller-models.md`; `design.md:71` and `design.md:123`; Tasks T2 and T3 (`tasks.md:231`)
- **Problem**: D-fit-smaller-models.43 makes `prep_review.py` import from `phase_start.py`, "never the reverse". T3 reuses `disposition_status` of `prep_review.py` for the `execute` line, and that function is not in the moved list; neither are `latest` and `features_dir`, which finding the latest review needs. As listed, each module would import the other. design.md also gives a moved function a wrong type and calls the move "unchanged".
- **Evidence**:
  - `tasks.md:231`: "Reuses: `refresh_graph`, `standard_sources`, `feature_records`, `disposition_status` of `prep_review.py`"
  - `prep_review.py:112` (`disposition_status`), `:131` (`latest`), `:77` (`features_dir`): none is in the list of D-fit-smaller-models.43 or `design.md:71`
  - `design.md:71`: "`standard_sources(root: str) -> list[str]`". `prep_review.py:162-167` returns a pair, the rule files and the lint configs
- **Failure scenario**: T3 adds `from prep_review import disposition_status`, and `prep_review.py` already imports from `phase_start.py` at load: a circular import. Or T3 moves three more functions than the Decision and T2's commit say.
- **Recommendation**: Add the three functions to the list of D-fit-smaller-models.43 and to T2, and correct the signature in design.md. This moves code and adds none.
- **Would change my mind**: a `phase_block` that needs none of the three.
- **Disposition**: accept

### SR1-F14 · The block's rule-files line will name a research report in this repository
- **Dimension**: Engineering Craft · **Severity**: Minor · **Confidence**: high
- **Where**: Spec `CTX-01` (`spec.md:267`); `design.md:69` and `:71`; `skills/spec-driven/scripts/prep_review.py:52` and `:162-167`; D-fit-smaller-models.4 in `.specs/decisions/fit-smaller-models.md`
- **Problem**: The block prints the project's rule files with `standard_sources`, moved unchanged. One of its patterns matches a research report this branch added, so the script will hand that report to the author as a rule file at every phase start.
- **Evidence**:
  - `prep_review.py:52`: the pattern `docs/**/*standard*.md`
  - Commit `bae7f50` added `docs/research/skill-audit/per-file/skills__spec-driven__references__standards.md`
  - The Review context of this run: "Repo Standard sources: `docs/research/skill-audit/per-file/skills__spec-driven__references__standards.md`", and no other
  - D-fit-smaller-models.4, Trade-off: the research note "has to stay out of the skills' reading path"
- **Failure scenario**: At Specify a model is told this file holds the project's rules. It reads an audit of a deleted reference as a Repo Standard, or writes it into the next spec's `## Standards`.
- **Recommendation**: Leave files under `docs/research/` out of the match, or move the per-file reports. Either removes a false rule file.
- **Would change my mind**: `standard_sources` returning no rule file for this repository.
- **Disposition**: accept

### SR1-F15 · PIECE-05 has a clause that no Then step checks, and "each of its rules" is proven on five
- **Dimension**: Verification · **Severity**: Minor · **Confidence**: high
- **Where**: Spec `PIECE-05` and `PIECE-05.S1` (`spec.md:189-197`); `GONE-01.S2` (`spec.md:575-580`)
- **Problem**: PIECE-05 ends "and `SKILL.md` SHALL state only rules that apply in every phase". PIECE-05.S1 has no Then step for that clause. This spec itself keeps the rule that every clause of a criterion gets a Then step (GONE-01.S2). The criterion also says "each of its rules", and the Scenario checks five named ones.
- **Evidence**:
  - `spec.md:195-196`: the two Then steps are about the five rules being "stated in full in exactly one file" and about other mentions being one line
  - `spec.md:579`: "it says every clause of a criterion gets a Then step in some Scenario"
- **Failure scenario**: The Verifier passes PIECE-05.S1 while `SKILL.md` still carries a rule that applies only in Specify.
- **Recommendation**: Remove the clause, or give it one Then step; the need for the step is the rule GONE-01.S2 keeps. Make the criterion say "these five rules", or keep "each" and accept that the Scenario samples.
- **Would change my mind**: a Then step that names `SKILL.md`.
- **Disposition**: accept

### SR1-F16 · Two answers of the grill are not in the Spec
- **Dimension**: Truthful Reporting · **Severity**: Minor · **Confidence**: high
- **Where**: Session path Q14 with D-fit-smaller-models.16, and Session path Q22 with D-fit-smaller-models.25, in `.specs/decisions/fit-smaller-models.md`; Spec `TRIAL-01` (`spec.md:732`) and `GONE-01` (`spec.md:563`); Task T43
- **Problem**: Two parts of what the user decided have no criterion, Scenario or Task. D-fit-smaller-models.16 says that what came back in the second trial "is put to the user for a decision, like review Findings"; TRIAL-01 and T43 end at the report. D-fit-smaller-models.25 replaces the Reviewer Lesson with a rule: when the user rejects a Finding for a reason that holds for the future, "that rule is recorded as a Decision under the record's `## Review` section". Nothing in the plan carries it.
- **Evidence**:
  - `rg -n -i "reject|## Review|put to the user" spec.md tasks.md` finds nothing on either
  - `design.md:31`: `review-1-dispositions.md` holds "the Findings table; Dispositions; grilling a Finding; applying accepted Findings; who may change a Decision; Execution Approval"
- **Failure scenario**: The Lessons layer is gone. In the next feature a reviewer raises again a Finding the user rejected for a standing reason, because the step that would have recorded the reason as a Decision was never written into the Piece.
- **Recommendation**: Carry both: a Then step in TRIAL-01.S1, or a line in T43's "Done when", for the first, and one `inspect` Then step on the Piece that follows a review for the second. The need is D-fit-smaller-models.16 and D-fit-smaller-models.25, both the user's. If the user meant to drop either part, the Decision is rewritten to say so.
- **Would change my mind**: a criterion ID that carries either part.
- **Disposition**: accept

### SR1-F17 · Two lasting tests guard more than was asked
- **Dimension**: Simplicity · **Severity**: Minor · **Confidence**: medium
- **Where**: Spec `GONE-01.S1` (`spec.md:565-573`) and `NEIGH-01` (`spec.md:709-718`); D-fit-smaller-models.40 and D-fit-smaller-models.44 (both `Decided by: agent`) and D-fit-smaller-models.12 (`Decided by: user`) in `.specs/decisions/fit-smaller-models.md`
- **Problem**: GONE-01 asks that no step loads or writes a Lesson. Its test fails on the word "lesson" in any letter case, for as long as the test exists. D-fit-smaller-models.12 asks for a budget on "a main-path piece" and on "the main path as a whole"; D-fit-smaller-models.40 adds a lasting 7,500-word cap on six skills outside the Main path, for the reason that it makes a one-time simplification "checkable".
- **Evidence**:
  - `spec.md:23` cites D-grill-in-spec-driven.38 as a Standard; its Reason says: "A text-matching test over skill prose would be an Implementation-Coupled Test."
  - D-fit-smaller-models.25: old `lessons.json` and `LESSONS.md` files "are left where they are, unread", so a Piece may one day have to name them
  - D-fit-smaller-models.18, the need behind NEIGH-01, asks that verbose instructions be simplified in this feature, not that a cap lasts
- **Failure scenario**: A later edit writes "a lesson from the trial" in a Piece, or tells the agent to ignore an old `.specs/LESSONS.md`. The suite fails although no step loads a Lesson.
- **Recommendation**: Prove GONE-01.S1 by the absence of `lessons.py` and `lessons.md`, which removes the word search. Prove the neighboring skills' shrink once, by `inspect` or by the word count in the Task's commit, which removes NEIGH-01's lasting test and D-fit-smaller-models.40.
- **Would change my mind**: the user saying they want either guard to last.
- **Disposition**: accept

### SR1-F18 · The Task-order check is a new rule that exists only in design.md and tasks.md
- **Dimension**: Communication · **Severity**: Minor · **Confidence**: high
- **Where**: `design.md:29` ("the order check") and Task T21 (`tasks.md:612`); `.specs/decisions/fit-smaller-models.md`
- **Problem**: T21 adds to `tasks-1-plan.md` "the check that each Scenario's behavior is built by its Task or an earlier one". It answers mistake 3 of the trial and binds every later plan. No Decision of the record, no criterion and no Scenario holds it, so it lives only in the design and in a Task.
- **Evidence**:
  - `rg -n -i "order check|built by its task|earlier one"` over the record, the spec, the design and the tasks finds only `design.md:29` and `tasks.md:612`
  - `docs/research/small-model-trial-glm.md:32`: mistake 3, "Task order was wrong"
- **Failure scenario**: A later rewrite of `tasks-1-plan.md` drops the check to save words. Nothing says it was decided, and nothing verifies it.
- **Recommendation**: Record it as a Decision that binds the project and give it one Then step, or drop it from T21. The need for keeping it is mistake 3, which the trial report calls the clearest case.
- **Would change my mind**: a Decision ID in the record that states the check.
- **Disposition**: accept

### SR1-F19 · D-fit-smaller-models.32 and D-fit-smaller-models.33 each hold two unrelated choices
- **Dimension**: Communication · **Severity**: Cosmetic · **Confidence**: high
- **Where**: D-fit-smaller-models.32 and D-fit-smaller-models.33, and the Session path block "Design choices made without a question", in `.specs/decisions/fit-smaller-models.md`
- **Problem**: D-fit-smaller-models.32 keeps the Ticket block in every plan and also lists the nine parts that become Trigger files. D-fit-smaller-models.33 says the Verifier writes only its report and also sets the fault count to three. Each ID should hold one choice. The Session path block says "eight more choices" and names nine, .43 to .51.
- **Evidence**:
  - The title of D-fit-smaller-models.32: "Tickets stay in every plan; the Trigger files"
  - D-grill-in-spec-driven.6: "One choice per Decision: a list of unrelated choices is split into separate Decisions."
- **Failure scenario**: A later review rejects the fixed fault count and has to rewrite a Decision that also holds the Verifier's write rule.
- **Recommendation**: Split each into two Decisions, one per choice, and correct the count.
- **Would change my mind**: nothing checkable; this is wording.
- **Disposition**: accept
