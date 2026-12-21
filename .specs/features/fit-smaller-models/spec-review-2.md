# Spec Review SR2 · fit-smaller-models

- **Reviewed**: commit `dfa4330`
- **Inputs read**: spec.md, design.md, tasks.md, validation.md (the failed report of verification round 3), spec-review-1.md; `.specs/decisions/fit-smaller-models.md` (Context, the whole Session path, D-fit-smaller-models.1 to .79, Design, Review, Consequences, Related); `.specs/decisions/summary.md` (four rows, four active records, index sound); `.specs/decisions/prevent-overengineering.md` (every title; D-prevent-overengineering.1 to .7, .15, .18 and .33 to .42 in full, the Choice of .20, .26, .43 and .45 to .47); `.specs/decisions/grill-in-spec-driven.md` (every title; .11, .38 and .45 in full, the Choice of .2, .6, .16, .20 and .26); `.specs/decisions/adopt-sdd-ideas.md` (every title; .34 in full, the Choice of .6, .12 and .23); legacy `docs/adr/0001` to `0003`; `CONTEXT.md` (there is no `CONTEXT-MAP.md`); the three earlier specs, for the four Scenarios the `Changes to Earlier Specs` rows keep
- **Outside sources**: none from another planning flow. Research notes the record cites and that were opened: `docs/research/small-model-loop/` (the README and the change lists of the eight iterations) and `docs/research/small-model-quality-eval.md`
- **Evidence**: graph refreshed 2026-12-21 19:50 (3616 nodes, 4336 edges); `graph_queries.py symbols` and `graphify query` ran · `validate_spec.py` 0 errors, 0 warnings · `validate_tasks.py` exit 0, warnings only · word counts by `wc -w` at the reviewed commit · the context's "Repo Standard sources" line names a research report because the installed `prep_review.py` predates this feature; the repository's own `standard_sources` leaves `docs/research/` out (`skills/spec-driven/scripts/phase_start.py:128`)
- **Reviewer Lessons applied**: none

## What this plan proposes

The plan adds a second round to a feature whose first 56 Tasks are built and have been through three Verifier rounds. The round has 24 new Tasks and one open fix Ticket. It raises the word limits to 1,200 per Piece and 21,500 in all, and writes tests for four script behaviours that a trial loop built outside the flow. Its main part makes the smaller model write down each judgement where it makes it: a table that sets the request beside the glossary before the first question, a `Glossary` line under every recorded question, a `Boundaries` line under every criterion, a table of business rules with their modules and interfaces as the first Design question, and a `Read first` line before each Task. The phase-start script prints the inputs for two of these, the spec gate checks one, the reviewers' shared rules and the Verifier get one check per lens, and a third trial on a richer feature, with a stand-in user who disagrees with the model, is judged by five lenses of quality.

## How the existing system works, according to this plan

The workflow's text is already cut into Pieces of at most 1,100 words that the model opens one at a time, a script prints each phase's facts, and the Verifier is a rendered agent. Three Verifier rounds on that work each failed on different items, and the user ended that loop by having a round after a fix Ticket check only the fixes. A loop of eight iterations then changed the skills until five runs by GLM 5.3 Flash in a row passed the Verifier. Read again by the user's standard, none of the six judged runs is quality work: the model read the glossary and did not work from it, asked what the request already answered, put the business rules into the HTTP route file, wrote tests that restate the criteria and reset private state, and read no existing test before writing its own. The plan's reading of those runs is that the model does a fixed step that leaves something written, opens what a script names and copies literal text, and skips a principle or a conditional step.

## Dimensions

| Dimension | Status | Findings |
| --- | --- | --- |
| Functional Correctness | not assessable (a Spec Review judges the plan, not the Tasks already built) | 0 |
| Practical Judgment | assessed | 1 |
| Thought Partnership | assessed | 4 |
| Verification | assessed | 5 |
| Engineering Craft | assessed | 1 |
| Truthful Reporting | assessed | 3 |
| Communication | assessed | 1 |
| Production Risk | assessed | 0 |
| Simplicity | assessed | 1 |

No Redundant Feature: `graph_queries.py symbols --match glossary,context,relationship,rules,terms,domain` and `--match nearest,neighbour,sibling,convention,standard,is_test_path,test_path`, `graphify query` and `rg -n "CONTEXT\.md" skills/spec-driven/scripts` found no code that reads the glossary's content, ranks tests by nearness or checks a boundary line. The line citations of the re-grill's reuse table hold (`prep_review.py:102`, `scenarios_lib.py:79`, `validate_tasks.py:56`, `phase_start.py:124`), and so do the per-file word counts of `design.md:212-226`. The four Scenarios that the `Changes to Earlier Specs` rows keep still carry `**Proof**: inspect`, and no criterion of the round contradicts a live Scenario of an earlier spec. The one destructive step of the round, the retire script, is raised under Verification as SR2-F1.

## Previous run

| Finding | Disposition | Now |
| --- | --- | --- |
| SR1-F1 | accept | resolved: the rows retire every `inspect` Scenario and list the exceptions by ID (`spec.md:1452-1454`) |
| SR1-F2 | accept | resolved: a row for `integrate-skills` GRILL-05 (`spec.md:1455`); SCOPE-01.S1 names a spec with a Grilling Record line |
| SR1-F3 | accept | resolved: one line per binding Decision, the feature's own Decisions once (CTX-01, CTX-06, D-fit-smaller-models.45) |
| SR1-F4 | accept | resolved: the block names the legacy sources (CTX-01.S1, CTX-05); discovery runs at Specify and in the Spec Review (DISC-01) |
| SR1-F5 | accept | resolved in SR1's terms: a Piece may repeat the sentences its step acts on; the same Scenario is open again as verification item VR3-1, see SR2-F12 |
| SR1-F6 | accept | resolved: CTX-03 with three Scenarios |
| SR1-F7 | accept | resolved: D-fit-smaller-models.54 and the table of homes in `design.md:66-74`; D-prevent-overengineering.28 has its `Changed` line |
| SR1-F8 | accept | resolved: TRIAL-01 runs the baseline first |
| SR1-F9 | accept | resolved: D-fit-smaller-models.53, AGENT-02.S2 |
| SR1-F10 | accept | resolved: AGENT-01.S1 and .S2 state the tool limits |
| SR1-F11 | accept | resolved: D-fit-smaller-models.29 says the user decides a limit that cannot be met |
| SR1-F12 | accept | resolved: REV-02 and D-fit-smaller-models.56 leave out `.specs/` and named folders |
| SR1-F13 | accept | resolved: the three functions moved (`phase_start.py:69`, `:73`, `:92`) |
| SR1-F14 | accept | resolved: `phase_start.py:128` |
| SR1-F15 | accept | resolved: PIECE-05.S1 has a Then step for `SKILL.md` |
| SR1-F16 | accept | resolved: TRIAL-01.S1 lists items for the user; REV-04 |
| SR1-F17 | accept | resolved: GONE-01.S1 and NEIGH-01.S1 are `inspect`; D-fit-smaller-models.40 keeps no lasting test |
| SR1-F18 | accept | resolved: D-fit-smaller-models.55 and ORDER-01 |
| SR1-F19 | accept | resolved: D-fit-smaller-models.52 and .53 split out; the same smell is new in D-fit-smaller-models.67, see SR2-F13 |

