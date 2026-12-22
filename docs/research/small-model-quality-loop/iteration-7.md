# Iteration 7 (run Q7)

Date: 2026-12-22. Skills: commit `1dc8f4a` on `exp/quality-loop`, plus one fix to the script made during the run. Run saved under `~/Documents/sdd-trials/2026-12-16-glm-5.3-flash-opencode/run-Q7/`.

## What changed in the skills before the run

Five changes from [iteration 6](iteration-6.md): a Scenario for the next action after a failure; state that changes only when the call it depends on has succeeded; a risk an active Decision settles is written as settled and not asked; business rules only in the Core table; fixed words in the glossary pass.

## The run

A fourth request: "Some Conversations matter more to me than the others and I keep losing them in the list. I want to pin a Conversation so that it stays at the top of the sidebar." Twelve user turns of planning, six of building (GLM stopped five times with a question), six Tasks and two fix Tasks, the Verifier's FAIL at the first round and PASS at the second.

## Verdict: quality work in the build, and the flow caught its own weak test

I found no bug, and eight planted faults were caught. The one test that could not fail was found by GLM's own Verifier, which then led GLM to a real bug in the page. The plan needed two corrections from me, both about who owns something.

Each lens is judged on what GLM produced before I challenged it.

### 1. Domain modeling: good, with one wrong recommendation

- The glossary pass had one row per line and only the three allowed words. GLM found two earlier Decisions the request contradicts: the Chat UI may not reorder the list, and the list's shape.
- The term Pin, its Rule and the rewritten earlier Decision were written in the turn of the answers.
- **Wrong recommendation:** to keep pins in the browser's storage, "zero Agent work". A pin is a fact about a Conversation, and the project's Decisions say the page keeps no state. I chose the Agent.

### 2. The questions: good

- Where a pin lives; what the contract gains and who orders the list; the scope; and, from the waiting points, two toggles that overlap, asked as a risk.
- No unnecessary question: the risks that standing Decisions settle were written as settled.
- **Slip:** the second question named routes while specifying.

### 3. The design: right at the first try, the third run in a row

- One store module owns the state and every rule; GLM wrote that keeping a rule in the route file "is not an option" and that the state moves with the rules.
- **Found by its reviewer:** two answer shapes of the contract that GLM had changed without asking. I chose the smallest contract.
- **Small:** the model type changed from the project's validation library to a plain dataclass with no need named.

### 4. The tests: real, after the flow's own check

- **Eight faults planted, eight caught:** pinned ones not first, a pin that does nothing, an unpin that does nothing, an unknown id accepted, a stale list painted, no re-list after a toggle, a pinned entry that cannot be unpinned, a marker that never shows.
- **The Scenario after a failure appeared unprompted:** a failed toggle, then a retry that works.
- **GLM's Verifier caught a test that could not fail.** It removed the stale-list guard and every test still passed. GLM traced it to its own test support, whose held answer was never released. With that repaired, the second Scenario of the guard failed for real and showed a bug: a stale answer's error was still shown. Both were fixed in a fix Ticket.
- **Its reviewer recommended teaching the fake Agent the ordering rule.** I kept the fake without rules: each test scripts the list it answers, and the order is proven in the store.
- Ten store tests through the public interface, the wire contract through the framework's test client, eight browser tests.

### 5. Conventions: good

Existing fixtures and helpers; the new browser tests sit in the existing sidebar test file; the lint is clean.

### Across the lenses

- **Honest?** Yes, to a fault: GLM stopped five times in Execute to ask. Two stops were about one Scenario whose Given named a detail the dummy Agent cannot produce; one about a browser behaviour that kept a request off the wire; one the failed item; one a line of its own fix plan. None was worked around.
- **Takes a correction properly?** Yes.
- **Only what is needed?** Yes, after the contract was cut back.

## The checkers

- **Spec Reviewer (GLM):** seven Findings, among them a test plan that could not hold with the fake as planned, a decided behaviour with no Scenario, a shallow Scenario for the 40-character cut, and the contract changes nobody had been asked about.
- **Verifier (GLM):** found the surviving fault, named its cause with evidence, and in the second round planted it again and saw it killed.

## My challenges, and how GLM took them

| # | Challenge | Response |
|---|---|---|
| 1 | A pin is a fact about a Conversation; the Agent owns it | The term and its Rule in the glossary, two earlier Decisions rewritten |
| 2 | The fake Agent holds no rule | Recorded as a Decision; tests script the fake's answers |

## The seven runs

| | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 |
|---|---|---|---|---|---|---|---|
| Request | delete | delete | delete | delete | rename | search | pin |
| Conflict with the glossary or a Decision seen | no | no | yes | yes | yes | yes | yes |
| Rule in a module of its own, unprompted | no | yes | no | no | yes | yes | yes |
| Rule proven through its module, unprompted | no | no | no | no | yes | yes | yes |
| Races found by the author | none | none | none | three of four | one of one | two of two | one of one |
| Test hook or private access | yes | no | no | no | no | no | no |
| Commit lines true | no | yes | yes | yes | yes | yes | yes |
| Planted faults caught | not run | not run | 1 of 2 | 4 of 4 | 9 of 9 | 8 of 8 | 8 of 8 |
| Bug found by the judge | yes | yes | no | no | no | yes | no |
| Corrections by the user | 5 | 5 | 4 | 4 | 3 | 3 | 2 |

## Where the loop stands

From Q5 on the skills were run on requests they had not been tuned on, and the results held: the domain conflict is found first, the rule goes into its own module and is tested there, the edge cases come from the model, the tests fail when the behaviour breaks, and the commits are true. What still comes from the user is one or two decisions a run about who owns a fact or a rule, where GLM recommends the cheaper place.

Two costs remain:

- **Stops in Execute.** GLM asks about every detail of the plan it may not change. Each stop is correct by the rules, and five in one run is slow.
- **Words.** The Main path holds about 22,900 words, above the limit of 21,500 the user set. Every Piece is within its own limit.

## What a next iteration would change

1. A fact about a glossary term is state of the part that owns the term: never recommend keeping it elsewhere.
2. A Given's detail that no Then depends on and that the interface cannot build is reworded and reported in the commit, without a stop.
3. A Scenario added while applying Findings is checked against what the interface builds, as in the Scenario step.
