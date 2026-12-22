# Fit Smaller Models Design

**Spec**: `.specs/features/fit-smaller-models/spec.md`
**Grilling Record**: `.specs/decisions/fit-smaller-models.md` (Design section: D-fit-smaller-models.41 to .51, and .70 to .79 for the re-grill; Review section: D-fit-smaller-models.52 to .69)
**Status**: Draft

---

## Core

The core is the **Main path** cut into **Pieces**, with the script that hands each phase its facts. It lives in folders, as confirmed with the user (D-fit-smaller-models.41): each workflow skill's `SKILL.md` and `pieces/` folder hold its Pieces, its `triggers/` folder holds its **Trigger files**, and `skills/spec-driven/scripts/phase_start.py` prints the facts.

## Modules

### Core modules

#### The Pieces

One file per moment of use. A Piece is at most 1,100 words, ends with a `Next:` line, and links no Markdown file under `skills/` or `agents/` except a Piece named on that line and Trigger files. The word targets below come from the audit's section tables and sum to about 19,300 with the agent files.

| Piece | Opened when | Holds | Target words | `Next:` |
| --- | --- | --- | ---: | --- |
| `skills/spec-driven/SKILL.md` | the skill is loaded | what the workflow is, the rules that hold in every phase (the Need rule, honest disagreement, the writing rules), the phase-start command | 900 | run the phase-start command; it names the Piece to open |
| `skills/spec-driven/pieces/specify-1-start.md` | Specify starts | what to do before the first question, with the two discovery listings and the search for an existing capability stated in full; the order of the grill; the private risk check; the scope question | 1,000 | end the turn with a question; at shared understanding open `specify-2-write.md` |
| `skills/spec-driven/pieces/specify-2-write.md` | the user confirms shared understanding | closing the record; EARS criteria; Scenarios and proof types; the one spec template | 1,050 | `specify-3-gate.md` |
| `skills/spec-driven/pieces/specify-3-gate.md` | the spec is written | the closure gate; `validate_spec.py`; presenting the spec | 400 | end the turn; after the user replies run the phase-start command for `design`, or for `tasks` when the feature is Small with no architectural choice |
| `skills/spec-driven/pieces/design-1-core.md` | Design starts | the simplicity rules; the Core question; the approach question; concerns with a concrete case | 700 | `design-2-write.md` |
| `skills/spec-driven/pieces/design-2-write.md` | the Core is confirmed | the three structures; coupling; the reuse table; recording Decisions; the design template; presenting it | 1,050 | end the turn; after the user replies run the phase-start command for `tasks` |
| `skills/spec-driven/pieces/tasks-1-plan.md` | Tasks starts | Tickets and Tasks; the order check; the coverage matrix; the gate commands | 850 | `tasks-2-write.md` |
| `skills/spec-driven/pieces/tasks-2-write.md` | the Tasks are settled | the tasks template; `validate_tasks.py`; presenting it; that `/spec-review` is the user's to run | 600 | end the turn |
| `skills/spec-driven/pieces/review-1-dispositions.md` | a reviewer returns | the Findings table; Dispositions; grilling a Finding; applying accepted Findings; a rejection whose reason is a rule for the future; Execution Approval | 900 | end the turn |
| `skills/spec-driven/pieces/execute-1-start.md` | the user says to execute | checking Execution Approval from the phase-start block; `validate_tasks.py`; the trigger for batch workers | 300 | `execute-2-task.md` |
| `skills/spec-driven/pieces/execute-2-task.md` | every Task starts | reading the Task; the doubt rule with `SPEC_DEVIATION`; touching only what the Task needs; the sentences of the search before adding that a Task needs; the `tdd` loop, by name; the gate; ticking the Task; the commit | 900 | `execute-2-task.md` for the next Task, or `execute-3-verify.md` after the last |
| `skills/spec-driven/pieces/execute-3-verify.md` | the last Task is committed | the verification context; starting the `verifier` agent; `validate_state.py`; a pass; the failed items, one per turn | 700 | end the turn |
| `skills/spec-driven/pieces/report-format.md` | a reviewer writes its report | the report format and the Finding format | 950 | write the report and reply |
| `skills/spec-driven/pieces/review-rules.md` | a reviewer starts judging | the Smell Baseline; the failure-mode rule; the sentences of the Need rule a reviewer judges by | 450 | `report-format.md` |
| `skills/grilling/SKILL.md` | a grill starts | the interview rules | 1,000 | ask the first question and end the turn |
| `skills/domain-modeling/SKILL.md` | a grill starts | what is written and when; the glossary duties | 600 | `pieces/grilling-record.md` at the first answer |
| `skills/domain-modeling/pieces/grilling-record.md` | the first answer arrives, and again when the record is closed | the record's format and template; changing a Decision in place; `summary.md` | 1,100 | ask the next question and end the turn |
| `skills/tdd/SKILL.md` | a Task has a `test` Scenario | the red, green, refactor loop for one Scenario; the test rule | 700 | return to `execute-2-task.md` |
| `skills/spec-review/SKILL.md`, `skills/code-review/SKILL.md` | the user runs the command | review prep; starting the named agent or stopping; the SonarQube question | 350 together | `review-1-dispositions.md` |

The agent files are loaded whole by the harness, so they are not cut. Each is at most 1,600 words: `agents/spec-reviewer.md`, `agents/change-reviewer.md` and the new `agents/verifier.md`, which holds the Verifier's checklist and its report template with one section for failed items. The Spec Reviewer's file has it run the two discovery listings (D-fit-smaller-models.51).

Trigger files, each at most 1,100 words and named by one line in the Piece where its trigger can occur:

| Trigger file | Trigger | Named in |
| --- | --- | --- |
| `skills/spec-driven/triggers/tickets.md` | the plan needs more than one Ticket, or the user says "publish tickets" | `tasks-1-plan.md`, `review-1-dispositions.md` |
| `skills/spec-driven/triggers/decisions.md` | a skill needs the Decisions that bind some paths and has no script-built block, or the block names a record it could not read | `SKILL.md`, and the neighboring skills that read Decisions |
| `skills/spec-driven/triggers/pause-resume.md` | the user pauses or resumes work | `SKILL.md` |
| `skills/spec-driven/triggers/foreign-plan.md` | the input is a plan written outside spec-driven, or a legacy plan; holds the Kiro and OpenSpec interop | `specify-1-start.md` |
| `skills/spec-driven/triggers/earlier-specs.md` | the feature changes or retires an earlier Scenario | `specify-2-write.md`, `tasks-1-plan.md` |
| `skills/spec-driven/triggers/batch-workers.md` | the plan has more than eight Tasks | `execute-1-start.md` |
| `skills/spec-driven/triggers/research.md` | the design depends on technology nobody in the session has verified | `design-1-core.md` |
| `skills/spec-driven/triggers/walkthrough.md` | the user asks to be walked through the built feature | `execute-3-verify.md` |
| `skills/spec-driven/triggers/touched-old-test.md` | a Task touches a test that claims no Scenario | `execute-2-task.md` |
| `skills/tdd/triggers/fakes.md` | a test needs a fake | `skills/tdd/SKILL.md` |
| `skills/tdd/triggers/test-examples.md` | a test is flagged as Implementation-Coupled, or the user asks what makes a good test | `skills/tdd/SKILL.md` |
| `skills/domain-modeling/triggers/context-format.md` | a term is written and `CONTEXT.md` does not exist yet, or the repository has a `CONTEXT-MAP.md` | `skills/domain-modeling/SKILL.md` |

