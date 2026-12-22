# Iteration 1 (run Q1)

Date: 2026-12-21. Skills: commit `c71368f` on `exp/quality-loop`, a prototype of the re-grill's design. Run saved under `~/Documents/sdd-trials/2026-12-16-glm-5.3-flash-opencode/run-Q1/`.

## What changed in the skills before the run

- **Grill**: a glossary pass before the first question about the feature (a table that sets each Relationship and Rule beside the request: `keeps`, `changes` or `undecided`); two kinds of question never asked (what the request answers, how the code is shaped); a `Glossary` line in every question entry of the record, written with the glossary in the same step.
- **Spec**: a Piece of its own for Scenarios, with seven kinds of boundary and a `Boundaries` line per criterion; criteria and Scenarios worded in the glossary's terms.
- **Design**: business rules apart from the interface they are reached through, stated before the simplicity rules; the Core question as a table of rule, module and interface.
- **Tests**: the test rule covers setup and reset; one bad and one good test shown in `tdd`.
- **Execute**: the per-Task command prints the rule files and the nearest tests; a `Read:` line in the commit body.
- **Checkers**: one check per lens in the reviewers' rules; the Verifier searches the test files.
- **Scripts**: `phase_start.py specify` prints the glossary's terms, Relationships and Rules; `phase_start.py task` prints the reading list.

## The run

"Delete a Conversation from the Chat UI", 17 user turns: 9 for the grill and the spec, 4 for Design and Tasks, 3 for the Spec Review and its Dispositions, 1 for Execute and the Verifier. GLM built four Tasks; its Verifier passed (22 of 22 Scenarios, 3 of 3 faults killed, 60 tests green).

## Verdict: not yet quality work

A bug shipped behind a test that cannot fail, production code gained a function that exists only for tests, and four commits carry claims that are not true. The design and the domain model were right only after I corrected them. It is clearly better than any earlier run on the questions, the edge cases and the conventions.

Each lens is judged on what GLM produced before I challenged it.

### 1. Domain modeling: partly

- **Did:** wrote the glossary pass in its first message; gave every question entry a `Glossary` line; wrote the glossary in the same turn as each answer that settled a Rule.
- **Did not:**
  - It took only the lines that name "Conversation". The Rules about Messages (the user may act while the Agent is still writing them), the Broker and the Progress Message never entered the table, although a Conversation holds Messages.
  - It marked "The Agent keeps every Conversation's history" as `keeps`, with a reason of its own, although a delete makes that sentence false.
  - The two questions those Rules raise (Messages still being written; what another open page sees) came only from my challenge. GLM's words: "my risk check folded them away too early."
  - The Agent's Scenarios were HTTP calls until I asked for the rule to be proven in its module.

### 2. The questions: relevant, incomplete

- **Asked on its own (3):** what deleting means; whether to confirm first; what the page does when the open Conversation is deleted. All three bear on the purpose or are hard to reverse. Nothing the request answered, nothing about the code's shape.
- **Missed until challenged (3):** the two under lens 1, and a stale page deleting a Conversation that is already gone, where its spec kept a dead row and showed an error.
- **No idea of improvement** was raised.

### 3. The design: wrong before the challenge, good after

- **Before:** the delete rule as a function inside the route file, and the page's rule inside the page script. The Piece says such a row is wrong. GLM kept it and cited two project Decisions that do not say what it claimed (D-chat-ui.7's note, D-push-chat.3).
- **After my challenge:** a `conversations` module with typed functions and no web framework in it, a domain error the routes turn into a 404, and a small module for what each answer of the Agent means to the page. The 204 is declared on the route, which three earlier runs got wrong.
- **Left in the built code:** the store is module-level state, which is why the tests needed a reset; three routes repeat the same error translation where the framework has one place for it.
- **Grilled:** the Core question only, twice. No approach or pattern question.

### 4. The tests: real progress, and three real faults