## Findings

### SR2-F1 · `retire_scenarios.py --unproven` retires more than the unproven `test` Scenarios, and LOOP-01 proves only its plain path
- **Dimension**: Verification · **Severity**: Major · **Confidence**: high
- **Where**: Spec `LOOP-01` and `LOOP-01.S2` (`spec.md:1225`, `:1239-1244`); Task T64 (`tasks.md:1669-1686`); D-fit-smaller-models.67 in `.specs/decisions/fit-smaller-models.md`; `skills/spec-driven/scripts/retire_scenarios.py:6`, `:15-18`; `skills/spec-driven/triggers/earlier-specs.md:45`, `:51`
- **Problem**: The script is folded in as the loop built it; T64 changes only a blank line. Its `--unproven` mode retires every Scenario ID that appears in any line the Scenario check prints, not only a `test` Scenario that no test proves. LOOP-01 does not say what `--unproven` selects, and LOOP-01.S2 uses one proven and one unclaimed Scenario, so its test passes while the wider selection stays.
- **Evidence**:
  - `retire_scenarios.py:15-18`: `unproven` runs `validate_scenarios.py <feature>` and returns `set(re.findall(r"Scenario ([A-Z][A-Z0-9]*-\d+\.S\d+)", out))` over the whole output
  - `validate_scenarios.py:93-99`: "Scenario {sid} (inspect) has no proof", "has no row in validation.md's Scenario-Anchored table", "is not proven"; `:135`: "Scenario {sid} text drifted from the spec"; `:179`: the warning "Scenario {sid} is claimed by {n} tests"; `:140`: "Scenario {sid} is retired". Its `main` prints every one of them, and each matches the pattern
  - `retire_scenarios.py:6` and `earlier-specs.md:51` both say `--unproven` is for "every `test` Scenario of that feature that no test proves"
  - `earlier-specs.md:45`: "A test that claims a retired Scenario is removed"
  - `docs/research/small-model-loop/iteration-4.md:20` and `iteration-8.md:19`: the model's fix Tickets ran `retire_scenarios.py --unproven` in the runs
- **Failure scenario**: A verification fails on another feature's unproven Scenarios, and LOOP-08 leaves no option to defer. The agent runs `retire_scenarios.py payments --by refunds --unproven`. `payments` also has an `inspect` Scenario whose report row is missing and a Scenario that two tests claim. Both are retired with the unproven ones, and by `earlier-specs.md:45` the two tests are removed. A live part of another feature's contract is withdrawn, and no row of `## Changes to Earlier Specs` names it.
- **Recommendation**: Either remove `--unproven` and keep `--ids`, which removes about eight lines and LOOP-01.S2: the caller passes the IDs the plan's row lists. Or keep it, state in LOOP-01 what it selects (a `test` Scenario whose only error is that no test proves it), and give LOOP-01.S2 a Given that also holds an `inspect` Scenario without a report row and a Scenario two tests claim, both unchanged afterwards. The need for the added text is D-fit-smaller-models.67 ("Each change to a script gets a `test` Scenario") and the `CONTEXT.md` Rule that a Scenario changes only in the Spec that owns it.
- **Would change my mind**: a run of `--unproven` on a fixture feature with an `inspect` Scenario lacking a row and a doubly claimed Scenario that leaves both unchanged.
- **Disposition**: accept, on the agent's recommendation under the user's hand-over. `--unproven` stays and selects only a `test` Scenario whose one fault is that no test proves it; LOOP-01 says so, and LOOP-01.S2 also holds an `inspect` Scenario without a report row and a Scenario two tests claim, both left unchanged.

### SR2-F2 · The reviewers' fixed checks still argue against the separation D-fit-smaller-models.63 requires
- **Dimension**: Practical Judgment · **Severity**: Major · **Confidence**: high
- **Where**: D-fit-smaller-models.63, .61 and .77 in `.specs/decisions/fit-smaller-models.md`; D-prevent-overengineering.15 (its `Changed` line of 2026-12-21) in `.specs/decisions/prevent-overengineering.md`; Spec `SEP-01` (`spec.md:1121`) and `LENS-01` (`spec.md:1173`); Tasks T76, T77 and T82 (`tasks.md:1929`, `:1950`, `:2059-2076`); `agents/spec-reviewer.md:78-79`; `agents/change-reviewer.md:68-69`; `skills/spec-driven/pieces/review-rules.md:23`
- **Problem**: D-fit-smaller-models.63 says the separation holds in the Periphery too, and that "the simplicity rules never argue against it". The plan states that in the Design Pieces only. Both reviewer files keep a Simplicity check that raises a Finding for exactly that structure in the Periphery, and `review-rules.md` keeps a Middle Man smell that fits a route which only hands on to the module with the rule. No Task of the round names either agent file, and T82 adds its lens checks to `review-rules.md` and may change nothing else. Under D-fit-smaller-models.61 the reviewers are the smaller model, which carries out what its file says.
- **Evidence**:
  - `agents/spec-reviewer.md:78`: "**Periphery with core-level structure**: a part outside the core the Problem Statement names (I/O, glue, CRUD, adapters) that the design gives interfaces, components, connectors or types beyond one typed line." `agents/change-reviewer.md:68` says the same of code
  - `agents/spec-reviewer.md:79` and `agents/change-reviewer.md:69`: "abstractions that separate parts that never change apart and that no Scenario's test fakes"
  - `review-rules.md:23`: "**Middle Man**: a class or function that mostly delegates onward. Fix: call the real target." Its one exception is an adapter for a third-party client
  - `rg -n "spec-reviewer|change-reviewer"` over `tasks.md:1624-2143` (T62 to T85) finds nothing; T82's Done-when is "nothing else in the file changed" (`tasks.md:2069`)
  - D-fit-smaller-models.77, Reason: "Both reviewer files are at their word limit"; `wc -w` gives 1,600 and 1,563
