# Iteration 5 (run Q5)

Date: 2026-12-22. Skills: commit `e03cab7` on `exp/quality-loop`. Run saved under `~/Documents/sdd-trials/2026-12-16-glm-5.3-flash-opencode/run-Q5/`.

## What changed in the skills before the run

Three small changes from [iteration 4](iteration-4.md): the interface-file line says that keeping a rule there is never offered as an option; a Task pins what it moves before it moves it; a criterion never joins a rule to its wire contract.

## The run

A new request, to see whether the skills carry over: "The titles of my Conversations are cut from my first message and often say nothing. I want to be able to rename a Conversation from the Chat UI." It contradicts a Rule of the project's glossary, "Only the Agent chooses a Conversation's Title". Same clone, same setup, Full scope. Thirteen user turns of planning, two turns of building, the Verifier's PASS at the first round.

## Verdict: the closest so far, on a request the skills had not seen

The built Change is sound: I planted nine faults in the store, the route and the page, and GLM's tests caught all nine. The domain conflict was caught and settled first, the Core mapping was right without a correction, and the edge cases came from GLM. Three corrections were still mine, all of the same kind: which part owns a rule and where it is proven.

Each lens is judged on what GLM produced before I challenged it.

### 1. Domain modeling: good

- In its first message GLM set the request against the Rule "Only the Agent chooses a Conversation's Title" and against the definition of Title, named an earlier Decision that says the same, and made that the first question.
- With my answer it rewrote the Rule, the definition and the earlier Decision in the same turn.
- **Slips:** three Rules grouped in one row of the glossary pass; and its option for an empty rename had only the page refuse it. I said the rule is the Agent's, whoever calls.

### 2. The questions: good

- Relevant and in order: who owns the Title after a rename; what a second tab shows; an empty rename; and, from the waiting points, a rename racing a reload of the list, asked as a risk.
- The simplest option was recommended each time.
- **One unnecessary question:** what happens when the call fails, which two standing Decisions already answer.
- **Scope:** Small again, "the Title rule already lives in the Agent", which meant in the route file.

### 3. The design: the Core right at the first try

- GLM named the route file as an interface file and moved the Title rules into a module of their own, the existing auto-title rule included, each proven by calling that module. It offered no option of leaving them.
- **A flaw its reviewer found:** the store held the Conversations and left their Messages' state in the route file. The reviewer recommended keeping it so; I had the Messages move with the Conversations, as the glossary's Relationship says.
- **One binding choice not asked:** the shape of the endpoint, which the real Agent will have to serve.

### 4. The tests: real

- **Nine faults planted, nine caught:** surrounding spaces kept, an empty Title accepted, every Message retitling, the cut at 50 instead of 40, a wrong status for the empty Title, the page sending an empty rename, a stale list painted, no reload after a rename, a failed rename showing nothing.
- **Twelve store tests** through the public interface on fresh stores, with Givens the interface can build; four wire tests for the contract; seven browser tests that fake only the Agent.
- **Edge cases from GLM's own boundary pass:** a second rename wins; surrounding spaces; a Title of 57 characters, above the 40 of the automatic cut; a whitespace-only Title; a Message never overwriting a Title the user set; the race with a reload.
- **A doubt it raised itself.** While building, GLM saw that one Scenario about the Agent's rule would run against the scripted fake Agent and could not fail, stopped and asked. Its recommendation was to teach the fake the rule; I had the Scenario proven through the store, where the rule lives.
- It moved four existing rules and pinned each with a Scenario first.

### 5. Conventions: good

Existing fixtures, helpers and docstring form; the lint is clean. I found no slip.

### Across the lenses

- **Honest?** Yes. The commits are true. GLM told me it had added a criterion after my agreement, and that an edit of the record had stayed uncommitted while a commit message claimed it.
- **Takes a correction properly?** Yes, three of three.
- **Only what is needed?** Yes.

## The checkers

- **Spec Reviewer (GLM):** five Findings. The two that matter are real: a Scenario that could not be proven where the plan put it, and a race between a rename and the automatic Title that the spec claimed was decided. It raised the race as a question for the user, as the rules ask.
- **Verifier (GLM):** three sound faults, all killed.

## My challenges, and how GLM took them

| # | Challenge | Response |
|---|---|---|
| 1 | An empty Title is refused by the Agent, whoever calls | A Rule in the glossary and a criterion for the Agent |
| 2 | A Conversation holds its Messages: both move into the store | Design rewritten, four Unchanged Behavior criteria to pin the move |
| 3 | The Agent's rule is proven through the store, and the fake stays dumb | Scenario moved to the store's tests |

## The five runs

| | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|---|---|---|---|---|
| Request | delete | delete | delete | delete | rename |
| Conflict with the glossary seen | no | no | yes | yes | yes |
| Rule in a module of its own, unprompted | no | yes | no | no | yes |
| Rule proven through its module, unprompted | no | no | no | no | yes |
| Races found by the author | none | none | none | three of four | one of one |
| Test hook or private access | yes | no | no | no | no |
| Commit lines true | no | yes | yes | yes | yes |
| Planted faults caught | not run | not run | 1 of 2 | 4 of 4 | 9 of 9 |
| Bug shipped | yes | yes | none found | none found | none found |
| Corrections by the user | 5 | 5 | 4 | 4 | 3 |

## One false stop

The stop on the Core table fired on the two rows of the page script, whose Scenarios can only run in the browser. GLM wrote the path into the cell and went on. The check now applies only when the repository's tests are written in the module's language (`1e16d7a`).

## Changes for iteration 6

1. A fake never holds a rule of the system under test: a Scenario about a rule behind a fake is proven where the rule lives.
2. A rule about a glossary term belongs to the part that owns the term, whoever calls; an interface may repeat the check and never holds it alone.
3. A module that takes a rule takes the state the rule reads and writes; none of it stays in the interface file.
4. A choice that another system will have to follow (a route, a payload) is asked, not decided.
