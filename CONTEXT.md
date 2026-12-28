# Spec-Driven Workflow

How a feature goes from request to accepted code: what gets specified, what gets reviewed before and after building, against what, and what each review produces.

## Language

**Change**:
The set of code differences under review, taken between a fixed base and the current head. OpenSpec uses "change" for a planning folder, which here is a Foreign plan.
_Avoid_: PR, patch, diff

**Spec**:
The written statement of what a Change was meant to do: requirements with acceptance criteria and Scenarios, its Decisions, and any recorded design and task plan, as produced by spec-driven development.
_Avoid_: issue, ticket, task, requirements doc

**Ticket**:
A slice of a Spec's planned work sized to about one day, demoable on its own, published to the issue tracker so the product team can follow it. It is made of Tasks and names the Tickets that block it.
_Avoid_: issue, story, epic

**Task**:
An atomic unit of planned work inside exactly one Ticket, finished by exactly one commit. Every Spec has Tasks, whatever its scope.
_Avoid_: step, subtask, todo

**Finding**:
One problem a reviewer raises about a Spec or a Change, with its evidence, stated fully enough that anyone can assess it later without the reviewer.
_Avoid_: issue, comment, gap

**Disposition**:
The human's recorded decision on one Finding: accept (the plan or code changes) or reject (with a reason). A Finding still being grilled has no Disposition yet.
_Avoid_: resolution, status, triage

**Spec Review**:
One assessment of a Spec by the Spec Reviewer, started by a human, producing Findings.
_Avoid_: plan review, spec validation

**Change Review**:
One assessment of a Change by the Change Reviewer, started by a human, producing Findings.
_Avoid_: code review (alone), PR review

**Re-verification round**:
The Verifier's next check of a Change after a failed verification, once the Ticket that fixes its failed items is built. It starts from the failed report and checks only the fixes: each failed item, the Scenarios the fix Tasks name, the Tasks and the gates. It plants no new fault, and every row of the report it does not check stays as it was.
_Avoid_: re-run, second verification, retry

**Execution Approval**:
The human's explicit go-ahead to execute planned work. For a new Spec it comes only after a Spec Review whose Findings all have Dispositions; for fixes, only after the Findings they address have Dispositions. Agreeing to a Spec, design or task plan along the way is provisional and never authorizes building, and neither does accepting a Finding.
_Avoid_: spec approval, sign-off

**Decision**:
A choice made while planning, with its reason and the alternatives given up. It binds either one feature or the whole project and lives in the Grilling Record of the session that made it. When it changes, its text is rewritten in place with a line saying when and why; git keeps the old text.
_Avoid_: ADR, architecture decision record, AD

**Grilling Record**:
The complete written account of one grilling session: the context, every question asked with its options and answer, the Decisions it produced and their consequences. A feature's Grilling Record also collects that feature's later Design and review Decisions, so one file holds its current decisions and how they were reached; the Spec links to it.
_Avoid_: ADR, decision record, session notes

**Native plan**:
A plan written by spec-driven under the current rules: its Spec links its Grilling Record. Every structural check applies.
_Avoid_: new plan, current plan

**Legacy plan**:
A plan written by spec-driven under older rules: its Spec has no Grilling Record link. It is still read and reviewed; the newer structural checks only warn.
_Avoid_: old spec, outdated plan

**Foreign plan**:
A plan written outside spec-driven, such as a teammate's PRD, a design doc or another tool's spec folder. It is read and reviewed but never validated or edited; building from it starts with a native Spec that links to it.
_Avoid_: external spec, third-party plan

**Claim**:
A statement, made by whoever produced or checked a Change, that something about it is true: a task is done, a requirement is verified, tests pass, a decision was taken for a reason.
_Avoid_: report, summary

## Standards

**Repo Standard**:
A rule a codebase documents about how its code must be written. It always overrides the Smell Baseline.
_Avoid_: guideline, convention, style guide

**Smell Baseline**:
A fixed set of design smells checked in every codebase, each one a judgment call rather than a violation, suppressed where a Repo Standard endorses the pattern.
_Avoid_: lint rules, code smells (alone)