- **Failure scenario**: In the quality trial the Chat UI service forwards a delete to the Agent, and the design keeps that part's rule in a module apart from its route, as D-fit-smaller-models.63 asks. The Spec Reviewer raises "Periphery with core-level structure" and recommends merging the two; the Change Reviewer may add a Middle Man for the thin route. The author accepts and puts the rule back into the route file, which is what all six judged designs did.
- **Recommendation**: Reword the two bullets and the smell where they stand, or add one sentence to `review-rules.md`, which both reviewers read first and T82 already edits: keeping a part's own logic apart from the interface it talks through is never raised as Periphery with core-level structure, as an abstraction between parts that never change apart, or as a Middle Man. The need is D-fit-smaller-models.63, the user's: "The simplicity rules never argue against it."
- **Would change my mind**: a Task of this round whose `Where` names both agent files, or a sentence planned for `review-rules.md` that makes the exception.
- **Disposition**: accept, on the agent's recommendation under the user's hand-over. `review-rules.md` says that keeping a part's own logic apart from the interface it talks through is never raised as Periphery with core-level structure, as an abstraction between parts that never change apart, or as a Middle Man (T82, SEP-01.S2).

### SR2-F3 · EDGE-01 collides with the rules on what the grill asks, and its questions come after the record is closed
- **Dimension**: Verification · **Severity**: Major · **Confidence**: high
- **Where**: Spec `EDGE-01` and `EDGE-01.S1` (`spec.md:1094-1105`) against `RULE-07` and `RULE-07.S1` (`spec.md:1006-1015`); D-fit-smaller-models.62 and .73, and the Session path question "May the agent add an edge-case Scenario without asking the user?", in `.specs/decisions/fit-smaller-models.md`; D-prevent-overengineering.5, .6, .26 and .37 in `.specs/decisions/prevent-overengineering.md`; `design.md:201` and `:217-219`; Task T75
- **Problem**: The two criteria cannot both hold in three cases.
  1. **An open boundary that is menial.** EDGE-01 puts every boundary the criteria do not decide to the user. RULE-07, D-prevent-overengineering.6 and D-prevent-overengineering.37 settle a boundary that bears on neither the purpose nor a hard-to-reverse decision as a default. The record changes D-prevent-overengineering.2 for edge cases and leaves .6 and .37 as they are. The `Boundaries` line takes a Scenario, a question or `none`, and has no value for a default.
  2. **A boundary that is a risk.** Two of the seven kinds, repetition and "the action while another ... is under way", are the retries and the concurrency of the private risk check, which D-prevent-overengineering.5 makes a question with "handle it" and "accept the risk". EDGE-01 lets the agent write the Scenario with no question when it reads the criteria as deciding the outcome.
  3. **Timing.** Boundaries are looked for when the Scenarios of a criterion are written, in the new `specify-3-scenarios.md`. By then `specify-2-write.md` has closed the record on the user's confirmation of shared understanding. The line cites a question as `Q[n]`, a Session path number.
- **Evidence**:
  - `spec.md:1013`: "to test a concept's boundary with a concrete case only when the boundary bears on the purpose or on a hard-to-reverse decision"; `skills/grilling/SKILL.md:24`: "any other boundary is a default"; `:34`: "Every other branch is menial, such as how to treat a missing value". The first of the seven kinds is "nothing, one and many"
  - `spec.md:1102`: "a boundary whose outcome they do not decide is a question to the user"
  - D-prevent-overengineering.37: "any other boundary is settled with the simplest rule as a one-line default"; D-prevent-overengineering.26: an ambiguity found at the gate goes to the user "only when the ambiguity bears on the purpose". `rg -n "Changed.*fit-smaller-models" .specs/decisions/prevent-overengineering.md` shows that the re-grill changed .2 and .15 only
  - `skills/spec-driven/pieces/specify-1-start.md:63`: "retries and duplicates; ... concurrency ... A named case is one question with two options"
  - `skills/spec-driven/pieces/specify-2-write.md:3` and `:7`: "The user confirmed shared understanding." "Finish the Grilling Record ... before you write `spec.md`."
  - D-fit-smaller-models.73, Reason, lists what the kinds give for the first trial's feature: "accents and padded text, a second delete, a Message sent after a delete, and a delete while the Agent is writing"
  - The record, "What the judging showed": "contracts and races were settled as defaults instead of asked"
- **Failure scenario**: A criterion says a Conversation is found when its Title or a Message contains the search text. Under "text as people type it" the criteria decide neither padded text nor accents. After the user has confirmed shared understanding, the model asks several such questions, which the questions lens counts against it; or it writes `none` and the edges stay untested; or it settles a default that the line cannot hold. For "a delete while the Agent is writing" it reads the delete criterion as deciding the outcome and writes a Scenario, and the Change must then handle a race the user was never asked to handle or accept.
- **Recommendation**: Put three things to the user, and write the answers into EDGE-01 and D-fit-smaller-models.62, or into RULE-07 and D-prevent-overengineering.6 and .37, so that one says where the other stops. (1) An open boundary that bears on neither the purpose nor a hard-to-reverse decision: the agent settles it by the simplest rule and lists it with the edge-case Scenarios when it presents the spec, or it is always asked. (2) A repetition or "meanwhile" boundary: a risk question under D-prevent-overengineering.5, or an unasked Scenario. (3) When boundaries are looked for: before the shared-understanding check, so that their questions are grill questions, or after it, with a rule for writing them into a finished record. The first option of each adds no question to a run.
- **Would change my mind**: text in D-fit-smaller-models.62 or .73 that names D-prevent-overengineering.5, .6 or .37 and says which holds, and a step in the design that says how a question asked while Scenarios are written enters the record.
- **Disposition**: accept, on the agent's recommendation under the user's hand-over. All three points. (1) An open boundary is asked only when it bears on the purpose or on a hard-to-reverse decision; any other is settled by the simplest rule, gets its Scenario and is listed as a default when the spec is presented. (2) A boundary of the kind "while another action is under way" is always put as the risk check's question, never written as an unasked Scenario. (3) Boundaries are looked for when the Scenarios are written, and a question or default from that step is appended to the record under `### Spec writing` (D-fit-smaller-models.80).

