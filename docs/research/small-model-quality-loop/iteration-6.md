# Iteration 6 (run Q6)

Date: 2026-12-22. Skills: commit `b728a8b` on `exp/quality-loop`. Run saved under `~/Documents/sdd-trials/2026-12-16-glm-5.3-flash-opencode/run-Q6/`.

## What changed in the skills before the run

Four rules from [iteration 5](iteration-5.md): a fake holds no rule; a rule belongs to the part that owns its glossary term; a rule's state moves with it; a choice another system must follow is asked. One fix to the script: the stop on the Core table no longer fires on a page script that only the browser can test.

## The run

A third request: "I have many Conversations now and I cannot find the one where I talked about something. I want to search my Conversations from the Chat UI." Thirteen user turns of planning, three of building (GLM stopped twice with a question), nine Tasks, the Verifier's PASS at the first round.

## Verdict: the best planning so far, and one bug shipped

The plan needed two corrections, the fewest of any run, and neither was about where a rule lives. The tests are real: eight faults planted, eight caught. But the built page has a bug that no Scenario covers, and neither GLM, its reviewer nor its Verifier saw it.

Each lens is judged on what GLM produced before I challenged it.

### 1. Domain modeling: good

- GLM added the term Search to the glossary in the turn of the first answer, with the words to avoid, and changed the Rule that says what the Chat UI sends.
- It asked a question that comes straight from the glossary: Messages have kinds, so do Progress Messages match a Search? It recommended matching everything; I chose to leave them out, as they are not what was said.
- **Slip:** the glossary pass listed terms with free text instead of `keeps`, `changes` or `undecided`, and closed with "everything else keeps".

### 2. The questions: good

- What the Search matches, argued from the request's own words; what a click on a result does; the kinds of Message; a Search overlapping another list update, from the waiting points, asked as a risk.
- The simplest option recommended each time, with the extras kept as deferred rows.
- **One unnecessary question**, the same as in Q5: what a failed call does, which standing Decisions answer.
- **Scope:** Full recommended, for the first time, because the request adds a contract.

### 3. The design: right at the first try, and grilled

- The match rule is a pure function in a module of its own, tested by calling it; the route file is named as an interface file.
- GLM asked the endpoint's shape as a question, with three real options, and had found by reading the code that the forwarding drops query strings.
- It used the standard library for folding accents.
- **One correction:** it gave the rule a second pair of Conversation and Message types and a mapping in the route. I had it keep one type per glossary term.

### 4. The tests: real, and one gap that hides a bug

- **Eight faults planted, eight caught:** letter case, accents, Progress Messages, surrounding spaces, Titles not searched, the query string not forwarded, an older Search painting last, a failed Search showing nothing.
- Nine tests call the match rule with Givens the types can build; three wire tests pin the contract and the shapes the refactor had to keep; ten browser tests fake only the Agent.
- **Edge cases from GLM's own boundary pass:** a match in the content only; none; several; an empty Conversation; case; spaces; a blank query and a query of spaces; a reload wiping the results; an older answer arriving last. It listed "accents match literally" as a default for me to strike, and I struck it.
- **The bug.** A failed Search leaves the page in its "results are shown" state although it shows the plain list. From then on the sidebar never reloads: I failed a Search, started a new Conversation, and it never appeared. The criterion says the list stays as it was; its two Scenarios check what is shown at that moment and not that the page still works afterwards.

### 5. Conventions: good

Existing fixtures and helpers, shared test helpers, a clean lint. No slip found.

### Across the lenses

- **Honest?** Yes. Twice GLM stopped building to ask: whether to hand the Tasks to a worker, and when two test files of its plan turned out to collide. It did not work around either.
- **Takes a correction properly?** Yes.
- **Only what is needed?** Yes, after the second pair of types went.

## The checkers

- **Spec Reviewer (GLM):** four Findings, all real: a refactor resting on tests that never run the Agent, a false claim about the forwarding, a new criterion that contradicted one of an earlier feature without saying so, and test support no Task named.
- **Verifier (GLM):** three sound faults, all killed. Planting faults cannot find a state that correct-looking code leaves behind.

## My challenges, and how GLM took them

| # | Challenge | Response |
|---|---|---|
| 1 | Progress Messages do not match: they are not what was said | Changed the term in the glossary, a criterion of its own |
| 2 | Accents fold: "sao paulo" finds "São Paulo" | A Scenario, and the standard library to do it |
| 3 | One type per glossary term | Types moved to a module both sides import |

## The six runs

| | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 |
|---|---|---|---|---|---|---|
| Request | delete | delete | delete | delete | rename | search |
| Conflict with the glossary seen | no | no | yes | yes | yes | yes |
| Rule in a module of its own, unprompted | no | yes | no | no | yes | yes |
| Rule proven through its module, unprompted | no | no | no | no | yes | yes |
| Races found by the author | none | none | none | three of four | one of one | two of two |
| Test hook or private access | yes | no | no | no | no | no |
| Commit lines true | no | yes | yes | yes | yes | yes |
| Planted faults caught | not run | not run | 1 of 2 | 4 of 4 | 9 of 9 | 8 of 8 |
| Bug found by the judge | yes | yes | no | no | no | yes |
| Corrections by the user | 5 | 5 | 4 | 4 | 3 | 3 |

## What caused the bug

The page changes its state before the call that justifies the change has succeeded, and does not undo it when the call fails. Run Q4 had the same shape in a recommendation (stop listening before the delete). The boundary kind "afterwards" asks what things look like after the action; nothing asks whether the next action still works after a failure.

## Changes for iteration 7

1. Boundary "afterwards": after a failed action, a Scenario shows that the next ordinary action works as before.
2. Task rules: state changes when the call it depends on has succeeded, or is undone when it fails.
3. Risk check: a case that an active Decision already settles is written as settled, with the Decision's ID, and not asked.
4. Core table: business rules only; a wire contract is no row.
5. Glossary pass: every cell of "This request" starts with `keeps`, `changes` or `undecided`.