## Simplicity

**Need**:
What justifies adding anything to a plan or a Change: something the user stated, or something an existing Acceptance Criterion, Repo Standard or active Decision already requires. "More rigorous", "more robust", "best practice", "future-proof" and "reusable later" are never the agent's justification; when the user says one of them, the concrete case they mean is the need.
_Avoid_: requirement (alone), nice-to-have, best practice

**Core**:
The part of a feature that answers its purpose, named in the domain's terms. Every feature has one; when the feature touches the business's core domain, the Core usually lies there. It gets typed public interfaces, explicit connectors and a deliberate dependency direction.
_Avoid_: domain layer, business logic (alone), main module

**Periphery**:
Every part of a feature outside its Core: I/O, glue, adapters, CRUD. It depends on the Core, never the reverse, and gets the simplest structure that works.
_Avoid_: infrastructure, utils, support code

**Business rule**:
What an Acceptance Criterion says must be true of the domain's terms, whoever calls and however the call arrives. It is not the wire contract that carries it: a status code or the shape of a payload that another system depends on is a contract, stated apart.
_Avoid_: business logic (alone), validation, domain logic

**Interface file**:
A source file that holds the code a business rule is reached through: it imports a web framework, a command-line library, a client library or a database library. A business rule does not live in one.
_Avoid_: adapter file, route file, controller

## Duplication

**Redundant Feature**:
A capability a Spec asks for that the codebase already provides.
_Avoid_: duplicate feature, existing feature

**Semantic Duplicate**:
Code in a Change that re-implements behavior existing code already provides, under different names or text.
_Avoid_: logic duplication, reinvented wheel

**Textual Duplicate**:
Code in a Change that is a copy or near-copy, token for token, of other code.
_Avoid_: copy-paste, clone

## Tests

**Acceptance Criterion**:
One rule in a Spec stating what the system shall do, written so it has a single reading and a precise expected outcome.
_Avoid_: requirement (alone), AC rule

**Scenario**:
One concrete Given/When/Then example of an Acceptance Criterion, identified within its Spec. Scenarios, not tests, are the contract a Change must honor.
_Avoid_: test case, example, user story

**Edge case**:
A case at a boundary of an Acceptance Criterion where the behaviour could break: nothing, one or many; a limit; a kind of the thing; text as people type it; the same action repeated or out of order; what things look like afterwards; and what else is under way meanwhile. Each Edge case the criteria decide gets a Scenario.
_Avoid_: corner case, negative test

**Waiting point**:
A place where code waits for something else to finish, so that another action can overlap it. The Edge cases of the kind "meanwhile" are found from them.
_Avoid_: race, async point

**Proof type**:
How a Scenario is proven: `test`, by a Behavior Test, or `inspect`, by the Verifier reading the final files and recording its evidence. `inspect` is for changes a test cannot exercise, such as prompts, infrastructure code or configuration. `retired` marks a Scenario a later feature withdrew: it keeps its text and needs no proof.
_Avoid_: UAT, manual test, test layer

**Behavior Test**:
A test that proves exactly one Scenario through the code's public interface, and survives any refactor that keeps that Scenario true.
_Avoid_: good test, real test

**Unclaimed Test**:
A test that proves no Scenario. It carries no protection: it may be rewritten or removed when the code changes.
_Avoid_: orphan test, extra test

**Implementation-Coupled Test**:
A test that asserts how the code works (internal calls, private state, structure) instead of what it achieves, so it breaks on refactors that change no behavior.
_Avoid_: unit test (as a pejorative), brittle test, mock test

**Grandfathered Test**:
A test written before Scenarios existed that no Change has yet modified or broken. It keeps its protection until a Change touches it; then it must be claimed by a back-filled Scenario or treated as an Unclaimed Test. A touched one that breaks the test rule is removed instead, never claimed.
_Avoid_: legacy test, old test

**Legacy Path**:
An older implementation kept alive beside its replacement only because some test still exercises it.
_Avoid_: dead code, old version, compat layer