### SR2-F4 · A Small feature that skips Design never reads the separation rule
- **Dimension**: Thought Partnership · **Severity**: Major · **Confidence**: medium
- **Where**: D-fit-smaller-models.63, .74 and .21, and the Session path question "In Design, which wins when the simplest structure would put the Core inside I/O code?", in `.specs/decisions/fit-smaller-models.md`; Spec `SEP-01` (`spec.md:1121`) and `DES-01` (`spec.md:1134`); Tasks T76, T77 and T82; `skills/spec-driven/SKILL.md:19`; `skills/spec-driven/pieces/specify-1-start.md:67-69`; `pieces/specify-3-gate.md:23`; `pieces/execute-2-task.md:36`
- **Problem**: The user's answer is general: code that holds business rules is separate from the infrastructure it is reached through. The plan carries it in the Design Pieces (SEP-01), in the Core table (DES-01) and in a reviewer check that compares "the design's table" with imports. A Small feature with no architectural choice has no Design phase, no `design.md` and no table. On that path the agent reads only the simplicity sentences of the per-Task Piece. Nothing in the Session path, the Decisions or the listed defaults says whether the rule holds there.
- **Evidence**:
  - `SKILL.md:19`: "**Small**: ... Design runs only when the change holds an architectural choice."; `specify-1-start.md:67`: "(a) **Small**: no design document."; `:69`: "Recommend Small for a change you can state in one sentence that touches about three files"
  - `specify-3-gate.md:23`: "run the phase-start command for `design`, or for `tasks` when the feature is Small and holds no architectural choice"
  - `execute-2-task.md:36`: "Write the simplest code that meets the Task's `Done when`, and no more."
  - `spec.md:1121`: "The Design Pieces SHALL state ..."; D-fit-smaller-models.77: "the design's table of business rules against the imports of the modules it names"
  - `rg -n -i "business|infrastructure"` over `tasks-1-plan.md`, `tasks-2-write.md`, `execute-1-start.md` and `execute-2-task.md` finds nothing, and no Task of the round adds it there
- **Failure scenario**: At work a Small feature adds a rule, such as "an order above the credit limit is refused", to an existing HTTP handler. The model goes from the spec to Tasks, reads "the simplest code", writes the rule into the handler and tests it through the route. No reviewer check applies, because there is no table. This is the result of all six judged runs, on a path the quality trial does not take, since its feature is Full.
- **Recommendation**: Ask the user which holds. (a) The rule is stated only where Design runs, and the Trade-off of D-fit-smaller-models.63 says so; nothing is added. (b) A feature whose criteria state a business rule always gets Design, which replaces the judgement "architectural choice" for that case. (c) One sentence of the rule is repeated in the Piece a Small feature does read, where a Task's `Where` is chosen, as D-fit-smaller-models.31 allows. The need for (b) or (c) is D-fit-smaller-models.63.
- **Would change my mind**: a sentence planned for a Piece of Tasks or Execute that states the separation, or a Decision saying it applies only where Design runs.
- **Disposition**: accept, on the agent's recommendation under the user's hand-over. Option (c): the rule is repeated where a Small feature reads it, in `tasks-1-plan.md` where a Task's files are chosen and in `execute-2-task.md` (SEP-02, D-fit-smaller-models.81).

### SR2-F5 · T83 makes each hit of the Verifier's test-file search a failed item, which no Decision or criterion says
- **Dimension**: Thought Partnership · **Severity**: Major · **Confidence**: medium
- **Where**: Task T83 (`tasks.md:2080-2097`); D-fit-smaller-models.77 (`Decided by: agent`), .24 and .34, and the question "Who checks the work, when every agent is GLM?", in `.specs/decisions/fit-smaller-models.md`; D-adopt-sdd-ideas.34 in `.specs/decisions/adopt-sdd-ideas.md`; Spec `LENS-01` (`spec.md:1173`) and `LOOP-08` (`spec.md:1328`); `agents/verifier.md:6`, `:121`; `skills/spec-driven/pieces/execute-3-verify.md:32-36`
- **Problem**: D-fit-smaller-models.77 says the Verifier "runs the same search of the test files". T83 adds that it counts "each as a failed item". A failed item makes the verdict FAIL, fails the completion gate and goes to the user with two options, both about a Scenario. So a Task's sentence changes what fails a feature. The user was offered a Verifier search once, inside a question they rejected as a whole. A search for private names follows a language's naming and will also hit names that are not production code's.
- **Evidence**:
  - `tasks.md:2082`: "and count each as a failed item"; `rg -n "failed item" spec.md design.md` finds no line about the search
  - `agents/verifier.md:6`: "You prove Scenarios; you do not judge code quality"; `:121`: "Write `**Verdict**: FAIL` when the Failed items section lists anything."; D-fit-smaller-models.24: "the Verifier proves Scenarios"
  - `execute-3-verify.md:33-36`: the options are "fix the Change" and "change the Spec", and an error "cannot be left for later"; D-fit-smaller-models.34: "A gap cannot be accepted and left"
  - D-fit-smaller-models.77, Trade-off: "the search for private names follows the naming of the language the Change is written in"
  - D-adopt-sdd-ideas.34: a sensor survivor is a failed item "only when it breaks behavior an Acceptance Criterion of the Spec states"
  - The record's question "Who checks the work, when every agent is GLM?": its option (a) held "the Verifier runs one given search for private names of production code in the Change's test files", and the answer was "none"
- **Failure scenario**: The tests of a Python Change keep a helper named `_client()` in the test file. The Verifier's search lists it, writes a failed item and the verdict FAIL. The agent offers "fix the Change" or "change the Spec". Neither fits, nothing lets the user say it is no breach, and the next round is a new Verifier that can list it again.
- **Recommendation**: Put it to the user. (a) The Verifier does not run the search; the two reviewers do, and a hit is a Finding the user can reject. This removes a step and keeps D-fit-smaller-models.24. (b) The Verifier lists hits apart from the failed items, as it lists unproven behavior. (c) A hit is a failed item; then the Decision says so, and the Piece that follows verification gets a way to record "not a breach".
- **Would change my mind**: a Decision of the record that makes a breach of the test rule a failed verification item and says what the user may decide about one.
- **Disposition**: accept, on the agent's recommendation under the user's hand-over. Option (b), with one addition: the Verifier lists a private-name hit apart from the failed items, as it lists unproven behaviour; a test that only asserts a fake, a configuration or a declared shape does not prove its Scenario and is a gap on that Scenario's row (D-fit-smaller-models.82).

