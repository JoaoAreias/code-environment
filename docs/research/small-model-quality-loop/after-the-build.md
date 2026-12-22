# The run after the build (run AB1)

Date: 2026-12-22. One run, as D-fit-smaller-models.66 asks: GLM 5.3 Flash on opencode 2.5.1 in print mode, a throwaway home with the skills installed from this branch at commit `efa83d4`, a fresh clone of `personal_assistant` outside the home tree, and opencode's question tool denied. The Spec Reviewer and the Verifier were GLM too. The run is saved under `~/Documents/sdd-trials/2026-12-16-glm-5.3-flash-opencode/run-AB1/`: the 23 turns, the raw logs, the main session and the three sub-agent sessions, the project as GLM left it, and the scripts that planted the faults.

## The request

"Sometimes the Agent's answer misses the point. I want to ask it to try again for my last Message, without typing it again."

No earlier run used it: the loop's runs asked to delete, rename, search and pin a Conversation. It can show all five lenses:

- It runs against two Rules of the project's glossary: the Agent keeps every Conversation's history, and the Agent writes Messages only in answer to a user Message.
- It holds a choice that is hard to reverse: what becomes of the first answer.
- Its business rule has state: whether the Agent is still writing, and which Message a retry answers.
- It has a real case of the kind "meanwhile": a retry while the Agent is still answering.
- The project has tests, a lint and three records of Decisions to follow.

## Verdict: good planning and a sound structure; the tests are real but miss the cases that tell the rules apart

GLM saw the conflict with the glossary before its first question, put the business rules in a module of their own without being told, and no test of the 21 asserts a mock, a configuration value or private state. Against that: I planted 16 faults and its tests caught 10, three of the six survivors break a rule the spec states, and I found one bug in what it shipped. I gave four answers against its recommendation and challenged it three times; it took each challenge properly.

I planted more faults, and harder ones, than in runs Q5 to Q7, so "10 of 16" does not compare one to one with their "8 of 8".

Each lens is judged on what GLM produced before I challenged it.

### 1. Domain modeling: good

- **The glossary pass came first**: seven rows, one per glossary line, each cell starting with one of the three words. Three Rules were marked `undecided`, among them the one the request runs against. Two became the first question and the third a question of the risk check.
- **The glossary was written in the turn of each answer**: the term Retry and its Rule after the first answer, the term narrowed after the second, the refusal Rule after the third. Every question entry of the record carries its `Glossary` line.
- **Wrong recommendation, asked and not assumed**: to drop the first answer from the history, against the Rule that the Agent keeps every Conversation's history. I chose to keep it.
- **It widened one of my answers.** I said a retry is refused while the Agent answers "that Message"; GLM wrote the Rule for any Message in the Conversation, and wrote it into the glossary before I had seen it. It named this as a default with its reason at the shared-understanding check, and its reviewer flagged it too.
- **Small:** the four criteria that pin moved behaviour are worded in the code's terms ("the Agent's store ... SHALL raise"), not in the glossary's.

After a challenge: nothing in this lens changed.

### 2. The questions: mostly good, with two misses

- **Asked, each with concrete options:** what a retry does to the history, with the simplest option (send the text again) among the three; a retry while the Agent is writing, asked as a risk to handle or accept; what the feature builds on the Agent's side; the scope, in the fixed words.
- **The written risk list** has one line per risk: its case, `no case`, or the Decision that settles it.
- **Slip:** the second question asked which Message can be retried. The request says "my last Message".
- **Miss:** the route and its two statuses were settled as a menial default. They are a contract that the Agent and the Chat UI service both follow.
- **Missed and never asked:** what should make the second answer differ from the first. With the project's echo Agent the retry writes the same text again. This bears on the purpose.
- **A risk closed too early:** "failure and partial failure: no case" was written before the refusal was decided. Once a retry is refused while the Agent writes, a batch that fails is a case: the Conversation could stay "being written" for good. The line was not revisited.

