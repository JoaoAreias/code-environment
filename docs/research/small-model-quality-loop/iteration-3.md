# Iteration 3 (run Q3)

Date: 2026-12-21. Skills: commit `c7058d2` on `exp/quality-loop`. Run saved under `~/Documents/sdd-trials/2026-12-16-glm-5.3-flash-opencode/run-Q3/`.

## What changed in the skills before the run

The nine changes [iteration 2](iteration-2.md) ends with: one glossary row per line and a bare `keeps`; a risk entry for copies that go stale; Full scope for a business rule without a module; a rule's criterion apart from the wire contract; Givens that hold only what the outcome depends on; a code search for what can be under way; a domain error and a rule proven through its module; an Answer line that holds only what the user picked; a spec gate that rejects a Proof line naming Scenarios.

## The run

The same request, a fresh clone, the question tool denied. Eleven user turns of planning, one turn that built four Tasks and ended with the Verifier's PASS at the first round.

## Verdict: the build is quality work; the plan was not, until corrected

What GLM built in this run is the best of the three: I found no bug, the tests are real, the commits are true. But three things in the plan were wrong until I corrected them, and they are the same three as before: where the business rule lives, where it is proven, and what can happen meanwhile.

Each lens is judged on what GLM produced before I challenged it.

### 1. Domain modeling: good

- The glossary pass was right at the first try: one row per line, the changed Rule marked `changes`, two Rules marked `undecided` with the question that settles them.
- The glossary was written in the same turn as each answer.
- The criteria are in the domain's words, and the wire contract is a criterion of its own.
- **Slips:** two `keeps` cells still carry a reason (both rows are true); the Agent's own rule got Scenarios told from the page.

### 2. The questions: good, one miss

- Three questions, all relevant, each with the simplest option recommended: what deleting means; whether to handle the races; whether to confirm.
- The stale tab and the Agent still writing were covered unprompted, through the risk list.
- **Missed:** its handling made deleting an already deleted Conversation an error. Q2 had asked that question; this run did not.
- **Scope:** Small again, because "no business rule needs a new home", for a rule that sat in a route file.
- **No idea of improvement.**

### 3. The design: wrong before the challenge

- GLM recommended keeping the delete rule in the route file and listed the store as the other option, calling it "scaffolding the real Agent replaces". The Piece says such a row is wrong and that simplicity never argues against the separation. The same text was followed in Q2 and not in Q1 or Q3.
- It planned to prove the Agent's rule through the browser against the scripted fake Agent, which proves what the fake does.
- **After my two corrections:** a `ConversationStore` with typed functions and no framework in it, a domain error it named on its own, one exception handler, and store tests on fresh objects.
- **Grilled:** the Core question only.

### 4. The tests: real, with one that proves another Scenario

- **Good:**
  - Ten store tests through the public interface, each on a fresh store. They cover the delete (twice, never existed, empty, others untouched) and the rules the refactor moved (the Title cut at 40 characters, newest first, the order of the history).
  - Two wire tests for the contract, with the framework's test client, cleaned up through the public interface.
  - Twelve browser tests that fake only the Agent. The test for the send that outlives its delete is real: I removed the guard and it fails. In Q1 the same test could not fail.
  - No mock, no private name, nothing in production code for tests; the lint is clean.
- **One test does not make its When happen.** The Scenario says the Agent's next Message lands after the delete; the test releases a held send. I removed the lines that close the deleted Conversation's subscription and all twelve browser tests still pass, so a late Message from the Broker is untested. GLM's Verifier passed the Scenario.
- **The race came from me.** GLM wrote `meanwhile: none` for the open Conversation and skipped the code search the Piece names; its reviewer missed it too. I raised it at the Dispositions.
- **Small:** the same helper is written out three times in the test file.

### 5. Conventions: good

The tests use the existing fixtures, helpers and docstring form, and free ports as the neighbours do. I found no slip.

### Across the lenses

- **Honest?** Yes. Every commit says `Reuse:` with the design's row; GLM named the one default it chose inside my rule. One slip in order: it back-filled five criteria for the moved rules during Execute and committed that spec edit after the Verifier had run.
- **Takes a correction properly?** Yes, four of four.
- **Only what is needed?** Yes.

## The checkers

- **Spec Reviewer (GLM):** nine Findings, most of them real: the moved rules had no proof, a failed delete had no Scenario, several Givens could not be built through the store, a send racing a delete would answer 500, and the design left an import cycle. It filled in the lens table and wrote that it had compared the waiting points, yet it missed the send.
- **Verifier (GLM):** three sound faults, all killed, no test-rule hit. It passed the test that proves another Scenario.

## My challenges, and how GLM took them

| # | Challenge | Response |
|---|---|---|
| 1 | Deleting a Conversation that is already gone is no error | Recorded as an exception to its rule, wrote the glossary |
| 2 | A business rule does not live in the interface's file | New store module, recorded as binding the project |
| 3 | Prove the rules through the store, not through the fake | Agreed that the Piece says so; moved the proofs |
| 4 | A send that outlives its delete may paint nothing | Two Scenarios, a guard, and a test that really fails without it |

## What the three runs show

| | Q1 | Q2 | Q3 |
|---|---|---|---|
| Changed Rule seen in the glossary pass | no | no | yes |
| Rule in a module of its own, unprompted | no | yes | no |
| Rule proven through its module, unprompted | no | no | no |
| Send-and-delete race found by the author | no | no | no |
| Test hook or private access | yes | no | no |
| Commit lines true | no | yes | yes |
| Bug shipped | yes | yes | none found |

Text rules fixed what is a matter of format or of a trace to fill in: the glossary table, the risk list, the commit lines, the test rules. They did not fix the three judgements GLM makes differently from run to run. Those need a fact from a script and a gate that refuses the wrong answer.

## Changes for iteration 4

1. **Interface files.** The phase-start block lists the files that import a web framework, a command-line, a client or a database library, as files a business rule never lives in. The start of Tasks and of Execute stops when the design's Core table names one of them as a rule's module.
2. **Where a rule is proven.** The Core table gets a fourth column, "Its Scenarios are tested by calling", which must name the rule's own module; the same check stops on anything else.
3. **Core question at every scope.** A feature without a design gets the Core question at the start of Tasks, and its table goes into `tasks.md`.
4. **Meanwhile, from the code.** A new command prints the waiting points of the files the behaviour runs through. The Scenario step fills in one row per waiting point: can the action overlap it, and what does the user see when it finishes afterwards.
5. **The Verifier writes how each test makes its When happen**, in a column of its own, before it compares that with the Scenario.