### SR2-F6 · The conventions lens: the `Read first` trace is not in the per-Task command's rules, is stored nowhere, and the reviewers' check names a list they cannot get
- **Dimension**: Engineering Craft · **Severity**: Major · **Confidence**: high
- **Where**: D-fit-smaller-models.70, .76, .77 and .6 in `.specs/decisions/fit-smaller-models.md`; Spec `CONV-01.S1` (`spec.md:1164-1169`), `CTX-08` (`spec.md:465`) and `LENS-01` (`spec.md:1173`); `design.md:203-204`; Tasks T80, T81 and T82 (`tasks.md:2015-2076`); `skills/spec-driven/scripts/phase_start.py:282-288`, `:301`; `skills/spec-driven/pieces/execute-2-task.md:9-13`, `:57`; `prep_change` in `skills/spec-driven/scripts/prep_review.py:342`
- **Problem**: D-fit-smaller-models.70 carries each lens by a written trace that "a reviewer compares with the artifact". For conventions the trace is a `Read first` line in the agent's statement before a Task. Three parts do not connect.
  1. Since D-fit-smaller-models.6 changed, the agent reads the per-Task command's short rules before every Task. They list the statement as Assumptions, Files and Success, and neither T80 nor T81 changes them.
  2. The statement is chat text. No file and no commit body holds it.
  3. The reviewers' check compares the new tests with "the nearest tests the per-Task block printed". That block is printed to the author only. The Change Review context does not hold it, and once every Task is ticked the command prints "Every Task is ticked."
- **Evidence**:
  - `phase_start.py:284`: "1. State in chat, before you write: Assumptions, Files (only the ones `Where` names), Success (...)". T80 changes the block's lines only (`tasks.md:2017`), and T81's `Where` is `execute-2-task.md`
  - D-fit-smaller-models.6, `Changed` 2026-12-21: "a command (`phase_start.py task`) before every Task replaces opening the per-Task Piece again ... the command ran before 12 of 13 Tasks"
  - `execute-2-task.md:57`: the commit body holds the `Searched:` line, each `Removed test:` line, the settled doubts and each `SPEC_DEVIATION`
  - `phase_start.py:301`: "Every Task is ticked."; `prep_change` prints the Decisions, the Spec Review, the files outside every Task and the Repo Standard sources, and no nearest tests
  - `spec.md:1164-1169`: CONV-01.S1 has no Then step for the `Read first` line
- **Failure scenario**: At the second Task the model runs the command, states Assumptions, Files and Success as rule 1 says, and writes its tests in a layout of its own, as in all six judged runs. At the Change Review the reviewer reaches the check for this lens with no list to compare against and skips it.
- **Recommendation**: Choose one. (a) Remove the dependency on what was printed: the reviewer compares the new tests with the other tests in their folder, and the `Read first` line is dropped; the block's two new lines stay. (b) Keep the trace and store it: rule 1 of the command's rules names `Read first`, the line goes into the commit body beside `Searched:`, and CONV-01.S1 gets a Then step for it. The need for (b) is D-fit-smaller-models.70, the user's.
- **Would change my mind**: a file or a commit where the plan has the `Read first` line written, and a command a reviewer can run to get the nearest tests of a finished Task.
- **Disposition**: accept, on the agent's recommendation under the user's hand-over. Option (b): the trace is kept and stored as a `Read:` line in the commit body beside `Searched:`; the command's short rules and the Piece name it, CONV-01.S1 gains a Then step, and the reviewers compare the new tests with the files those lines name.

### SR2-F7 · The `Boundaries` gate check is a script change the user's answer did not include, and it fails an older spec that gains one new criterion
- **Dimension**: Simplicity · **Severity**: Minor · **Confidence**: high
- **Where**: D-fit-smaller-models.73 (`Decided by: agent`) against D-fit-smaller-models.70 (`Decided by: user`) and the Design question "Where does the Core of this round live, and what carries it?", in `.specs/decisions/fit-smaller-models.md`; Spec `EDGE-03` and its three Scenarios (`spec.md:1184-1211`); `design.md:234`; Task T73
- **Problem**: The option the user chose carries each lens by a trace that the user and a reviewer read, and it names two script changes, both of which print inputs. The gate check is a third. It does not make a spec carry the line, because EDGE-03.S3 passes a spec with none. What it adds is a failure for a spec that has the line on some criteria only. Twice in this grill the user turned down checking the author's steps by script.
- **Evidence**:
  - The Design question, option (a): "Tests: a fixed list of boundary kinds with one line per criterion of the cases found"; its Recommended line: "The costs: two script changes to build and test"; D-fit-smaller-models.70, Trade-off: "Two script changes have to be built and tested"
  - D-fit-smaller-models.73, Trade-off: "The gate checks that the line is there and names real Scenarios, not that the kinds were thought through."
  - The record, "A question put and withdrawn": the question "policed the author's steps, where the judging shows the steps followed and the results wrong"; "The point, restated by the user": the two questions asked "how steps are policed and who checks them; neither measures that"
  - `spec.md:1205-1209`: EDGE-03.S3; `rg -c '^\s*\*\*Boundaries\*\*:' spec.md` gives 0 for this spec's 71 criteria
- **Failure scenario**: After K17, a failed verification item of this feature, or of any spec written before the round, is decided "change the Spec". The fix Task writes a criterion from the new Piece, with its `Boundaries` line. `validate_spec.py` then fails every older criterion of that spec, and with it the Build gate of each later Task.
- **Recommendation**: Remove EDGE-03, its three Scenarios and T73. The line stays what D-fit-smaller-models.70 describes, a trace the user sees at the stop after the spec and the Spec Reviewer compares with the criteria. If the user wants a gate, it needs its purpose stated and a rule for a spec that predates the line.
- **Would change my mind**: the user saying they want the gate to fail on this line.
- **Disposition**: accept, on the agent's recommendation under the user's hand-over. EDGE-03, its three Scenarios and T73 are removed; the `Boundaries` line is a trace the user and the Spec Reviewer read.

### SR2-F8 · design.md and the record give the Main path as 19,829 words; it holds 19,998
- **Dimension**: Truthful Reporting · **Severity**: Minor · **Confidence**: high
- **Where**: `design.md:228`; the Design question "What limits hold after this round?" and D-fit-smaller-models.79 (Reason) in `.specs/decisions/fit-smaller-models.md`; Spec `PIECE-01` (`spec.md:158`); Task T62
- **Problem**: The limit question was put to the user with "19,829 words today" and "about 20,950" after the round. Counted at the reviewed commit, the Pieces and agent files hold 19,998 words, and the same per-file targets bring them to about 21,155. The room under the new limit of 21,500 is about 345 words and not 550, before the sentence T72 adds to `SKILL.md`. It is rated Minor because the user's choice of 21,500 still fits the measured figure.
- **Evidence**:
  - `wc -w` over `skills/spec-driven/SKILL.md`, `skills/spec-driven/pieces/*.md`, the `SKILL.md` of `grilling`, `domain-modeling`, `tdd`, `spec-review` and `code-review`, `skills/domain-modeling/pieces/*.md` and `agents/*.md`: 19,998. The same count at `7cd5a6d`, the loop's last commit, is 19,998, and `git diff --stat 7cd5a6d..dfa4330 -- skills agents` is empty
  - The per-file "Words now" figures of `design.md:212-226` match `wc -w`; only the total differs
  - The table's targets for Pieces and agent files sum to 1,157 more words: 19,998 + 1,157 = 21,155
  - The record, "Re-grill after the small-model loop": "the Main path is at its limit of 20,000 words", which agrees with 19,998 and not with 19,829
