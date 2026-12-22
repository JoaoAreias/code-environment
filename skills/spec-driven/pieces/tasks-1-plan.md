# Tasks 1: Plan the Work

Tasks runs at every scope. Every spec gets a `tasks.md`, because the user reviews the work through it and `/spec-review` stops without it.

## 1. Read the plan so far

You ran `python3 {{SPEC_DRIVEN_DIR}}/scripts/phase_start.py tasks <feature>`. On a `STOP:` line, show it to the user and stop. Read `spec.md`, the Grilling Record it links, and `design.md` when the feature has one. Every `Binding Decision:` line and legacy decision that sets a rule for the code is a Repo Standard each Task respects. An `Unreadable Grilling Record:` line sends you to [the read rule](../triggers/decisions.md).

## 2. Tickets first, then Tasks

- A **Ticket** is a slice of the spec's work sized to about one day, a vertical path through every layer it needs, demoable on its own. A Ticket that needs more than about ten Tasks is too big.
- A **Task** is an atomic unit of work inside exactly one Ticket, finished by exactly one commit.

Slice the spec into Tickets before you write a Task; never group a flat task list afterwards. A Small feature gets one Ticket, `K1`, that lists every Task. When the work needs more than one Ticket, or the user says "publish tickets", open [tickets](../triggers/tickets.md). Each Ticket's `Blocked by` names only Tickets listed before it, and the Tickets together cover every criterion and Scenario.

Then cut each Ticket into Tasks, numbered `T1`, `T2`, ... across the file, and add each Task's ID to its Ticket's `**Tasks**` field as you write it. A Task that seems to belong to two Tickets is two Tasks, or the Tickets are sliced wrong.

**Ask, then pin, before you move.** At the start of Tasks, list the rules that a Task would move and that no test covers, and put them to the user as one question. The ones the user confirms become Scenarios under `## Unchanged Behavior`, proven through the module they move to.

**One deliverable per Task.** "Decline an expired card in PaymentService" is a Task; "implement user management" is not. A Task's `Where` names one code file, and its test file when it has one. A business rule goes into the module that holds it, apart from the interface it is reached through: the Task that builds a rule names that module, never a route or an adapter, and a feature without a design first puts the Core question to the user as one table (`| Business rule | Module that holds it | Reached through | Its Scenarios are tested by calling |`, where the module is never an Interface file and the last column names the same module), writes it under `## Core` at the top of `tasks.md` (or one line there that says the change holds no business rule), and creates that module when there is none.

**Scenarios and tests.** A Task claims only the Scenarios its own change delivers, from its Ticket's `Covers`, and names them in `**Scenarios**`. Its `**Tests**` field follows those Scenarios, never the code layer it touches:

- It names a `test` Scenario: the test type the coverage matrix gives that Scenario's layer, the highest one when there are several. The Task writes one test per `test` Scenario in the same Task; tests are never a separate Task, and "tested in another Task" is never a reason for `Tests: none`.
- Every Scenario it names is `inspect`: `inspect`. It writes no test; the Verifier proves them after the last Task.
- It names no Scenario: `none`.

**When the feature changes an earlier spec**, open [changes to earlier specs](../triggers/earlier-specs.md): it needs one Task per earlier spec.

**Tools.** Name an MCP or a skill in a Task's `**Tools**` field only when the Task needs one; leave the field out otherwise.

## 3. Check the order against the Scenarios

Tasks run in the order they are listed. For every Scenario, read each of its steps, the Given, the When and every Then, and check that the behavior the step needs is built by the Task that names the Scenario or by an earlier Task. Example: a delete Task's Scenario ends with "Then a search for the order returns nothing", and the search is built by a later Task. The Scenario cannot pass at its Task's gate.

When a later Task builds what a step needs, fix the plan before you present it: move that Task before the one that names the Scenario, or merge it into it. When moving is wrong, ask the user whether the step should move to a Scenario of the later Task; that is a change to the spec.

## 4. The Test Coverage Matrix

Start from the Repo Standards in the spec's `## Standards` section, then look for testing standards: agent rule files, contributor guides, coverage thresholds in the test runner's configuration. When they exist, the matrix follows them.

- **The repository has tests.** Sample five to ten test files for the layers, locations, framework and style. Read the commands from the project's own manifests, test configuration and CI workflows (`package.json`, `Makefile`, `pyproject.toml`, `Cargo.toml`, `.github/workflows/`, and so on), including the lint and format command. Never invent a command or assume an ecosystem.
- **The repository has no tests.** Ask the user which test types the project uses and which commands run them.

One row per code layer: the required test type, the proof type, where the tests live, and the command. The proof type is `test` (a Behavior Test proves each Scenario of the layer), `inspect` (no test can exercise the layer: prose, infrastructure code, configuration; never chosen for a layer a test could exercise) or `none` (the layer has no Scenario). The matrix sets no number of tests: every `test` Scenario gets one test, and no test exists without a Scenario.

## 5. The Gate Check Commands

| Gate Level | When to Use |
| --- | --- |
| Quick | after a Task with unit tests only |
| Full | after a Task with integration or e2e tests |
| Build | after a Task with no test (`Tests: none` or only `inspect` Scenarios), and after each Ticket |

The Build gate runs the build, the linter and every test; Execute runs it again after the last Task of each Ticket. The gate of every Task that names a `test` Scenario, Quick or Full, also runs `python3 {{SPEC_DRIVEN_DIR}}/scripts/validate_scenarios.py <feature> --only <the Task's test Scenario IDs> --since HEAD`.

Next: [`tasks-2-write.md`](tasks-2-write.md)
