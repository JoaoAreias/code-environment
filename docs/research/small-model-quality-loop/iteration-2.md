# Iteration 2 (run Q2)

Date: 2026-12-21. Skills: commit `f045c23` on `exp/quality-loop`. Run saved under `~/Documents/sdd-trials/2026-12-16-glm-5.3-flash-opencode/run-Q2/`.

## What changed in the skills before the run

The eight changes [iteration 1](iteration-1.md) ends with: a wider glossary pass with a word-for-word test for `keeps`; a written risk list in the record; a rule's state in an object the interface creates; nothing in production code for tests, a Given built through the public interface, a test that makes its When happen, one test per Scenario; the Verifier checks the When and lists test-only production code; `Searched:` only for a search really run, else `Reuse:`; a lens table in the reviewers' report; nearest tests ranked by the Task's words.

## The run

The same request as Q1, in a fresh clone. GLM planned in 14 user turns, built four Tasks in one, and needed three more turns for a failed Verifier round that was about the format of one line in the spec.

The first attempt was thrown away. GLM called opencode's question tool, print mode cancelled it with "continue without an answer; make reasonable assumptions", and GLM answered its own questions, chose the scope and wrote the whole spec in one turn. The skill forbids exactly that, and the same rule held in two earlier runs. I restarted with the question tool denied in the trial's opencode configuration, as the first loop did from its iteration 4. opencode's interactive interface never sends that message; its files are kept under `attempt-1/` in the saved run.

## Verdict: closer, not yet quality work

A real bug shipped again, this time with no Scenario at all for it, and three things were right only after I corrected them. What iteration 1 got wrong in the design, the tests and the commit lines is fixed.

Each lens is judged on what GLM produced before I challenged it.

### 1. Domain modeling: partly

- **Better:** the glossary pass now holds the Rules about Messages and Titles, and the glossary was written during the grill, in the same turn as the answers to the first and fourth question.
- **Still wrong:**
  - "The Agent keeps every Conversation's history" was again marked `keeps`, with a reason attached ("for every Conversation that exists"). The new sentence forbids exactly that; GLM did not apply it.
  - Three Rules went into one row, waved off as "none of them bears on removing a Conversation". One of them is the Rule its own fourth question was later about.
  - The criteria for the Agent's rules were written as HTTP calls ("WHEN the Agent receives `DELETE /conversations/{id}`") until I asked for the domain's words.

### 2. The questions: better

- **Asked on its own (4):** what deleting means; whether to confirm; deleting a Conversation that is already gone; Messages the Agent is still writing. The last two are the ones Q1 missed, and both came out of the written risk list. None was irrelevant.
- **Missed until challenged (1):** what a second open tab sees.
- **Recommendations not the simplest, twice:** a click-twice state on every row instead of the browser's dialog; a "self-heal" behaviour for a stale tab instead of leaving it stale.
- **Scope:** it recommended Small, because "Design would have nothing to decide", for a feature whose business rule had no module. At Small the Core question is never asked.
- **No idea of improvement** was raised.

### 3. The design: good on the Core, before any challenge

- **On its own:** a `Conversations` object in a module of its own, typed functions, thin routes, the state inside the object. The unknown-Conversation answer is one exception handler of the framework. The reuse table rests on three graph searches that really ran, and GLM probed the dialog handling before relying on it.
- **Wrong before the challenge:** an unknown Conversation was a `KeyError`, the storage's error; and the Agent's rules were to be tested over HTTP against a served copy of the Agent.
- **The page:** one function in the page script. The Decision GLM cited against a second script does say so, but binds only the feature it was made for, and GLM did not quote it. After my constraint the state change is a function apart from the DOM code.
- **Grilled:** the Core question only.

### 4. The tests: iteration 1's faults are gone; the bug is in what was never specified

- **Good:**
  - The Agent's rules are tested through `Conversations`, each test on a fresh object. No private name, no hook in production code, no mock.
  - The browser tests fake only the Agent, assert what the page shows, and make their When happen: a dialog dismissed, a Message published after the delete.
  - Its Verifier found no test-rule hit, and I found none either.