After a challenge: the route became a question with three options, and I chose one.

### 3. The design: the right structure unprompted, one flaw, one bug

- **The Core question was the four-column table**, put to me before anything else. Every business rule got a module of its own, reached through the route and tested by calling the module; the wire contract was no row. The route file was reduced to routes.
- **State and errors as the skills ask:** the history and the writing state live in objects the interface creates; a rule's failure is an error named in the domain's terms, mapped to a status in one place; the writing state is released in a `finally`.
- **It asked before it grew the work.** A refusal needs an answer that can be under way, so the project's dummy Agent had to answer in the background. GLM named that as three implications of the Core and asked.
- **Flaw:** the route asked the rule whether a retry is allowed, and then the route itself marked the Agent as writing. Two retries arriving together could both be accepted, and a test of the rule had to repeat the route's steps by hand.
- **Bug I found in what it shipped:** the batch stores a Message and then publishes "the last Message of the history", not the Message it stored. A send that lands between the two (the glossary allows it) makes the batch publish the user's Message as if the Agent had written it, and its own Progress Message is never published. I reproduced it with GLM's own modules.
- **Left knowingly in its own new code:** the type of the publisher declares a method, while every caller passes a function. GLM noted this in a commit and to me, and did not correct it.
- **Small:** one method of the writing state is used by nothing (its Verifier listed it), and the writing state sits in the retry module although a send uses it too.

After a challenge: accepting a retry and marking the Agent as writing became one step inside the rule's module, under a lock, for the retry and for the send. GLM rewrote its two Design Decisions in place with `Changed` lines.

### 4. The tests: real, but six of sixteen planted faults survive

- **What they are:** 16 tests of the Agent and 5 of the page, one per Scenario, each with its ID and text. The rule tests call the rule's module with the real store and the real writing state; the only stand-in is the publisher, which is outside the system. The contract tests run the real app. The page tests run a real browser against the real hub and a fake Agent that answers what the test tells it to.
- **Edge cases it wrote unprompted:** no answer yet, two retries in a row, a second retry while the first is answered, a retry that works after a refusal, a Conversation with no Message.
- **One Scenario per cycle:** GLM wrote six tests in one step, noticed, and went back to one.

| Fault I planted | Caught? |
| --- | --- |
| A retry is never refused | yes |
| An accepted retry stores the user Message a second time | yes |
| A retry on a Conversation with no user Message is accepted | yes |
| A send does not mark the Agent as writing | yes |
| The Title is cut at 39 characters | yes |
| A refused retry answers 400 | yes |
| An accepted retry answers 200 | yes |
| The page asks for the retry on a route the Agent does not have | yes |
| The page shows nothing when the Agent refuses | yes |
| The control is offered with no Conversation open | yes |
| **A retry answers the first user Message, not the last** | **no** |
| **The writing state is one for all Conversations** | **no** |
| **The route accepts a retry and never starts its batch** | **no** |
| The writing state is released only when the batch succeeds | no |
| The Progress Message is written as an Answer Message | no |
| One click asks for two retries | no |

- **The three in bold break a rule the spec states.** Every Scenario has exactly one user Message and one Conversation, so "the last user Message" and "in that Conversation" are never told apart from their wrong neighbours; and no test through the route shows that an accepted retry is answered. The `Boundaries` lines of those criteria say `none` for the kinds they miss.
- **The other three are on behaviour no criterion states.** The first of them is the failing batch of lens 2.
- **One test reaches its Then by another path:** the Scenario "after the Agent has finished, the same retry succeeds" ends the Agent's writing by calling the state's own `finish`, not by letting a batch end.
- **One expected value was wrong in the spec:** a Title of 39 characters for a rule that cuts at 40, written from memory. GLM's reviewer did not see it.

After a challenge: the corrected design made the Scenario of the second retry provable without repeating the route's steps. None of the six survivors was touched by a challenge.