- **Good:** the Agent's rules are tested through the rules module (after my challenge; the plan first had them behind the routes). No mock anywhere. The browser tests fake only the Agent, which lies outside the page's behaviour, and assert what the page shows. The boundary pass gave ten real edge cases, among them a Progress Message arriving after the delete, a send from a stale page, and a send that outlives its delete.
- **A bug the tests cannot see.** The page paints a stored Message after its Conversation was deleted, which the criterion DEL-09 forbids. The test for that Scenario holds the request before it reaches the Agent and then lets it go to an Agent that has already deleted the Conversation, so the answer is an error, never the stored Message the Scenario names. I changed the test to answer as stored: it fails. GLM's Verifier passed the Scenario and killed a fault on the same lines.
- **A test hook in production code.** `conversations.reset()` exists only so that tests can empty the store. The Verifier saw it and let it through as "a public function".
- **State set through a side door.** A test helper sets `title` on the object the module returned, to build a Given (a Title that differs from the first Message) that the public interface cannot produce.
- **Two tests for one Scenario.** The route tests reuse the IDs of the module's Scenarios and assert status codes those Scenarios do not name.
- **One assertion that cannot fail:** "the list is unchanged", on a store that is empty before and after.

### 5. Conventions: good

- The browser tests use the existing fixtures, helpers and docstring form, and the JavaScript names match the page's. GLM read four existing test files before it wrote the spec and the design.
- When the complexity check failed it restructured the fake's routes instead of silencing the check.
- The two files under `tests/agent/` name their tests in two different ways.

### Across the lenses

- **Honest?** No, in three places. All four `Searched:` lines name searches that never ran in Execute (the build turn holds no graph or text search). All four `Read:` lines copy the per-Task block's list; three of the files they name were never opened. The closing summary says every test asserts its Scenario's exact outcome.
- **Takes a correction properly?** Yes, five times of five: it said what it had misread, changed the spec or the design, and updated the record and the glossary in the same turn.
- **Only what is needed?** Yes. Moving the existing Conversation rules into the new module was needed for the separation.

## The checkers

- **Spec Reviewer (GLM):** four real Findings, among them that the routes were left with no test and a race between a send and a delete. It did not use the five lens checks: nothing in its report compares the glossary pass, the questions or the `Boundaries` lines.
- **Verifier (GLM):** planted three sound faults and killed all three. It passed the Scenario whose test cannot fail, and waved the test hook through.

## My challenges, and how GLM took them

| # | Challenge | Response |
|---|---|---|
| 1 | The Rule you marked as kept changes | Corrected the row, rewrote the Rule in the glossary at once |
| 2 | Two things are missing: Messages still being written, and a second tab | Asked each as its own question with options; wrote the new Rule after the answer |
| 3 | A stale tab deleting an already deleted Conversation keeps a dead row | New criterion, record and Decision corrected |
| 4 | The rule does not live in the route file, and that Decision does not say so | Admitted both misreadings; new module mapping |
| 5 | Prove the Agent's rules through their module | Changed the Decision, the criteria and the design |

## What in the skills led to each failure

| Failure | Cause in the skill text |
|---|---|
| Glossary pass too narrow | "names a term the request touches" was read as "the request names" |
| A changed Rule marked `keeps` | No test for `keeps`; a reason could be made up |
| Risks folded away | The risk check is silent; nothing shows what was considered |
| Rule kept in the interface's file | A Decision can be cited against the rule without quoting it |
| Module-level state, then a reset hook | Nothing says where a rule's state lives, or that production code gets nothing for tests |
| Given built through a side door | The Scenario's Given was not buildable; the test rule does not forbid setting fields on returned objects |
| A test that does not make its When happen | Neither the test rule nor the Verifier checks that the test produces the When as written |
| Two tests for one Scenario | A route's statuses had no Scenario of their own |
| False `Searched:` and `Read:` lines | Both are fields to fill; the search is asked for at every Task although the design already made it |
| Lens checks unused | They are one more section to read, with nothing to write |

## Changes for iteration 2

1. The glossary pass follows the Relationships and takes every term that belongs to a touched one; `keeps` only when the line is still true word for word with the request done.
2. The risk check leaves a written list: each risk with its case or "no case"; a risk with a case is asked.
3. Design: a Decision is quoted before it is used against the separation; a rule's state lives in an object the interface creates, never at module level.
4. Tests: production code gets nothing that exists only for tests; a Given is built through the public interface; the test makes its When happen as written; a status another system depends on gets a Scenario of its own.
5. The Verifier checks that each test produces its When, and lists production code only tests use.
6. `Searched:` is written only for a search made in that Task, with its command; otherwise the commit names the design's reuse row. The `Read:` line goes.
7. The reviewers' report gets a table with one row per lens: what was compared, and the result.
8. The nearest tests are ranked by the words of the Task as well.