- **Failure scenario**: The targets are estimates. A Task late in the round, T82 or T83, brings the total above 21,500, the layout test fails in its gate, and by D-fit-smaller-models.29 and .60 the work stops until the user shortens text or raises the limit a third time.
- **Recommendation**: Correct the two figures in `design.md` and in the Reason of D-fit-smaller-models.79, and tell the user the room is about 345 words, so that the limit is confirmed on the measured number.
- **Would change my mind**: a count by the rule of `tests/skill_layout.py` that gives 19,829 at this commit.
- **Disposition**: accept, on the agent's recommendation under the user's hand-over. The figures are corrected: 19,998 words today, and about 21,350 after the round with this review's accepted Findings applied. The user is told the room under 21,500.

### SR2-F9 · The user's Design answer puts one bad and one good test into `tdd`; TEST-01 does not carry it
- **Dimension**: Truthful Reporting · **Severity**: Minor · **Confidence**: high
- **Where**: the Design question "Where does the Core of this round live, and what carries it?", D-fit-smaller-models.70 and .75, in `.specs/decisions/fit-smaller-models.md`; Spec `TEST-01` and `TEST-01.S1` (`spec.md:1147-1157`); Task T78
- **Problem**: Option (a), which the user chose, carries the tests lens by two things: the boundary kinds, and "one bad and one good test example moved back into `skills/tdd/SKILL.md`". TEST-01 and its Scenario state the rule's text and say nothing of the example. T78 moves it, but nothing in the contract fails when it is left out or later cut for words.
- **Evidence**:
  - The Design question, option (a): "and one bad and one good test example moved back into `skills/tdd/SKILL.md`"
  - D-fit-smaller-models.70: "Worked examples are kept for tests only."; D-fit-smaller-models.75, Reason: "No run opened the Trigger file, so no author saw an example of a bad test"
  - `spec.md:1153-1156`: the four Then steps of TEST-01.S1 name the public interface, private parts, configuration values and fakes, and no example
- **Failure scenario**: `skills/tdd/SKILL.md` is planned at 1,090 of 1,200 words. A later edit that needs room moves the example back behind the trigger. TEST-01.S1 still passes, and the author again sees no bad test.
- **Recommendation**: Add one Then step to TEST-01.S1: the skill shows one bad and one good test of the same Scenario. The need is the user's answer, recorded as D-fit-smaller-models.70. If the example is not meant to be part of the contract, D-fit-smaller-models.75 says so.
- **Would change my mind**: a Then step that names the example.
- **Disposition**: accept, on the agent's recommendation under the user's hand-over. TEST-01.S1 gains the Then step for the bad and the good test.

### SR2-F10 · Two branches the design gives the new script functions have no Scenario
- **Dimension**: Verification · **Severity**: Minor · **Confidence**: high
- **Where**: Spec `CTX-07` (`spec.md:443-463`) and `CTX-08` (`spec.md:465-484`); `design.md:232-233`; D-fit-smaller-models.71 and .76 in `.specs/decisions/fit-smaller-models.md`; D-prevent-overengineering.40; Tasks T68 and T80
- **Problem**: `glossary_lines` reads the root `CONTEXT.md` and, "with a `CONTEXT-MAP.md`, each context's whose folder overlaps the paths". Both Scenarios of CTX-07 use a repository with one root glossary or none. `nearest_tests` ranks by two rules, and CTX-08.S1 exercises only the first, the folder of the Task's test file. Its Given does not say whether `test_invoice.py` is one of the four files, so the bound of three may go unexercised as well. By D-prevent-overengineering.40 a behaviour without a Scenario gets no test.
- **Evidence**:
  - `design.md:232`: "the root one, and with a `CONTEXT-MAP.md` each context's whose folder overlaps the paths"; `spec.md:447`: "a fixture repository whose CONTEXT.md defines the terms"
  - `design.md:233`: "the other tests in the folder of a test file `where` names, then the tests that share the longest path with a code file it names"; `spec.md:469`: "a folder tests/billing holding four test files"
  - The record, "VR2-1": a path that contains an Area was the one overlap direction no test used; a fault there survived and became a failed item