**Collaborator**:
An object the project or a third party provides, with behaviour of its own, such as a repository, a gateway, an HTTP client or other core functionality. It is passed in as a typed dependency, and a test fakes it when it lies outside the behaviour the Scenario names.
_Avoid_: dependency (alone), helper

**Runtime facility**:
Part of the language itself, such as the clock, sleeping, randomness or environment variables. Code reads it directly, never as a parameter, and a test mocks it with the test framework.
_Avoid_: test hook, injected clock

## Roles

**Verifier**:
The independent checker that confirms a Change honors its Spec's Scenarios and that its tests would catch regressions.
_Avoid_: validator, tester

**Spec Reviewer**:
The independent judge that assesses a Spec, with its design and plan, once planning ends and before anything is built: whether it asks for a Redundant Feature, whether the request itself is sound, and what production risk it carries.
_Avoid_: spec validator, planner

**Change Reviewer**:
The independent judge that runs after the Verifier and assesses a Change the way a staff engineer would: judgment, production risk, design fit, and whether the Claims about it hold.
_Avoid_: reviewer (alone), code-review skill, critic, auditor

## Skill layout

**Outcome**:
One of the eleven results the workflow exists to produce: no bugs, low coupling, a Change that respects the design, reuse of libraries, frameworks and existing code, useful tests, simplicity, honesty about what was done, true edge cases, minimal change, a Change that is what the user asked for, and a readable trail. A part of the skills is essential only when it contributes to one.
_Avoid_: goal, rubric, quality attribute

**Lens**:
One of the five views by which a model's work is judged: how it models the domain, the questions it asks, the design, the tests, and whether it follows the repository's conventions. A Lens is judged on what the model produced before anyone corrected it.
_Avoid_: rubric, dimension, score

**Main path**:
The skill text an agent reads on a normal run of the workflow, from the first grill question to the Change Review, with nothing unusual happening.
_Avoid_: core flow, happy path, default path

**Piece**:
One file of the Main path, holding the instructions for one moment of use, such as writing the Spec or working one Task. It ends by naming the next Piece and never points sideways to another file.
_Avoid_: reference, chunk, module, step file

**Trigger file**:
A skill file outside the Main path, opened only when its named trigger occurs, such as "publish tickets" or a teammate's plan as input.
_Avoid_: extension, appendix, optional reference

## Relationships

- A **Spec** has many **Tickets**; a **Ticket** has many **Tasks**, and each **Task** belongs to exactly one **Ticket** and is finished by exactly one commit.
- A feature has exactly one **Core**; every other part of it is **Periphery**, and the **Periphery** depends on the **Core**, never the reverse.
- Each `test` **Scenario** is proven by exactly one **Behavior Test**, and each **Behavior Test** proves exactly one **Scenario**: the Scenarios set how many tests exist.

## Rules

- Nothing is added to a **Spec** or a **Change** without a **Need**.
- Business rules are kept apart from the communication infrastructure they are reached through, such as HTTP, a command line, a database client or a broker, with a clear boundary between the modules. This holds in the **Core** and in the **Periphery** alike, and it is part of keeping the code simple.
- A test fakes only what lies outside its **Scenario**'s behaviour, never the behaviour itself. A fake holds no business rule: it answers what the test tells it to.
- A business rule is proven by a **Behavior Test** that calls the module that holds it; the code it is reached through gets a test only for what another system depends on.
- A rule or a fact about a term of the domain belongs to the part that owns the term, whoever calls.
- A **Scenario** changes only in the **Spec** that owns it: a later feature rewrites it there or retires it, and a retired **Scenario** keeps its text.
- After a failed verification, nothing is fixed until the user has decided each failed item: fix the **Change**, or change the **Spec**.
- Skill text stays in the **Main path** only when it contributes to an **Outcome**; what does not moves to a **Trigger file**, and is deleted only by a **Decision**.
- Work goes Specify, Design (for a Full feature, or a Small change with an architectural choice), Tasks, **Spec Review**, **Execution Approval**, Execute, **Verifier**, **Change Review**, in that order; nothing is built before **Execution Approval**.