`skills/spec-driven/references/` is deleted. So are `lessons.md`, `context-limits.md` and `code-analysis.md`, with nothing in their place.

`coding-principles.md` is deleted too, and the rules kept from it have these homes (D-fit-smaller-models.54). A home states the rule in full; another Piece repeats only the sentences its own step needs (D-fit-smaller-models.31).

| Rule | Home | Repeated, in part, in |
| --- | --- | --- |
| The Need rule: nothing beyond what was asked | `skills/spec-driven/SKILL.md` | `review-rules.md` |
| Disagree honestly; the writing rules | `skills/spec-driven/SKILL.md` | none |
| Search before adding | `specify-1-start.md` | `design-2-write.md`, `execute-2-task.md` |
| The simplicity rules Design reads | `design-1-core.md` | none |
| The doubt rule with `SPEC_DEVIATION`; touch only what the Task needs; every changed line traces to the Task; the check for overcomplication | `execute-2-task.md` | none |
| Never weaken a Scenario-proving test; what a test fakes | `skills/tdd/SKILL.md` | `review-rules.md` |
| Execution Approval; only the human runs a review | `skills/spec-driven/SKILL.md` | `review-1-dispositions.md`, `execute-1-start.md` |

#### `skills/spec-driven/scripts/phase_start.py`

Prints the facts a phase needs, for the author. It also holds the functions that find those facts, which `prep_review.py` imports (D-fit-smaller-models.43).

- `main(argv: list[str] | None = None) -> int` - the command `phase_start.py <specify|design|tasks|execute> [feature] [--paths PATH ...] [--root DIR]`. It prints the block and returns 0, or prints a line that starts with `STOP:` and returns 1.
- `phase_block(root: str, phase: str, feature: str | None, paths: list[str]) -> list[str]` - the lines of the block: the repository, the skill's directory, graphify and the refreshed graph, the rule files, one line per binding Decision, the legacy decision sources that exist, the feature's record with the Choice of each of its Decisions, the Spec Review line (for `execute`), and the Piece to open.
- `binding_decisions(root: str, paths: list[str]) -> list[tuple[str, str, str]]` - the ID, the title and the record's path of every Decision that binds the project in an `active` record whose Areas overlap `paths`.
- `own_decisions(root: str, feature: str) -> list[tuple[str, str, str]]` - the ID, title and current Choice of every Decision in the feature's own record.
- `legacy_sources(root: str) -> list[str]` - the legacy decision sources that exist: the root `docs/adr/`, each context's `docs/adr/`, and a `## Decisions` section in `.specs/STATE.md`.
- `review_line(root: str, feature: str) -> str` - for `execute`: that the feature has no Spec Review yet, or the latest review file with its pending Findings, or that every Finding of it has a Disposition.
- Moved here from `prep_review.py`: `Stop`, `run(cmd: list[str], cwd: str) -> tuple[int, str, str]`, `must_git(root: str, *args: str) -> str`, `ensure_graphify(root: str) -> str`, `refresh_graph(root: str) -> str`, `standard_sources(root: str) -> tuple[list[str], list[str]]` (the rule files and the lint configs), `feature_records(root: str, feature: str) -> list[str]`, `features_dir(root: str) -> str`, `latest(fdir: str, prefix: str) -> str | None`, `disposition_status(path: str) -> tuple[int, list[str]]`, and `SKILL_DIR`. One of them changes: `standard_sources` no longer lists a file under `docs/research/`.

For `design`, `tasks` and `execute` the paths are the `Areas` of the feature's record. For `specify` the author passes `--paths`.

### Peripheral modules

One typed line per module or function.

- `skills/spec-driven/scripts/prep_review.py`: `prep_verify(args: argparse.Namespace, root: str) -> list[str]` - the new `verify <feature> [--critical]` mode: the feature, its plan files and record, the diff base, the commands to run, the report path and the line `Faults to inject: 3`, or `Faults to inject: 5` with `--critical` (D-fit-smaller-models.53).
- `skills/spec-driven/scripts/prep_review.py`: `outside_tasks(root: str, feature: str, changed: list[str]) -> list[str]` - the changed files that no Task's `Where` names, listed in the Change Review context; files under `.specs/` are left out, and a file under a folder that a `Where` names counts as named (D-fit-smaller-models.56).
- `skills/spec-driven/scripts/prep_review.py`: the `spec`, `change` and `verify` contexts print one line per binding Decision (`phase_start.binding_decisions`) and the legacy decision sources that exist (`phase_start.legacy_sources`), for the plan's or the Change's paths.
- `skills/spec-driven/scripts/prep_review.py`: `change` mode takes `--no-sonar` and then prints one line saying the SonarQube evidence is missing by the user's choice; `reviewer_lessons` is removed.
- `skills/spec-driven/scripts/validate_state.py`: `_verdict(text: str) -> str | None` - reads the `**Verdict**:` line, or the `**Overall**:` line of a report written before this change; a report with neither has no verdict and fails.
- `skills/spec-driven/scripts/validate_state.py`: `_scenario_errors(root: str, feature: str) -> list[str]` - the errors of the Scenario check for the feature and for every feature.
- `skills/spec-driven/scripts/validate_spec.py`: accepts the scopes Small and Full, and reads Medium, Large and Complex as Full; requires an `Assumptions` section or the older `Decisions & Assumptions`; checks the Decisions table and the Requirement Traceability table only where a spec has them.
- `skills/spec-driven/scripts/validate_tasks.py`: no longer requires `Execution Plan`; checks a diagram against `Depends on` only where a plan has both; gives no warning when a `Where` names one code file and its test file (`is_test_path` of `scenarios_lib.py` tells which is which).
- `skills/spec-driven/scripts/lessons.py`: deleted.
- `render-adapters.js`: a fourth argument, the omp agent folder; for each file under `agents/` it also writes `<omp-dir>/agents/<name>.md` with a header that holds `name`, `description` and a `tools` list with no editing tool (D-fit-smaller-models.47).
- `install.sh`: passes `${PI_CODING_AGENT_DIR:-$HOME/.omp/agent}` to the renderer when `omp` is on PATH or that folder exists; its header comment no longer says omp reads the Claude files.
- `tests/skill_layout.py`: `check(root: str) -> list[str]` - one message per broken rule of the layout: a word limit of a Piece, a Trigger file, an agent file or the Main path as a whole, a missing `Next:` line, a sideways link, a file of unknown kind under a workflow skill, the text `<skill-dir>`. It is test support and is not installed.
- `tests/test_skill_layout.py`, `tests/test_phase_start.py`, and additions to `tests/test_prep_review.py`, `tests/test_validate_state.py`, `tests/test_validate_spec.py`, `tests/test_validate_tasks.py` and `tests/test_install.py`: one test per `test` Scenario.

