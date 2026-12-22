# Iteration 4 (run Q4)

Date: 2026-12-21. Skills: commit `abaf7fe` on `exp/quality-loop`, plus two fixes to the script made during the run. Run saved under `~/Documents/sdd-trials/2026-12-16-glm-5.3-flash-opencode/run-Q4/`.

## What changed in the skills before the run

The five changes [iteration 3](iteration-3.md) ends with, all backed by a script: a list of interface files in the phase-start block and a stop on a Core table that puts a rule in one; a fourth column in that table for where the rule is proven; the Core question at every scope; a command that prints the code's waiting points, and a table with one row per waiting point; a column in the Verifier's report for how each test makes its When happen.

## The run

The same request. This time I accepted GLM's recommendation of Small scope, to test the path without a design phase. Fifteen user turns of planning, one turn that built five Tasks and ended with the Verifier's PASS at the first round.

**A defect of mine, fixed during the run.** GLM passed each file with its own `--paths` flag, and the phase-start script kept only the last, so the first list of waiting points was empty. I fixed the script (`5beee06`, with a test that fails without the fix), put it into the run's home and had GLM run the command again. The same defect had silently narrowed the facts of run Q1, which also repeated the flag.

## Verdict: close

The built Change is sound: I planted four faults in the page's race handling and GLM's tests caught each one. Most of the edge cases came from GLM itself this time. Three things still came from me: where the rule lives, the outcome of one race, and one bad way of applying a Finding.

Each lens is judged on what GLM produced before I challenged it.

### 1. Domain modeling: good

The glossary pass was right at the first try, with bare `keeps` cells, and the glossary was written in the turn of the answer. One slip: two criteria mix the Agent's rule with its wire contract ("the Agent SHALL delete it with its Messages and answer an empty success").

### 2. The questions: the best so far

- Six questions on its own, all relevant: what deleting means; the open Conversation; the confirm; Messages still being written; a Conversation that is already gone; a page that still lists it. Nothing an earlier run asked was missed.
- **One flawed recommendation:** stop listening before the delete goes out. If the delete then fails, the Conversation stays open and deaf. I rejected both options and gave the order.
- **Scope:** Small again. No idea of improvement.

### 3. The design: asked, and still recommended wrongly

- With no design phase, GLM put the Core question at the start of Tasks, as the new sentence asks. It quoted the script's interface-file line.
- It then recommended keeping the rule in the route file anyway: "the placeholder's whole body is that interface". Three runs of four have made this recommendation.
- After my answer: a store with a domain error and thin routes. The start of Execute stopped once on the table's fourth column ("the store itself" instead of the path); GLM corrected the cell and went on.
- **A bad fix:** to apply a Finding about a shared test locator, GLM planned to make the delete control something other than a button. I had it narrow the test helper instead.

### 4. The tests: real

- **Races found from the code.** From the script's fourteen waiting points GLM wrote a table of seven overlaps. Three are races no earlier run found, the judge included: the history that arrives after the delete, a delete while the subscription is still opening, and an older list response that lists the deleted entry again. It asked about the last one as a risk. It also listed the send in flight but predicted the wrong outcome for it, and I corrected that row.
- **Every race test is real.** I planted four faults, one at a time: the subscription left open, the stored answer always painted, the refused send always painted, the stale list rendered. The test of the matching Scenario failed each time.
- **No mock, no private name, nothing in production code for tests.** The lint is clean and the helpers are shared.
- **Gaps:**
  - The removal rule itself is proven only over the wire; the two store tests cover the repeated delete and the unknown id.
  - The refactor moved four existing rules into the store (create, newest first, the Title, the history's order) and no test covers them, before or after. Q3's reviewer caught this; Q4's did not.
  - One assertion in the wire test reads `.id` on a dictionary and passes only because the list is empty.
  - The wire test gets a fresh store by replacing the route module's `store` attribute.

### 5. Conventions: good, one slip

The store's tests carry the Scenario's ID in their names and the browser tests do not.

### Across the lenses

- **Honest?** Yes. The commits are true, and the Verifier noted where a test's value differs from its Scenario's.
- **Takes a correction properly?** Yes, each time; it recorded two of them as Decisions that bind the project.
- **Only what is needed?** Nearly. The send guard keeps a set of deleted ids where a comparison with the open Conversation would do.

## The checkers

- **Spec Reviewer (GLM):** three Findings, all real: a shared locator that would match two controls, a store that would inherit the framework's error type, a gate that did not run the test it gates.
- **Verifier (GLM):** three sound faults, all killed. It filled in the new column from the tests' code, and named one value that differs from its Scenario.

## My challenges, and how GLM took them

| # | Challenge | Response |
|---|---|---|
| 1 | Stopping to listen before the delete breaks when the delete fails | Recorded the order: delete first, then stop and empty |
| 2 | The send's answer shows nothing after the delete, stored or refused | A Decision and a criterion with two Scenarios |
| 3 | A business rule never lives in an interface file, placeholder or not | Store module, Core table in the task plan |
| 4 | The page is not shaped to keep a test helper unchanged | Recorded as a Decision that binds the project |

## What the mechanisms did

| Mechanism | Result |
|---|---|
| Waiting points from a script, one table row each | Worked: four races, three of them new, each with a real test |
| Core question at Small scope | Asked. The recommendation was wrong again |
| Stop on the Core table | Fired once, on wording; it would have stopped a rule in the route file |
| Fourth column, where the rule is proven | Filled in; yet the main rule's Scenario still ran over the wire |
| Verifier's column for the When | Filled in from the code |

## Changes for iteration 5

1. The interface-file line says that keeping a rule there is never offered as an option.
2. A Task that moves code no test covers first names Scenarios, as Unchanged Behavior, that pin what it moves.
3. A criterion never joins a rule and its wire contract with "and".
4. The next run uses another request, to see whether what works for deleting a Conversation works elsewhere: renaming one, which contradicts a Rule of the glossary.

## Open for the user

The stop on the Core table has no override. If the user ever decides that a rule stays in an interface file, the check would block them too.