- **Failure scenario**: The Verifier plants a fault that drops the `CONTEXT-MAP.md` branch or the second ranking rule. Every test passes and the feature fails verification on it. Or the branch is wrong in a work repository with several contexts, and the block prints another context's Rules.
- **Recommendation**: For each branch, either remove it (the root glossary only; the folder's tests only), or give it one Scenario. The need for a Scenario is the criterion's own words, "the glossary governing the paths" and "nearest"; the fixture `tests/fixtures/context-map/` exists.
- **Would change my mind**: a Scenario whose Given has a `CONTEXT-MAP.md`, and one whose Task names a code file with no test folder of its own.
- **Disposition**: accept, on the agent's recommendation under the user's hand-over. Each branch gets a Scenario: CTX-07.S3 for a repository with a `CONTEXT-MAP.md`, CTX-08.S3 for a code file with no test folder of its own; CTX-08.S1 says the four test files do not include the Task's own.

### SR2-F11 · EDGE-02 words Scenarios in the glossary's terms, while the criteria they must restate keep "a status code" as the model of a concrete value
- **Dimension**: Verification · **Severity**: Minor · **Confidence**: medium
- **Where**: Spec `EDGE-02` (`spec.md:1109-1117`) against `GONE-01.S2` (`spec.md:861-865`); D-fit-smaller-models.69 in `.specs/decisions/fit-smaller-models.md`; D-prevent-overengineering.33; Task T75 (`tasks.md:1908`); `skills/spec-driven/pieces/specify-2-write.md:32`, `:57`
- **Problem**: EDGE-02 limits a Scenario to the protocol details another system depends on. The criterion is not covered. The EARS step, which T75 keeps in `specify-2-write.md`, tells the agent to "Use concrete values (a status code, a message, a bound)", and GONE-01.S2 keeps the rule that every clause of a criterion gets a Then step. A criterion that names a status code therefore needs a Scenario step that EDGE-02 forbids.
- **Evidence**:
  - `specify-2-write.md:32` and `:57`, quoted above; T75: "`specify-2-write.md` keeps closing the record, the spec's parts, EARS and the template"
  - D-prevent-overengineering.33 has said since November that "Every criterion, Scenario, module name and test name uses the glossary's terms", and D-fit-smaller-models.69's Reason says the Scenarios of the six judged runs "are HTTP calls and status codes"
  - D-fit-smaller-models.70, Reason: the model "copied literal text"
- **Failure scenario**: The model writes "IF the Conversation does not exist THEN the API SHALL answer 404", as the EARS line suggests. Its Scenario either repeats 404, and the test is again written against the HTTP layer, or leaves that clause without a Then step.
- **Recommendation**: Make EDGE-02 cover the criterion as well as its Scenarios, and have T75 change the example in the EARS line from "a status code" to a value in the domain's terms. This rewords existing text and adds none. The need is D-fit-smaller-models.69 and D-prevent-overengineering.33.
- **Would change my mind**: T75's text saying that the EARS line changes.
- **Disposition**: accept, on the agent's recommendation under the user's hand-over. EDGE-02 covers the criterion as well as its Scenarios, and T75 changes the example in the EARS line.

### SR2-F12 · T57's new wording of PIECE-05.S1 still fails against design.md's table of homes
- **Dimension**: Verification · **Severity**: Minor · **Confidence**: medium
- **Where**: Task T57 (`tasks.md:1512-1530`); the Session path item "VR3-1" in `.specs/decisions/fit-smaller-models.md`; Spec `PIECE-05.S1` (`spec.md:241-247`); `design.md:66-74`; `validation.md:105`
- **Problem**: The user chose to rewrite the Scenario to "each of the five rules is stated in full in its home, and in no other file except `SKILL.md`". `design.md:74` names `SKILL.md` as the home of Execution Approval and of "only the human runs a review", with the Pieces as partial repeats. Read with that table, the full statements in `execute-1-start.md` and `review-1-dispositions.md` are in another file that is not `SKILL.md`, and the Scenario fails as before. It passes only when the Piece is taken as the home. T57 changes `spec.md` only.
- **Evidence**:
  - `design.md:74`: "Execution Approval; only the human runs a review | `skills/spec-driven/SKILL.md` | `review-1-dispositions.md`, `execute-1-start.md`"
  - `tasks.md:1514`: "No skill file changes."; its `Where` is `.specs/features/fit-smaller-models/spec.md`
  - `validation.md:105`: "Execution Approval is at `skills/spec-driven/SKILL.md:38` and again, all four sentences, at `skills/spec-driven/pieces/execute-1-start.md:11`"
  - The record, "VR3-1": the first two Verifiers passed the Scenario and the third did not
- **Failure scenario**: The fourth Verifier reads the table, takes `SKILL.md` as the home, and marks PIECE-05.S1 a gap on the same two rules.
- **Recommendation**: Have T57 also correct the row of `design.md:74` (home: the Piece of the step; also stated in `SKILL.md`), or word the Scenario as "in its home and in `SKILL.md`". Neither adds a rule.
- **Would change my mind**: T57's `Where` naming `design.md`.
- **Disposition**: accept, on the agent's recommendation under the user's hand-over. T57 also corrects the row of `design.md`: the home is the Piece of the step, and `SKILL.md` states the rule in full as well.

### SR2-F13 · D-fit-smaller-models.67 drops one rule of the loop in its Trade-off line, holds twelve choices and binds only the feature
- **Dimension**: Thought Partnership · **Severity**: Minor · **Confidence**: high
- **Where**: D-fit-smaller-models.67 (`Decided by: agent`, `Binds: feature`) and the "Shared-understanding check of the re-grill" in `.specs/decisions/fit-smaller-models.md`; Task T69 (`tasks.md:1780`); `skills/grilling/SKILL.md:34`; Spec `LOOP-04` to `LOOP-08`; `docs/research/small-model-loop/iteration-1.md` (changes 2 and 5)
- **Problem**: Three things about one Decision.
  1. At the shared-understanding check the user was told "the rest of the loop is folded in and tested". The Decision's Trade-off line then removes one of the loop's rules, "a choice later features must follow is asked, never listed as a default", and T69 deletes it from `grilling`. It changes what the user is asked, and the judging counted "contracts and races were settled as defaults instead of asked" as a defect.
  2. The Decision lists twelve unrelated choices under one ID. Several are rules for all later work (a harness message is never a go-ahead; a fix Task that adds a Scenario comes first). It binds only the feature, so the phase-start block will not list it for a later feature that edits those Pieces.
  3. The loop's change 5 (`tdd`: what to do when a test passes at once, and never the tests of several Scenarios in one step) is in neither the Decision's list nor a criterion.
- **Evidence**:
  - D-fit-smaller-models.67, Trade-off: "One rule of the loop is not kept"; `tasks.md:1780`: "The loop's rule that a choice later features must follow is asked goes"
  - `skills/grilling/SKILL.md:34`: "A choice later features must follow (a contract, what deleting means) is never menial: ask it."
  - `iteration-1.md`, the table of changes: rows 2 and 5
  - D-grill-in-spec-driven.6: "One choice per Decision: a list of unrelated choices is split into separate Decisions."
  - `phase_start.py:205-216`: `binding_decisions` lists a Decision only when it binds the project
- **Failure scenario**: A later feature shortens `execute-1-start.md` and drops "never read another message as a waiver of the review". No binding Decision is printed for that rule, and the reviewer has none to cite.
- **Recommendation**: Put the dropped rule to the user as a question of its own. Split the Decision into one per choice and mark `project` the ones later work must follow. Add change 5 to a criterion, or say it is not kept.
- **Would change my mind**: an answer of the user's that drops the rule.
- **Disposition**: accept, on the agent's recommendation under the user's hand-over. The Decision is split into one per choice, with the lasting rules marked `project` (D-fit-smaller-models.83 to .93); the loop's change 5 gets LOOP-10; the record now says that the user was told of the dropped rule when the spec was presented, and confirmed.

### SR2-F14 · TRIAL-02 does not say whether a lens is judged on what the model proposed or on what stood after the stand-in's challenge
- **Dimension**: Thought Partnership · **Severity**: Minor · **Confidence**: medium
- **Where**: Spec `TRIAL-02` and `TRIAL-02.S1` (`spec.md:1390-1401`); D-fit-smaller-models.64, .65 and .66 in `.specs/decisions/fit-smaller-models.md`; Task T85
- **Problem**: The stand-in must disagree with the model "when it goes in the wrong direction: a wrong recommendation, a design, a test". The report gives each lens "a verdict and evidence from the run's own artifacts". After a challenge the artifacts hold the stand-in's correction. The criterion reads two ways: the verdict is on the final design and tests, or on what the model produced before it was corrected. The first measures the model with a strong user beside it. The second measures it for a user who answers its questions and does not review each test.
- **Evidence**:
  - `spec.md:1397-1398`: "one section for each of the five lenses, with a verdict and evidence from the run's own artifacts" and "each challenge with how the model took it"
  - D-fit-smaller-models.65, Choice, quoted above; D-fit-smaller-models.64, Trade-off: "a trial's verdict depends on who judges it"
- **Failure scenario**: The model proposes the rule inside the route file, the stand-in objects, and the model moves it. The report says the design is quality work, and the user reads that the skills settled the design lens.
- **Recommendation**: One clause in TRIAL-02.S1: each lens's verdict is given for what the model produced before any challenge, and the section says what changed after one. No run is added.
- **Would change my mind**: text in D-fit-smaller-models.65 or in TRIAL-02 that says which state is judged.
- **Disposition**: accept, on the agent's recommendation under the user's hand-over. TRIAL-02.S1 and D-fit-smaller-models.65 say that a lens is judged on what the model produced before any challenge, and that the section says what changed after one.

### SR2-F15 · Names against `CONTEXT.md`: one list under three labels, and two settled terms missing
- **Dimension**: Communication · **Severity**: Minor · **Confidence**: high
- **Where**: Spec `CTX-08`, `CTX-08.S1` and `CTX-08.S2` (`spec.md:465-482`), `CONV-01` (`spec.md:1161`), `CTX-01.S1` (`spec.md:334`), `LENS-01` (`spec.md:1173`); `design.md:179`, `:204`; D-fit-smaller-models.62, .64 and .76, and the Session path questions "May the agent add an edge-case Scenario without asking the user?" and "The point, restated by the user", in `.specs/decisions/fit-smaller-models.md`; `CONTEXT.md:69-71`, `:87-89`, `:163-165`; `skills/spec-driven/scripts/phase_start.py:315`; `scripts/prep_review.py:301`, `:420`; `skills/spec-driven/pieces/specify-2-write.md:108`
- **Problem**:
  1. `CONTEXT.md` defines **Repo Standard** and says to avoid "convention". CTX-08 has the per-Task block print "Convention documents", which D-fit-smaller-models.76 defines as "the rule files `standard_sources` finds". The same list is already printed as "Rule files" by the phase-start block and as "Repo Standard sources" in the review contexts. CTX-08.S2 uses two of the names in one Scenario.
  2. **Edge case.** The Session path settled what one is (D-fit-smaller-models.62). `CONTEXT.md` has no entry, and the spec template keeps an optional `## Edge Cases` section that means something else: criteria for failures the record says to handle.
  3. **Lens.** D-fit-smaller-models.64 binds the project and LENS-01 uses the word. `CONTEXT.md` holds the eleven Outcomes and does not say how the five lenses relate to them, while its Rule keeps skill text in the Main path only when it serves an Outcome.
  4. `design.md:179` and D-fit-smaller-models.64 say "infrastructure" alone, a word `CONTEXT.md:89` says to avoid for Periphery.
- **Evidence**:
  - `CONTEXT.md:71`: "_Avoid_: guideline, convention, style guide"; `spec.md:478-481`: "Given a fixture repository with no rule file ... Then its convention-documents line"
  - `phase_start.py:315`: "- Rule files:"; `prep_review.py:420`: "- Repo Standard sources:"; `design.md:204`: "- Convention documents:"
  - `specify-2-write.md:108`: "[Edge Cases: add only for a failure the record says to handle that reads better apart; each is a criterion as above.]"
  - `rg -n -i "edge case|lens" CONTEXT.md` finds only "true edge cases" inside the Outcome entry
- **Failure scenario**: The smaller model meets "Rule files" at the start of Execute and "Convention documents" before a Task and treats them as two things, or it puts its boundary Scenarios into an `## Edge Cases` section.
- **Recommendation**: Use one name for the list; the script's first name is "Rule files" and the glossary's is Repo Standard. Add **Edge case** and **Lens** to `CONTEXT.md` in the Task that first uses each, and say what the `## Edge Cases` section is for now. DOM-02 of this plan asks the same of every grill.
- **Would change my mind**: an entry for each of the two terms in `CONTEXT.md`, or a line of the Session path saying they are not terms of the domain.
- **Disposition**: accept, on the agent's recommendation under the user's hand-over. The per-Task block's line is `Rule files`, the name the phase-start block already uses; **Edge case** and **Lens** enter `CONTEXT.md`; the template's optional `Edge Cases` section goes; "infrastructure" alone becomes "communication infrastructure".

### SR2-F16 · Four stale statements in the plan and the record
- **Dimension**: Truthful Reporting · **Severity**: Cosmetic · **Confidence**: high
- **Where**: `tasks.md:1717` (T66); the Consequences of `.specs/decisions/fit-smaller-models.md` and its row in `.specs/decisions/summary.md:10`; the Assumptions table (`spec.md:140`); `spec.md:14`
- **Problem**: Each of these says something the repository no longer bears out.
  - T66 reuses "the fixture `spec-small-non-ears`". No such fixture exists or ever did.
  - The record's Consequences say the Pieces hold "at most 1,100 words" and "The total word limit is 20,500", and `summary.md` says 1,100. D-fit-smaller-models.79 sets 1,200 and 21,500.
  - The Assumptions row on opencode still gives the redirected config folders as the trial's isolation. D-fit-smaller-models.50 replaced that on 2026-12-16, after the check failed.
  - `spec.md:14` cites `ensure_graphify` and four more functions at lines of `prep_review.py`. They have lived in `phase_start.py` since T2.
- **Evidence**:
  - `ls tests/fixtures | rg -i ears` and `git log --all --oneline -- tests/fixtures/spec-small-non-ears` both print nothing
  - `rg -n "1,100 words|20,500" .specs/decisions/fit-smaller-models.md .specs/decisions/summary.md`: the Consequences bullets "The 28 workflow files ..." and "After the re-grill ...", and the row of `summary.md:10`
  - D-fit-smaller-models.50, `Changed` 2026-12-16: "the check with the three variables alone failed"
  - `rg -n "^def (ensure_graphify|refresh_graph|standard_sources|feature_records)" skills/spec-driven/scripts`: `phase_start.py:99`, `:115`, `:124`, `:133`
- **Failure scenario**: A worker looks for the fixture T66 names and stops, or a reader of `summary.md` takes 1,100 words as the limit.
- **Recommendation**: Correct the four places.
- **Would change my mind**: nothing checkable; this is wording.
- **Disposition**: accept, on the agent's recommendation under the user's hand-over. The four places are corrected.