`CONTEXT.md` loses two pointers to deleted files: its Grandfathered Test entry names `standards.md` section 3, and its Collaborator entry names `skills/tdd/mocking.md`. Each is removed in the Task that deletes the file.

The six neighboring skills are rewritten file by file from their per-file reports. `diagnosing-bugs` gets the hand-off of D-fit-smaller-models.26. No file of theirs is split or moved.

## Components and Connectors

```mermaid
graph LR
    AUTHOR[author agent] -->|runs at each phase start| PS[phase_start.py]
    PS --> GRAPH[(graphify)]
    PS --> REC[(.specs/decisions records)]
    PS -->|names the Piece to open| PIECES[Pieces]
    AUTHOR -->|reads, one at a time| PIECES
    PIECES -->|one trigger line each| TRIG[Trigger files]
    AUTHOR -->|after the last Task| PV[prep_review.py verify]
    PV -->|imports| PS
    PV -->|context, unchanged| VER[verifier agent]
    VER --> VAL[validation.md]
    AUTHOR --> VS[validate_state.py]
    VS --> VAL
    VS --> SCEN[validate_scenarios.py]
    HUMAN[user] -->|/spec-review, /code-review| PR[prep_review.py spec, change]
    PR -->|imports| PS
    PR --> REV[reviewer agents]
```