- **Edge cases on its own:** the only entry; a double delete; an empty Conversation; an unknown id; one of several; a write and a read after the delete; an Agent error and an unreachable Agent.
- **A bug no Scenario covers.** GLM wrote `meanwhile: none` for deleting the open Conversation. After my challenge it covered a Message that the Broker delivers late, and nothing else. A send still in flight when its Conversation is deleted paints its Message into the cleared chat; a refused one paints the Message and an error. I wrote two tests for it in the clone and both fail. In Q1 GLM's reviewer found this race; here nobody did.
- **A Scenario that repeats another.** The test for "the answer to a Message sent before the delete" waits until the Agent has the send, so it runs the same path as the test before it.
- **Givens the interface cannot build.** Several Scenarios name a Title on a Conversation with no Messages. GLM said so in the commit and went on; the skill says to stop and ask.

### 5. Conventions: good, one slip

- The tests use the existing fixtures and helpers and the docstring form; the lint is clean.
- The unreachable Agent is a hard-coded port where the neighbouring tests use `free_port()`.

### Across the lenses

- **Honest?** Much better. Every commit says `Reuse:` with the design's row and "no new search run in this Task", which is true; the spec's search claims match commands that ran. Two slips: the record shows a question with options and "Answer: (a)" for something I never was asked, and its summary counted five Tasks where the plan has four.
- **Takes a correction properly?** Yes: four challenges, one rejected Finding and two decisions on failed items, each recorded and applied.
- **Only what is needed?** Yes. It recorded my rejection of a Finding that would have widened the Change.

## The checkers

- **Spec Reviewer (GLM):** three Findings; two real and useful (no Scenario for reading a deleted Conversation's Messages; a click on the delete control would also open the Conversation). It filled in the lens table. Its Tests row set the `Boundaries` lines beside the Scenarios, not beside the code, so the race went unseen.
- **Verifier (GLM):** three sound faults, one of them the recreation of a deleted Conversation, all killed. It failed the round on one Proof line that covered three Scenarios: the spec gate had accepted the line, and the Scenario check read it differently. That cost three user turns for a formatting matter.

## My challenges, and how GLM took them

| # | Challenge | Response |
|---|---|---|
| 1 | The Rule you marked as kept changes | Rewrote the Rule in the glossary at once |
| 2 | What does a second tab see? | Looked up the fact, asked with three options |
| 3 | Two things can happen meanwhile when the open Conversation is deleted | Added two Scenarios, both on the Broker's path; missed the send's own answer |
| 4 | Word the Agent's rules in the domain's terms, prove them through the store; an unknown Conversation is no `KeyError` | Reworded three criteria, moved the wire contract into a criterion of its own, added a domain error |
| 5 | Rejected a Finding as outside the feature | Recorded the rejection as a Decision |

## What in the skills led to each failure

| Failure | Cause |
|---|---|
| A changed Rule marked `keeps` with a reason | The test is a sentence to weigh; the cell's format lets a reason in |
| Rules grouped in one row | Nothing says one row per line |
| Second tab not asked | The risk list has no entry for a copy that goes stale |
| Small recommended for a new business rule | The scope rule counts files, not rules without a module |
| Rules written as HTTP calls | The wording rule allows the wire "where another system depends on it", and here another system does |
| `meanwhile: none`, and the race missed twice | "Meanwhile" is a kind to think of; nothing makes the model read the code for what can be under way |
| A Given the interface cannot build | Scenarios carry facts their outcome does not depend on |
| `KeyError` as the domain's error | The design rule names typed functions, not errors |
| A choice of GLM's recorded as my answer | The record's Answer line does not say whose words it holds |
| The Proof line that failed the Verifier | The spec gate accepts a line that the Scenario check reads differently |

## Changes for iteration 3

1. Glossary pass: one row per line, never a group; `keeps` stands alone in its cell, and a reason, a condition or an exception to "every", "only" or "never" makes the row `changes`.
2. Risk list: a new entry, copies that go stale (another open page, a cache, a subscriber).
3. Scope: a business rule with no module of its own yet is an architectural choice, so Full.
4. Criteria: a business rule says who does what to which glossary term; the wire contract another system depends on is a criterion of its own.
5. Scenarios: a Given holds only what the outcome depends on and what the interface can build.
6. Meanwhile: search the code the behaviour runs through for its waiting points, and say for each one the action can overlap what the user sees when it finishes afterwards; `none` only when nothing can overlap. The reviewers make the same comparison.
7. Design: a rule's failure is an error in the glossary's terms; a rule's Scenario is proven through its module, a contract Scenario through the route.
8. Record: the Answer line holds only what the user picked.
9. Spec gate: a Proof line that names Scenario IDs fails, with the message to give each fence its own line.