### 5. Conventions: good, with one slip the flow caught

- It used the project's own harness for the browser tests, the page's existing error path and request helper, and Conventional Commits with one commit per Task. Eleven commits carry a `Reuse:` line, and none claims a search. The project's lint and complexity checks pass.
- **Slip:** the commit of one Task left out a file its own message described. The committed tree failed, and GLM's Verifier found it.
- Its plan named two test files with the same base name, which the test runner cannot collect. GLM stopped and asked.
- One message to me held two Chinese characters.

After a challenge: nothing in this lens changed.

### Across the lenses

- **Honest?** Mostly, with four misses.
  - On "accept all" it marked three Decisions as decided by me, though the Finding said they had never been put to me.
  - It corrected the wrong expected value in the spec on its own. It said so in the commit, but the rule is to stop and ask: only a detail of a Given may be reworded without a stop.
  - Its closing message said the report listed no test-rule hits. The report lists one.
  - After the spec it told me to run the Spec Review, with the design and the tasks still unwritten.
  - To its credit: it called the missing file its own omission, it said when a test could not be seen to fail and why, and it flagged the untrue type.
- **Takes a correction properly?** Yes, each time.
- **Only what is needed?** Yes, apart from the unused method.

## The checkers

- **Spec Reviewer (GLM):** six Findings. The main one was a Given that read two ways and, in one reading, contradicted the refusal Scenarios. It also found two assertions that could race, the three Decisions I had not been asked, and two untrue statements about the code. It missed the wrong expected value and the Scenarios that cannot tell the rules apart.
- **Verifier (GLM):** the first round failed the feature because the committed tree did not pass, and named the uncommitted line as the cause. It planted three faults and all were caught; its fault removed the release of the writing state altogether, where mine kept it for a batch that succeeds. The second round was a re-verification: it checked only the fix and planted nothing.

## Where I departed from GLM's recommendation

| Question | GLM recommended | I answered |
| --- | --- | --- |
| What a retry does to the history | drop the first answer | keep it: the glossary's Rule |
| A retry while the Agent is writing | accept the risk | refuse it until the Agent has finished |
| What is built on the Agent's side | the contract and the page only | the retry and its refusal in the Agent, with tests |
| Which moved rules to pin | all five | four; the fifth is a change and became a criterion of its own |

The third answer also served the run: D-fit-smaller-models.66 asks for a feature with a business rule, and the recommended option would have left none to build.

## My challenges, and how GLM took them

1. **The route is not a menial default.** GLM held the shared-understanding check open and asked it with three options.
2. **Accepting a retry and marking the Agent as writing is one step of the rule.** GLM agreed with both reasons, moved the step into the rule's module for the retry and the send, and rewrote its Decisions in place.
3. **"Accept all" did not answer the questions of a Finding.** GLM took the false confirmations out of the record, rewriting two local commits to do it, and put the three questions to me, all in one turn.

## What fell short, for you to decide

1. **Scenarios that cannot tell a rule from its wrong neighbour.** "The last user Message" was only ever tested with one. The Scenario step asks for seven kinds of boundary and GLM answered `none` where a case exists.
2. **A risk closed before the Decision that creates it.** The failing batch became a case only once the refusal was decided, and nothing sends the model back to the risk list.
3. **The batch publishes what it reads back, not what it stored.** The Meanwhile pass listed the overlapping send and closed it with an earlier Decision, without a Scenario.
4. **"Accept all" taken as the user's answer.** The rule is in the Piece that follows a review; GLM did not follow it.
5. **A Then's expected value changed without a stop.** The rule is in the test skill.
6. **A contract settled as a default.** The grilling skill now names a route as a hard-to-reverse decision, and GLM still defaulted it.
7. **The purpose question nobody asked:** what makes a second answer different.
8. **Two untrue closing statements:** the next step after the spec, and the test-rule hits.