| Connector touching the core | Kinds of coupling | Direction | Abstraction |
| --------------------------- | ----------------- | --------- | ----------- |
| Piece → next Piece (`Next:` line) | semantic (a file name); development (a rename touches the Piece before it) | each Piece depends on the one it names; no cycle except the per-Task Piece naming itself | none |
| Piece → Trigger file (one line) | semantic (a file name and a trigger) | the Trigger file depends on nothing in the Main path | none |
| `SKILL.md` → `phase_start.py` (a command) | operational (a process); semantic (the names of the block's lines) | the Pieces depend on the script | none |
| `phase_start.py` → Pieces ("Open next" line) | semantic (five file names) | core to core | none |
| `prep_review.py` → `phase_start.py` (import) | development | periphery depends on core | none |
| `phase_start.py` → graphify (a process) | operational | core depends on an outside tool | none: nothing fakes it, and the tests use the real graphify, as this repository requires |
| `phase_start.py` → Grilling Records (file format) | semantic (the header lines and the `Choice` and `Binds` lines of a Decision) | core reads periphery's files | none |

Outside connectors: `phase_start.py` prints its block in a fixed shape, one fact per line, and exits 1 on a `STOP:`. It tolerates what costs no code when it reads a record: a Decision without a `Choice` line is skipped, a header field in any order is read, and a record it cannot parse is named in the block and not fatal. The agent headers `render-adapters.js` writes follow each harness's format exactly.

## Allocation

The skills are plain files that `install.sh` copies into the Claude config folder, where opencode and omp also read them; the agents are rendered per harness. The scripts run on Python's standard library. The tests run with `python3 -m unittest discover -s tests`, against throwaway fixture repositories and against this repository's own skill tree. The two trial runs install into throwaway folders through `CLAUDE_CONFIG_DIR`, `OPENCODE_CONFIG_DIR` and `PI_CODING_AGENT_DIR`, and run opencode with a private server so that it reads them (D-fit-smaller-models.50). The baseline run installs from the commit before this feature, `8755d5b`, checked out in a separate worktree; the second run installs from the feature's head.

## Code Reuse Analysis

### Reuse Table (one row per planned module or component)

| Planned module or component | Searched (terms / queries) | Nearest existing equivalent | Decision | Why |
| --------------------------- | -------------------------- | --------------------------- | -------- | --- |
| `phase_start.py` | `symbols --match graphify,harness,agent,render,stop,gate,phase,verifier,status,preflight,doctor,check`; `rg "def (ensure_graphify\|standard_sources\|feature_records)"` | `prep_review.py:138`, `:162`, `:191` | New, with moved functions | No script prepares a phase for the author; the fact-finding functions exist and move here |
| `binding_decisions` | `rg -n "Binds\|Areas" skills/spec-driven/scripts` | `prep_review.py:191` `feature_records` (finds records by feature, not by path, and reads no Decision) | New | Nothing reads a Decision's Choice today |
| `prep_review.py verify` | `symbols --match verify,verifier,context`; `rg "def prep_"` | `prep_review.py:366` `prep_spec`, `:410` `prep_change` | Extend | A third mode beside the two that build a checker's context |
| `outside_tasks` | `rg -n "Where" skills/spec-driven/scripts` | `validate_tasks.py:240` reads `Where` for its warning | New | Nothing compares `Where` with the changed files; it reuses that file's `FILE_HINT_RE` |
| `validate_state.py` verdict and Scenario checks | `rg -n "_verdict\|--all"` | `validate_state.py:55`, `validate_scenarios.py` `--all` | Extend | The gate calls the check that exists |
| `agents/verifier.md` | `rg -l -i verifier skills agents` | `references/validate.md`, `references/sub-agents.md` | New, from existing text | The Verifier has no agent file; its text exists in two references |
| omp agent rendering | `rg -n "opencodeDir" render-adapters.js` | `render-adapters.js:68` (the opencode branch) | Extend | A third target in the same loop |
| `tests/skill_layout.py` | `symbols --match budget,layout,words,count` | none | New | Nothing checks the skills' size or layout |
| The Pieces and Trigger files | the section tables of `docs/research/skill-audit/` | the 28 workflow files | Extend | The text exists; it is cut, shortened and given one home per rule |

## Re-grill: quality by the five lenses (2026-12-21)

This section adds to the design above. Where the two differ, this section holds.

### Core

The core of this round is the text and the script output that make a smaller model do the judgement work of the five lenses (D-fit-smaller-models.64). It is carried by written traces at the step, with a script printing the inputs it can, as confirmed with the user (D-fit-smaller-models.70).

| Business rule of this round | Module that holds it | Reached through |
| --- | --- | --- |
| The grill works from the glossary | `skills/grilling/SKILL.md`, with the record format in `skills/domain-modeling/pieces/grilling-record.md` | the `Glossary` lines of `phase_start.py specify` |
| Nothing already answered, and no code shape, is asked in Specify | `skills/grilling/SKILL.md` | none |
| Edge cases become Scenarios or questions | `skills/spec-driven/pieces/specify-3-scenarios.md` | the Waiting points of `phase_start.py boundaries` |
| Business rules are kept apart from infrastructure, and the design is grilled | `skills/spec-driven/pieces/design-1-core.md` | none |
| A test reaches the code through the business rule's public interface | `skills/tdd/SKILL.md` | none |
| Code and tests follow what the repository has | `skills/spec-driven/pieces/execute-2-task.md` | the `Rule files` and `Nearest tests` lines of `phase_start.py task` |

### The traces

Each is the public side of a rule: what the agent writes and where.

- **Glossary lines**, printed by `phase_start.py specify`: `- Glossary terms: <names>`, then `- Glossary Relationship: <text>` and `- Glossary Rule: <text>`, one per line; `- Glossary: none found` when no `CONTEXT.md` governs the paths.
- **The glossary pass**, in the agent's first message and in the record's Context:

  ```markdown
  **Glossary pass**

  | Glossary line | This request | Question |
  | --- | --- | --- |
  | Rule: [text] | keeps | - |
  | Rule: [text] | changes: [what] | Q[n] |
  | Term: [name] | undecided: [what the glossary does not say] | Q[n] |
  ```

- **The `Glossary` line**, last in every question entry of a record: `- **Glossary**: wrote "[the term, Relationship or Rule]"` or `- **Glossary**: no change`.
- **The `Boundaries` line**, after the Scenarios of each criterion: `**Boundaries**: nothing, one, many: [ID, Q[n] or none]; limits: ...; kinds: ...; text: ...; order and repetition: ...; afterwards: ...; meanwhile: ...`.
- **The Core table**, in the Core question and at the top of `design.md`'s Core section: `| Business rule | Module that holds it | Reached through | Its Scenarios are tested by calling |`.
- **The per-Task block's new lines**: `- Rule files: <paths, or none found>` and `- Nearest tests: <up to three paths, or none found>`.

### Pieces and Trigger files

Word targets are estimates. The limits are 1,200 words per Piece and Trigger file, 1,600 per agent file and 24,000 for the Pieces and agent files together (D-fit-smaller-models.79). The table shows the targets of this round; the section of 2026-12-22 gives each file as the prototype has it.

| File | Change | Words now | Target |
| --- | --- | ---: | ---: |
| `skills/grilling/SKILL.md` | the glossary pass; the two questions never asked; "Two escapes" leaves; four cut clauses return | 1,095 | 1,100 |
| `skills/grilling/triggers/escapes.md` | new Trigger file: "you decide" and "decide the rest" | - | 200 |
| `skills/domain-modeling/SKILL.md` | the step after every answer names the glossary | 548 | 580 |
| `skills/domain-modeling/pieces/grilling-record.md` | the `Glossary` line in the question entry and its template | 1,091 | 1,115 |
| `skills/spec-driven/pieces/specify-1-start.md` | the `Glossary` lines of the block; the risk list and the scope clause return | 1,082 | 1,130 |
| `skills/spec-driven/pieces/specify-2-write.md` | the Scenario rules leave | 1,016 | 700 |
| `skills/spec-driven/pieces/specify-3-scenarios.md` | new Piece: Scenarios, the wording rule, the seven kinds and the `Boundaries` line | - | 570 |
| `skills/spec-driven/pieces/specify-4-gate.md` | renamed from `specify-3-gate.md`; the presentation lists the edge-case Scenarios | 376 | 410 |
| `skills/spec-driven/pieces/design-1-core.md` | the separation before the simplicity rules; the Core table; the approach and pattern questions | 647 | 840 |
| `skills/spec-driven/pieces/design-2-write.md` | the Core table in the template | 946 | 990 |
| `skills/spec-driven/pieces/execute-2-task.md` | the `Read first` line; follow what was read | 912 | 965 |
| `skills/tdd/SKILL.md` | setup and reset in the test rule; one bad and one good example; a cut clause returns | 898 | 1,090 |
| `skills/tdd/triggers/test-examples.md` | loses the two examples that moved | 509 | 420 |
| `skills/spec-driven/pieces/review-rules.md` | one check per lens | 844 | 1,070 |
| `agents/verifier.md` | the search of the test files; two cut clauses return | 1,188 | 1,240 |

The Pieces and agent files together held 19,998 words before this round (the figure 19,829 was a miscount, SR2-F8). The prototype of the quality loop, which built these targets and what followed, holds 22,982.

### Scripts

- `skills/spec-driven/scripts/phase_start.py`: `glossary_lines(root: str, paths: list[str]) -> list[str]` - the `Glossary` lines of the `CONTEXT.md` files that govern `paths`: the root one, and with a `CONTEXT-MAP.md` each context's whose folder overlaps the paths. `phase_block` adds them for `specify`.
- `skills/spec-driven/scripts/phase_start.py`: `nearest_tests(root: str, where: list[str], limit: int = 3) -> list[str]` - up to `limit` existing test files: the other tests in the folder of a test file `where` names, then the tests that share the longest path with a code file it names. `task_block` prints them with the rule files of `standard_sources`.
- `skills/spec-driven/scripts/scenarios_lib.py`: `FILE_HINT_RE` moves here from `validate_tasks.py`.
- `skills/spec-driven/scripts/retire_scenarios.py`: leaves a blank line before a note that follows a retired Scenario.
- `tests/test_phase_start.py`, `tests/test_validate_spec.py`, `tests/test_prep_review.py`, a new `tests/test_retire_scenarios.py`, and fixtures under `tests/fixtures/`: one test per `test` Scenario of the re-grill.

### Components and connectors

| Connector touching the core | Kinds of coupling | Direction | Abstraction |
| --- | --- | --- | --- |
| `skills/grilling/SKILL.md` → the `Glossary` lines of the block | semantic (three line names) | the Piece depends on the script's output | none |
| `phase_start.py` → `CONTEXT.md` | semantic (the headings `Relationships` and `Rules`, and bold term names) | core reads the project's file; a glossary without those headings prints its terms only | none |
| `execute-2-task.md` → the per-Task block | semantic (two line names) | the Piece depends on the script's output | none |
| `review-rules.md` → the traces | semantic (the names of the traces) | the reviewers depend on what the author wrote | none |

### Allocation

The loop of D-fit-smaller-models.64 and .65 ran as runs Q1 to Q7 on the prototype; its reports are in `docs/research/small-model-quality-loop/`. The run that follows the build is described in the section of 2026-12-22.

### Reuse

| Planned module or component | Searched | Nearest existing equivalent | Decision | Why |
| --- | --- | --- | --- | --- |
| `glossary_lines` | `symbols --match glossary,context,relationship,rules,terms,domain`; `rg -n "CONTEXT\.md" skills/spec-driven/scripts` | `prep_review.py:102`, which only protects `CONTEXT.md` from edits | New | nothing reads the glossary's content |
| `nearest_tests` | `symbols --match nearest,neighbour,sibling,convention,standard,is_test_path,test_path` | `scenarios_lib.py:79` `is_test_path`; `validate_tasks.py:56` `FILE_HINT_RE` | New, reusing both | nothing ranks tests by nearness |
| Convention documents in the per-Task block | the same search | `phase_start.py:124` `standard_sources` | Reuse | it already finds the rule files |
| The Pieces and Trigger files | the files themselves | the existing Pieces | Extend | text is added and moved |

### The rules the loop cut (LOOP-09)

Each returns to the file it was cut from:

- `agents/verifier.md`: a scratch copy by copying the affected files when no worktree is possible; "shift a bound by one" among the faults.
- `skills/grilling/SKILL.md`: one question per turn "even when two questions look independent"; options are never "Option A" or "how should it work?"; "if I reject every option, ask again with new ones".
- `skills/spec-driven/pieces/specify-1-start.md`: the full list of the private risk check (input validation and bounds; failure and partial failure; idempotency, retries and duplicates; auth boundaries and rate limits; concurrency and ordering; data lifecycle and expiry; observability; an outside dependency failing; state-transition integrity); the scope's reasoning "tied to the purpose and the domain model".
- `skills/tdd/SKILL.md`: a test that passes before its code exists because the behaviour was already there is told to the user.

The loop also cut the example "asking what a *Rate* is models the domain, a `Rate` class does not". The glossary pass takes its place.

### Tech Decisions of the re-grill

| Decision | See |
| --- | --- |
| A judgement step is carried by a written trace, with a script printing the inputs it can | D-fit-smaller-models.70 |
| The glossary pass | D-fit-smaller-models.71 |
| Every question entry of a record carries a `Glossary` line | D-fit-smaller-models.72 |
| A `Boundaries` line per criterion, from seven kinds | D-fit-smaller-models.73 |
| The Core question is a table of business rules, modules and interfaces | D-fit-smaller-models.74 |
| The test rule covers setup and reset, and `tdd` shows one bad and one good test | D-fit-smaller-models.75 |
| The per-Task block names what to read first | D-fit-smaller-models.76 |
| The lens checks live in `review-rules.md` and in the Verifier's file | D-fit-smaller-models.77 |
| Layout changes of the re-grill | D-fit-smaller-models.78 |
| The limits: 1,200 words per Piece, 24,000 in all | D-fit-smaller-models.79 |

## Re-grill: the quality loop (2026-12-22)

This section adds to the design above and to the section of 2026-12-21. Where they differ, this section holds.

### Core

The core of this round is the rule that refuses a plan which breaks the separation of D-fit-smaller-models.63. Seven runs showed that text and printed facts were not enough for that judgement (D-fit-smaller-models.94). It lives in a module without a command line, as confirmed with the user (D-fit-smaller-models.102).

| Business rule | Module that holds it | Reached through | Its Scenarios are tested by calling |
| --- | --- | --- | --- |
| A plan that keeps a business rule in an Interface file, or proves a rule outside its module, is refused, unless its row names a Decision of the user (CORE-01, CORE-02, CORE-03) | `skills/spec-driven/scripts/separation.py` | `skills/spec-driven/scripts/phase_start.py`: the start of Tasks and Execute (CORE-04), and the Interface file lines of its block (CTX-09) | `skills/spec-driven/scripts/separation.py` |

Everything else of this round is periphery: facts that `phase_start.py` prints, one error of the spec parser, and text in the Pieces and agent files.

### Modules

#### Core module: `skills/spec-driven/scripts/separation.py`

It imports only the standard library's `os` and `re`, and `is_test_path` from `scenarios_lib.py`.

- `INTERFACE_LIBRARIES: tuple[str, ...]` - the list of D-fit-smaller-models.95.
- `source_files(root: str, paths: list[str]) -> list[str]` - the source files under `paths` (files or folders), test files left out, as paths relative to `root`.
- `interface_libraries(root: str, path: str) -> list[str]` - the libraries of the list that the file imports, in the order found; empty for a file that imports none or that cannot be read.
- `refusals(root: str, feature: str) -> list[str]` - one sentence for each row of the plan's table of business rules that the workflow refuses (D-fit-smaller-models.105); empty when the plan has no such table or every row is accepted.

#### Peripheral modules

- `skills/spec-driven/scripts/phase_start.py`: `interface_lines(root: str, paths: list[str]) -> list[str]` - one `- Interface file (...)` line per Interface file under the paths, or one line that says none was found. `phase_block` adds them for `specify` and `design` when paths are given.
- `skills/spec-driven/scripts/phase_start.py`: `waiting_lines(root: str, paths: list[str], limit: int = 30) -> list[str]` - one `- Waiting point: ` line per line of the source files that awaits, subscribes, sets a timer or starts a background task; past `limit`, one line that says how many more are not shown; with none, one line that says so (D-fit-smaller-models.106).
- `skills/spec-driven/scripts/phase_start.py`: `phase_block` raises `Stop` for `tasks` and `execute` when `separation.refusals` returns anything, with the message `fix the design first, with the user.` followed by the refusals; the word `boundaries` in place of a phase prints the Waiting points and the Interface file lines; `--paths` takes `action="extend"`.
- `skills/spec-driven/scripts/phase_start.py`: `nearest_tests(root: str, where: list[str], limit: int = 3, words: Iterable[str] = ()) -> list[str]` - also ranks by the words of the Task; `TASK_RULES` gains the sentence on state (STATE-01) and the commit lines of CONV-01.
- `skills/spec-driven/scripts/scenarios_lib.py`: `parse_spec` reports a `**Proof**:` line that names a Scenario ID as a problem (PROOF-01).
- `tests/skill_layout.py`: the total becomes 24,000; the fixture of a Piece above its limit holds 1,201 words.

### The traces of this round

- **The glossary pass**: one row per glossary line, never a group; the cell of "This request" starts with `keeps`, `changes` or `undecided`, and `keeps` stands alone.
- **The risk list**, in the record's Context:

  ```markdown
  **Risks**

  - Concurrency and ordering: [who or what triggers it, and what goes wrong] → Q[n]
  - Failure and partial failure: settled by D-[slug].[n]
  - Auth boundaries and rate limits: no case
  ```

- **The Meanwhile pass**, under `### Spec writing` in the record: `| Waiting point | Can the action overlap it? | What the user sees when it finishes afterwards | Scenario or question |`.
- **The Core table**: four columns, business rules only; a row may name the Decision of the user that lets it through.
- **The lines of the block**: `- Interface file (a business rule never lives in one, and keeping one there is never offered as an option): <path> (<libraries>)`, `- Interface files: none found in the paths`, `- Waiting point: <path>:<line> <text>`, `- Waiting points: none found in the paths`, `- Waiting points: <n> more not shown`.
- **The commit body**: `Searched: <command> -> <result>` for a search run in that Task, `Reuse: <the design's reuse row>` otherwise.
- **The `Lens checks` table** of a reviewer's report: `| Lens | What I compared | Result |`, one row per Lens.
- **The Verifier's Scenario table**: `| Scenario | Spec-defined outcome (Then) | How the test makes the When happen | file:line + assertion | Result |`.

### Pieces and agent files

Each file is taken from `exp/quality-loop` as it stands (D-fit-smaller-models.103); the last column says what the Decisions made since still change. Words are the prototype's.

| File | What the loop changed | Words | Still to change |
| --- | --- | ---: | --- |
| `skills/grilling/SKILL.md` | the glossary pass with its three words; no question the request answers or about the code's shape | 1,200 | - |
| `skills/grilling/triggers/escapes.md` | new Trigger file | 176 | - |
| `skills/domain-modeling/SKILL.md`, `pieces/grilling-record.md` | the step after every answer; the `Glossary` line; the Answer line holds only what the user picked | 625 and 1,157 | - |
| `skills/spec-driven/SKILL.md` | one sentence on the glossary lines | 1,005 | - |
| `skills/spec-driven/pieces/specify-1-start.md` | the written risk list, the risk of stale copies, `settled by`; the scope reasoning | 1,200 | - |
| `skills/spec-driven/pieces/specify-2-write.md` | a rule's criterion apart from its wire contract; the owner of a term | 824 | - |
| `skills/spec-driven/pieces/specify-3-scenarios.md` | new Piece: the Scenario rules, the seven kinds, the `boundaries` command and the Meanwhile pass, the Scenario after a failure | 941 | - |
| `skills/spec-driven/pieces/specify-4-gate.md` | renamed; lists the edge-case Scenarios | 416 | - |
| `skills/spec-driven/pieces/design-1-core.md` | the separation, the four-column table, Interface files, errors, state, the contract question | 1,125 | the user's way past the stop (D-fit-smaller-models.94) |
| `skills/spec-driven/pieces/design-2-write.md` | the table in the template | 1,006 | - |
| `skills/spec-driven/pieces/tasks-1-plan.md` | the table for a feature without a design; pin before you move | 1,040 | the user's way past the stop |
| `skills/spec-driven/pieces/execute-2-task.md` | read first; `Searched:` or `Reuse:`; the reworded Given | 1,057 | - |
| `skills/spec-driven/pieces/execute-3-verify.md` | the Test-rule hits in the PASS message | 769 | - |
| `skills/spec-driven/pieces/review-1-dispositions.md` | a Scenario added while applying Findings | 1,096 | - |
| `skills/spec-driven/pieces/review-rules.md`, `report-format.md` | one check per Lens; the `Lens checks` table | 1,192 and 1,157 | the Findings of SR2 on the two reviewer bullets (SR2-F2) |
| `skills/tdd/SKILL.md` | the test rules of D-fit-smaller-models.75 and one bad and one good test | 1,200 | - |
| `agents/verifier.md` | the search of the test files, the When column, production code only tests use | 1,393 | - |

The Pieces and agent files together hold 22,982 words in the prototype, under the limit of 24,000.

### Components and connectors

| Connector touching the core | Kinds of coupling | Direction | Abstraction |
| --- | --- | --- | --- |
| `phase_start.py` → `separation.py` | development (an import), semantic (three function names) | the periphery depends on the core | none |
| `separation.py` → the plan's table in `design.md` or `tasks.md` | semantic (the header `| Business rule |` and the order of the columns) | the core reads the plan's format; a plan without the table is not checked, so plans written before this change pass (KEEP-02) | none |
| `separation.py` → the Grilling Records | semantic (the heading `### D-<slug>.<n> ·` and its `Decided by` line) | the core reads the record's format; a Decision it cannot find lets nothing through | none |
| `design-1-core.md`, `tasks-1-plan.md` → the Interface file lines and the stop | semantic (the line's name, the stop's message) | the Pieces depend on the script's output | none |
| `specify-3-scenarios.md`, `review-rules.md` → the Waiting point lines | semantic (the line's name) | the Pieces depend on the script's output | none |

The stop's message follows its contract exactly: a line that starts with `STOP: fix the design first, with the user.` and exit code 1 (CORE-04). The table is read leniently where it costs no code: extra columns and extra text in a cell are ignored.

### Allocation

- **Tests.** `tests/test_separation.py` imports `separation` after putting the scripts' folder on the path, and proves CORE-01 to CORE-03 by calling `refusals` on fixture repositories; the tests of CORE-04, CTX-09, CTX-10 and CTX-11 stay in `tests/test_phase_start.py` and run the command; PROOF-01 goes into `tests/test_validate_spec.py`. The prototype's tests for these carry placeholder IDs and run the command; each is taken over under its Scenario's ID and text.
- **The run after the build** (D-fit-smaller-models.66) is set up as the loop's runs were: a throwaway home with the skills installed from this branch, a fresh clone of `personal_assistant` outside the home tree, opencode with GLM 5.3 Flash, the question tool denied (D-fit-smaller-models.101). Its request has not been used by any run. Its report is `docs/research/small-model-quality-loop/after-the-build.md`.
- **The loop's reports** come from the prototype branch into `docs/research/small-model-quality-loop/`.

### Reuse

| Planned module or component | Searched | Nearest existing equivalent | Decision | Why |
| --- | --- | --- | --- | --- |
| `separation.py`: `refusals`, `interface_libraries` | `graph_queries.py symbols --match interface,separation,refusal,refuse,waiting,boundaries,overlap`; `rg -n "Business rule\|Waiting point\|Interface file" skills/spec-driven/scripts` | none on this branch (the graph found only `_overlaps`); `core_problems` and `interface_libs` of `phase_start.py` on `exp/quality-loop` | New, taken from the prototype | nothing checks a plan's table |
| `source_files` | the same search; `rg -n "def is_test_path" skills/spec-driven/scripts` | `scenarios_lib.py:79` `is_test_path` | New, reusing it | it already tells a test path from a source path; the prototype's own pattern for test paths is dropped |
| Reading a Decision's `Decided by` | `rg -n "def read_record\|def own_decisions\|Decided by" skills/spec-driven/scripts/phase_start.py` | `phase_start.py:158` `read_record`, `:223` `own_decisions` | New, a few lines | both live in `phase_start.py`, which the core does not import |
| `waiting_lines`, `interface_lines` | the first search | none; `waiting_lines` and `interface_lines` on `exp/quality-loop` | New, taken from the prototype | - |
| The Proof-line problem | `rg -n "PROOF_RE" skills/spec-driven/scripts` | `scenarios_lib.py:37` `PROOF_RE` and the problems of `parse_spec` | Extend | one more problem of the same parser |
| The Pieces and agent files | `git diff --stat fix/simplify-skill-for-smaller-agents exp/quality-loop -- skills agents` | the same files on `exp/quality-loop` | Reuse | D-fit-smaller-models.103 |

### Tech Decisions of this round

| Decision | See |
| --- | --- |
| A script stops a phase on a plan that breaks the separation, and only a Decision of the user lets it through | D-fit-smaller-models.94 |
| The libraries that mark an Interface file are a list inside the script | D-fit-smaller-models.95 |
| A detail of a Given that cannot be built is reworded without a stop | D-fit-smaller-models.96 |
| Nine rulings of the stand-in are the user's rules | D-fit-smaller-models.97 |
| A Task pins what it moves before it moves it | D-fit-smaller-models.98 |
| The spec gate rejects a Proof line that names Scenarios | D-fit-smaller-models.99 |
| The phase-start script prints Interface files and Waiting points, and keeps every path | D-fit-smaller-models.100 |
| A trial's setup denies opencode's question tool | D-fit-smaller-models.101 |
| The rule that refuses a plan lives in a module without a command line | D-fit-smaller-models.102 |
| The prototype is ported Task by Task | D-fit-smaller-models.103 |
| The tests of the rule import its module | D-fit-smaller-models.104 |
| Which table is checked, and how a row names the user's Decision | D-fit-smaller-models.105 |
| What counts as a Waiting point | D-fit-smaller-models.106 |
| The risk check is written into the Grilling Record | D-prevent-overengineering.5 |
| The limits: 1,200 words per Piece, 24,000 in all | D-fit-smaller-models.79 |

## Contradictions to settle

RULE-03 and RULE-04 are verified against this list. It holds every contradiction the per-file audit rated high confidence, 61 claims merged into 46 rows where two reports describe the same conflict. The winning side follows D-fit-smaller-models.30 and .48, or the Decision named. The cited lines are those of the files before the rewrite; the full evidence is in `docs/research/skill-audit/per-file/`.

**The workflow's files**

| # | The conflict | What wins |
| --- | --- | --- |
| C1 | `agents/spec-reviewer.md` L93 tests for a foreign plan on the context's first line; `prep_review.py` prints the `Plan:` line fifth | The script: "when the context has a `Plan: … · foreign` line" |
| C2 | `agents/spec-reviewer.md` L86 takes native or legacy from the context; the context does not say | The spec's `**Grilling Record**:` line decides (D-grill-in-spec-driven.43) |
| C3 | `finding-format.md` L6-L59: its Spec Review example marks Functional Correctness assessed and cites code, Sonar and Scenario evidence | `agents/spec-reviewer.md`: the example shows `not assessable (nothing built yet)`, plan locations, and only the graph and the structural checks as evidence |
| C4 | `domain-modeling/SKILL.md` L49-L63 tells the agent what to ask; `grilling/SKILL.md` L22 owns asking | `grilling` (D-prevent-overengineering.37) |
| C5 | `grilling/SKILL.md` L63 says to stop asking after "decide the rest"; `specify.md` L103 still asks the scope | Specify: grilling excepts a question the calling skill still owes (D-prevent-overengineering.19) |
| C6 | `SKILL.md` L61-L64 gives four spec depths and requirement IDs from Large up; the script requires an ID at every scope | The script, and two scopes with one template (D-fit-smaller-models.21) |
| C7 | `coding-principles.md` L62 sets writing rules for specs and records in a file Specify never loads | One home, in `SKILL.md`, which every phase reads |
| C8 | `context-limits.md` L23 contradicts its own table | The file is deleted (D-fit-smaller-models.14) |
| C9 | `decisions.md` L57 and `review.md` L88 say only the user changes a Decision; `design.md` L132 lets Design change an agent-made one | D-fit-smaller-models.22 |
| C10 | `decisions.md` L53 says only Specify resumes a draft record | The record format: any session resumes its own draft |
| C11 | `SKILL.md` L64 requires research at Complex; `design.md` L36 calls it optional | A Trigger file, opened when the design depends on unverified technology (D-fit-smaller-models.21, .32) |
| C12 | `implement.md` L153 demands the test count never drops; L95-L96 demand removing certain tests | The removal rules; the count box is deleted (D-fit-smaller-models.14) |
| C13 | `lessons.md` against `validate.md`, `sub-agents.md` and `lessons.py`: who writes Lessons, which signals count, what the script checks | Moot: the layer is deleted (D-fit-smaller-models.25) |
| C14 | `memory.md` L75 commits or stashes in-progress work at a pause; a Task is one commit after its gate | The gate rule: in-progress work stays uncommitted and is listed in the handoff |
| C15 | `review.md` L39 commits every review report; a `--no-spec` report is written inside `.git/` | The script: a `--no-spec` report is not committed |
| C16 | `specify.md` L224 and L242 skip the closure gate at Small, and its Small template lacks sections other rules use; `SKILL.md` runs `validate_spec.py` at every scope | One template and the same gate for both scopes (D-fit-smaller-models.21) |
| C17 | `specify.md` L503-L513: the template's Unchanged Behavior criterion has no traceability row, so a copied spec fails the script | Moot: no traceability table (D-fit-smaller-models.42), and the section is one line in the template (D-fit-smaller-models.35) |
| C18 | `standards.md` L116 and `implement.md` L95 let a touched test be rewritten without a Scenario; the script fails it | The script: claim it or drop it |
| C19 | `standards.md` L31 calls a smell a judgment call; `implement.md` L207 and `validate.md` L146 make it pass or fail | The glossary: a judgment call. Both pass-or-fail tables are gone (D-fit-smaller-models.24) |
| C20 | `sub-agents.md` L101 runs the Scenario script before the evidence table; `validate.md` L55 after it | The script needs the table: the table is written first |
| C21 | `sub-agents.md` L110 and `validate.md` L229 give two formats for the same chat summary | One format, counting Scenarios |
| C22 | `sub-agents.md` L28-L29: the batching examples do not follow the rule at L22 | The rule; the examples are dropped |
| C23 | `tasks.md` L451 and L55 against `validate_tasks.py` and against itself: a hand check stricter than the script, and three sections where two exist | Moot: the diagram and the hand checks are gone (D-fit-smaller-models.14, .42) |
| C24 | `tasks.md` L38-L43 limits a Task to one file; L119 and L149 give it a code file and a test file | D-fit-smaller-models.38 |
| C25 | `tickets.md` L39 plans Tasks that cannot pass their gate; every Task passes its gate before its commit | The gate rule |
| C26 | `tickets.md` L43 says the script reads every Ticket field | The script: the reason is dropped |
| C27 | `validate.md` L214 says the gate rejects a hollow report; `validate_state.py` does not read the verdict | The script changes (D-fit-smaller-models.10) |
| C28 | `validate.md` L148 and L184-L191 tell the Verifier to fix failures and write fix tasks; `sub-agents.md` L106 says it reports only | The Verifier writes only its report (D-fit-smaller-models.33); failed items go to the user (D-fit-smaller-models.23) |
| C29 | `validate.md` L389 maps tests to criteria; `standards.md` L52 maps them to Scenarios | Scenarios; the tip is deleted |
| C30 | `validate.md` L66 says a duplicate row fails for any Scenario; the script checks only `inspect` Scenarios | The script: the text says "for an `inspect` Scenario" |
| C31 | `spec-review/SKILL.md` L14 sends a `STOP:` reply into the Dispositions step | A reply that starts with `STOP:` is shown and the skill stops, as `code-review` already says |
| C32 | `tdd/SKILL.md` L12 applies every section on every cycle; L14-L16 apply once per Task | Once per Task |
| C33 | `tdd/tests.md` L34 uses another name for an Implementation-Coupled Test | The glossary's term |

**The six neighboring skills**

| # | The conflict | What wins |
| --- | --- | --- |
| C34 | `codebase-design/SKILL.md` L32-L52 measures depth by the amount of implementation; L62 and L107 reject that measure | Depth as leverage; the diagrams are deleted |
| C35 | `diagnosing-bugs/SKILL.md` L84, L118, L142-L146: the repro "becomes the regression test" and is left uncommitted, which stops the Spec Review | D-fit-smaller-models.26 |
| C36 | `improve-codebase-architecture/HTML-REPORT.md` L53 and L122 use a word L113 bans | The rule; the examples are fixed |
| C37 | `prototype/UI.md` L75 fixes a top-level path that `prototype/SKILL.md` L21 forbids inventing | `SKILL.md`; the path is deleted |
| C38 | `setup-spec-driven/SKILL.md` L49-L51 asks the user for the docs layout; `CONTEXT-FORMAT.md` infers it from `CONTEXT-MAP.md` | The inference; the question is dropped |
| C39 | `setup-spec-driven/issue-tracker-github.md` L8 and L22 give two read commands, and the first returns no title or body in a piped shell | What the tool does: one command, `gh issue view <number> --json number,title,body,labels,comments` |

**The four unrelated skills**

| # | The conflict | What wins |
| --- | --- | --- |
| C40 | `caveman/README.md` L19 and L47 allow abbreviations and arrows that `caveman/SKILL.md` L46 bans | `SKILL.md`, the text the hooks load |
| C41 | `caveman/README.md` L52 links a file that is not in this repository | The link points at the upstream repository or is deleted |
| C42 | `caveman/SKILL.md` L19: the general Rules are written for the full level but load at every level, so lite is told to drop and to keep articles | The level rows; the Rules keep only what holds at every level |
| C43 | `caveman/SKILL.md` L29 forbids what its wenyan rows ask for | The wenyan rows; L29 excepts them |
| C44 | `caveman/SKILL.md` L38, L53-L54, L61-L62, L86: its examples break its rules on abbreviations and verb forms | The rules; the examples are fixed |
| C45 | `escrita-natural/README.md` L37-L43 describes an install that the root `README.md` and `install.sh` do differently | The root `README.md`; the section is deleted |
| C46 | `escrita-natural/SKILL.md` L35 puts technical documentation in a register that L40 and L143 rule out for it | L40 and L143; the row is renamed |

## Tech Decisions

Links only. The full text of each Decision lives in the Grilling Record.

| Decision | See |
| --- | --- |
| The Core lives in folders: `pieces/`, `triggers/`, and two scripts | [D-fit-smaller-models.41](../../decisions/fit-smaller-models.md#d-fit-smaller-models41--the-core-lives-in-folders-pieces-triggers-and-two-scripts) |
| The plan templates drop three hand-kept copies | [D-fit-smaller-models.42](../../decisions/fit-smaller-models.md#d-fit-smaller-models42--the-plan-templates-drop-three-hand-kept-copies) |
| The fact-finding functions live in `phase_start.py` | [D-fit-smaller-models.43](../../decisions/fit-smaller-models.md#d-fit-smaller-models43--the-fact-finding-functions-live-in-phase_startpy) |
| A file's kind follows from its path, and the layout checks are test support | [D-fit-smaller-models.44](../../decisions/fit-smaller-models.md#d-fit-smaller-models44--a-files-kind-follows-from-its-path-and-the-layout-checks-are-test-support) |
| What the phase-start block holds | [D-fit-smaller-models.45](../../decisions/fit-smaller-models.md#d-fit-smaller-models45--what-the-phase-start-block-holds) |
| The validators check what a plan has, with no version flag | [D-fit-smaller-models.46](../../decisions/fit-smaller-models.md#d-fit-smaller-models46--the-validators-check-what-a-plan-has-with-no-version-flag) |
| omp gets the three agents with a two-line header | [D-fit-smaller-models.47](../../decisions/fit-smaller-models.md#d-fit-smaller-models47--omp-gets-the-three-agents-with-a-two-line-header) |
| A rule wins over its own example | [D-fit-smaller-models.48](../../decisions/fit-smaller-models.md#d-fit-smaller-models48--a-rule-wins-over-its-own-example) |
| `tdd` stays the home of the test loop | [D-fit-smaller-models.49](../../decisions/fit-smaller-models.md#d-fit-smaller-models49--tdd-stays-the-home-of-the-test-loop) |
| The trial runs opencode on a private server with redirected folders | [D-fit-smaller-models.50](../../decisions/fit-smaller-models.md#d-fit-smaller-models50--the-trial-runs-opencode-on-a-private-server-with-redirected-folders) |
| The scripts carry out the read rule, and its text is a Trigger file | [D-fit-smaller-models.51](../../decisions/fit-smaller-models.md#d-fit-smaller-models51--the-scripts-carry-out-the-read-rule-and-its-text-is-a-trigger-file) |
| The Trigger files | [D-fit-smaller-models.52](../../decisions/fit-smaller-models.md#d-fit-smaller-models52--the-trigger-files) |
| The Verifier injects three faults, or five on a feature the user names critical | [D-fit-smaller-models.53](../../decisions/fit-smaller-models.md#d-fit-smaller-models53--the-verifier-injects-three-faults-or-five-on-a-feature-the-user-names-critical) |
| `coding-principles.md` is deleted, and the rules kept from it have named homes | [D-fit-smaller-models.54](../../decisions/fit-smaller-models.md#d-fit-smaller-models54--coding-principlesmd-is-deleted-and-the-rules-kept-from-it-have-named-homes) |
| Task order is checked against the Scenarios | [D-fit-smaller-models.55](../../decisions/fit-smaller-models.md#d-fit-smaller-models55--task-order-is-checked-against-the-scenarios) |
| What counts as changed outside every Task | [D-fit-smaller-models.56](../../decisions/fit-smaller-models.md#d-fit-smaller-models56--what-counts-as-changed-outside-every-task) |
| An earlier Decision this design changed: other answers live in the record, not in a spec table | [D-grill-in-spec-driven.3](../../decisions/grill-in-spec-driven.md#d-grill-in-spec-driven3--no-per-feature-contextmd) |
| An earlier Decision this design changed: what `validate_spec.py` requires | [D-grill-in-spec-driven.34](../../decisions/grill-in-spec-driven.md#d-grill-in-spec-driven34--validator-changes) |
| An earlier Decision this design changed: the home of the read rule | [D-grill-in-spec-driven.41](../../decisions/grill-in-spec-driven.md#d-grill-in-spec-driven41--one-home-for-the-read-rule-and-discovery) |
| An earlier Decision the review changed: the read rule no longer starts with discovery | [D-grill-in-spec-driven.17](../../decisions/grill-in-spec-driven.md#d-grill-in-spec-driven17--one-read-rule-for-every-consumer) |
| An earlier Decision the review changed: where discovery runs | [D-grill-in-spec-driven.19](../../decisions/grill-in-spec-driven.md#d-grill-in-spec-driven19--discovery-runs-every-time-and-is-not-stored) |
| An earlier Decision the review changed: where Design reads the simplicity rules | [D-prevent-overengineering.28](../../decisions/prevent-overengineering.md#d-prevent-overengineering28--coding-principles-are-loaded-at-design) |
