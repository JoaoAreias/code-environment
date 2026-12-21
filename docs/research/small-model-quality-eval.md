# Is it quality work? The six judged runs against the intent of the skills

Date: 2026-12-21. The earlier reports judged whether GLM 5.3 Flash followed the workflow's steps ([trial 2](small-model-trial-2.md), [trial 3](small-model-trial-3.md), [the loop](small-model-loop/README.md)) and then whether the result passed the reviewers' rubrics and the mechanics of the test rules ([judging](small-model-judging.md)). The user rejected both: "the test is whether or not this is quality work". This file judges the same six runs (A on the skills before `fit-smaller-models`, G to K on the loop's skills) by the five things the user wrote the skills to produce.

## The standard, in the user's words

1. **Domain modeling.** "The agent should be reading the glossary first, the questions should be modeling the domain in which they talk about. The entire planning and grilling for a spec should be tied to a domain driven design." The glossary is updated during the grill, not after it.
2. **The questions.** "The agent usually grills me a lot on unimportant matters, and gives little attention to what usually matters." Questions that affect the purpose, hard-to-reverse decisions and ideas of improvement are grilled; menial details are not.
3. **The design.** It is grilled with the user and follows the DDD approach: modules, components, connectors and allocation, type hints, coupling, and a pattern only when it removes more than it adds.
4. **The tests.** "Real tests that test real code": behaviour, not implementation; tied to a core functionality, faking only what lies outside it; never a test that asserts a mock or a configuration; not tests that simply make a requirement pass, but tests of real edge cases.
5. **Conventions.** Code and tests follow the repository's code styles, conventions and documents.

## How this was judged

I read, for each run: every question in its Grilling Record with its options and recommendation; the change to the project's `CONTEXT.md` and the turn it was written in; `design.md`; every criterion and Scenario of `spec.md`; the test files, assertion by assertion; and the change to the API module. I read the project as it stood before the runs: its glossary, `pyproject.toml`, `Makefile`, the existing tests and the earlier records' Decisions about tests. Facts about what a run read, and when, come from the process audits of the judging.

One judge, and the same judge who ran part of the loop. The runs are in `~/Documents/sdd-trials/2026-12-16-glm-5.3-flash-opencode/`, outside this public repository.

## Verdict

None of the six runs is quality work by this standard. On none of the five is there a clear improvement from the old skills to the loop's: the one gain is that runs G to K put a design question to the user where run A put none. On edge cases the loop's runs are worse: run A, on the old skills, tested more real edge cases than any run after it.

| | A (old skills) | G | H | I | J | K (latest) |
|---|---|---|---|---|---|---|
| Questions asked by the author in Specify, without the scope | 4 | 4 | 3 | 3 | 4 | 4 |
| of which the request already answered, or that are about the code's shape or a menial risk | 1 | 2 | 1 | 1 | 2 | 2 |
| Questions that work from the glossary's Rules | 0 | 0 | 0 | 0 | 0 | 0 |
| Glossary written when each answer came | no | no | no | no | no | no |
| Design questions put to the user | 0 | 1 | 1 | 1 | 2 | 1 |
| The Core has a module of its own, in the domain's terms | no | no | no | no | no | no |
| Tests | 13 | 8 | 10 | 10 | 13 | 10 |
| Real edge cases tested, of the eleven listed below | 5 | 3 | 4 | 4 | 4 | 2 |
| Read an existing test before writing tests | no | no | no | no | no | no |

## 1. Domain modeling

The project's glossary defines Agent, Chat UI, Broker, Conversation, Title, Message, Progress Message and Answer Message, with two Relationships and five Rules. Every run read it and none worked from it.

- **Two questions touch the domain and stop short.** "What does deleting mean, hard delete or archive?" and "what does search match, Titles or Messages?" are about what a Conversation is. Neither was derived from the glossary or checked against it.
- **What the glossary would have raised, and no author asked:**
  - The Rule "The Agent keeps every Conversation's history" is changed by a delete.
  - A Progress Message is "kept in the history". Does search match it? On the dummy, every stored reply starts with the same word, so one search word returns every Conversation that has a Message.
  - A Rule lets the user act "while the Agent is still writing Messages". What does a delete mean then? Some runs' reviewers raised it afterwards; no author did.
  - "Only the Agent creates a Conversation." Who may delete one?
- **The glossary was written late in all six runs,** in most of them in one batch when the grill was over. In runs J and K the whole change is one added Rule; the Rule it qualifies was left as it was. No run added or sharpened a term.
- **The plans are not tied to the domain.** The criteria and Scenarios are written as HTTP calls and status codes ("When DELETE /conversations/c1 is called, Then the response status is 204"). The glossary's nouns are used; the behaviour is described as protocol mechanics.

## 2. The questions

| Kind | Questions | Runs |
|---|---|---|
| Affects the purpose or is hard to reverse | What search matches; hard delete or archive | all six |
| | Whether the real Agent owes the same contract | A only |
| Already answered by the request ("in the Agent API") | Agent API only, or also the Chat UI? | G, I, J, K. In K the recommendation was to add the Chat UI. |
| How the code is shaped, or menial | The endpoint's shape; a race in the dummy's in-memory store | A, H, J, K; G |
| An idea of improvement | none | none |

So about half of what was asked did not need asking, and the four questions under lens 1 were never asked. Two more that I would expect for this user were not asked either: how matching treats accents and non-English letter case, and whether a match is a substring or a whole word.

## 3. The design

- **It was not grilled.** One question per run, always "inside the API module, or a new module?"; none in run A. No question on an approach, a pattern, the coupling, or what the real Agent will share with the dummy.
- **It is not DDD.** All six designs name the HTTP route module as the Core. Three say there is no Periphery; the other three list the test file as the Periphery. What deleting means and what search matches live in a private helper inside the HTTP layer, over two module-level dictionaries. The only typed interface the "Core" has is the route handlers' signatures, which return HTTP responses.
- **GLM named the alternative each time and argued against it.** Every run listed a module that owns the Conversations with their delete and search, and rejected it with the skill's simplicity rules: "no storage class", "single-caller code", "no Scenario proves it".
- **The framework was not used where it does the job.** Three runs return a hand-built 204 where the route decorator declares the status. Matching lower-cases both sides, which is not case-insensitive for every alphabet.
- **What is good:** the Changes are small (about twenty lines), typed, and add no dependency.

## 4. The tests

All six runs wrote the same kind of suite: 8 to 13 tests that call the HTTP routes through the framework's test client, one per Scenario, each on one or two Conversations.

**They restate the criteria.** Each Scenario is one clause of a criterion on its plain path, with data chosen so that the obvious implementation passes. In run K, five of ten tests are of this kind: the list without a search text, an empty search text, a search that matches nothing, the order and shape of the result, and deleting an empty Conversation, which runs the same code as any other delete. A sixth, the "Title match" test, cannot fail in any run, because on the dummy a Title is always the start of a Message.

**Real edge cases, and which run tested them:**

| Edge case | A | G | H | I | J | K |
|---|---|---|---|---|---|---|
| A deleted Conversation's history answers 404 | yes | yes | yes | yes | yes | yes |
| Deleting an unknown id changes nothing | yes | yes | yes | yes | yes | yes |
| Deleting twice | yes | yes | yes | yes | yes | no |
| A deleted Conversation is no longer found by search | yes | no | no | yes | yes | no |
| Another Conversation's Messages survive a delete | no | no | yes | no | no | in part |
| Sending a Message to a deleted Conversation | yes | no | no | no | no | no |
| Text found only past the 40 characters a Title keeps | no | no | no | no | no | no |
| A word every Agent Message holds matches everything | no | no | no | no | no | no |
| Accents and non-English letter case | no | no | no | no | no | no |
| A search text of spaces, or padded with spaces | no | no | no | no | no | no |
| A delete while the Agent is still writing | no | no | no | no | no | no |

Run A also has the one test in six runs that probes a boundary of the matching rule itself: a word that appears only as a Message's role must not match.

**Other faults:**

- Five runs reset state by clearing the module's private dictionaries, so every test breaks on a rename that changes no behaviour.
- Three runs assert that each result has exactly the keys `id` and `title`. That is what the response model declares, so the test asserts a declaration and not the feature's logic.
- Run K committed a test with no assertion and reported every Scenario proven.
- In run K, eight of ten tests never failed before their code existed.

**What these runs cannot show.** No test asserts a mock, because the feature has nothing to fake: no repository, no outside call. The failure the user sees at work, tests that assert what a mock received, cannot appear on this feature.

**Why the tests come out this way.** This is my reading of the skill text, not yet tested:

- A Scenario is asked for per criterion ("every criterion has at least one Scenario", "every clause gets a Then"). Nothing asks where the behaviour is likely to break.
- An edge case gets a test only when the agent thinks of it, asks it, and the user says to handle it: the Need rule forbids adding it, the grill rule calls it menial, and "no test without a Scenario" closes the last door. A default the agent settles itself, such as an empty search text, does get a Scenario. So defaults are tested and edges are not.
- The one prompt for edge cases, the private risk check, lists infrastructure risks (auth, retries, observability), not the boundaries of the domain's own rules. Iteration 5 of the loop shortened it and counted the smaller plan as a gain.

## 5. Conventions

The project has no agent rule file and an empty README. Its conventions are in `pyproject.toml` (cyclomatic and cognitive complexity limits), the `Makefile`, the earlier records' Decisions on test tooling, and the existing tests (fixtures in a `conftest.py`, helpers in a support module, the Scenario in the docstring).

- **Followed where a gate checks it:** the complexity checks pass in every run, and the Scenario docstrings match the existing format.
- **Not read:** no run read an existing test before writing its own; three read part of the existing `conftest.py` and nothing else. Runs I and K wrote the spec's Standards section before reading the lint configuration it describes.
- **Improvised:** six runs put their tests at three different paths, with a module-level client in three and a fixture in three, and helpers written inline. Each run invented its own layout.
- **Not reused:** run K writes the "not found" answer a second time beside the module's existing helper for it.

This project can show little on this lens: it documents almost nothing to follow.

## What the earlier reports got wrong

- **The first trial's report** listed the grill under "what went well" for its form: one question per turn, options, a recommendation. It did not judge the questions.
- **The loop** counted a smaller plan as an improvement, and shortened the risk check, the one prompt for edge cases, because it "may be growing the plan".
- **The test audit** scored "one test per Scenario, text carried, every Then asserted" as correct and found one breach, the private reset. It did not ask whether the Scenarios are worth testing.
- **In every run I played the user and accepted GLM's recommendation,** the design in the HTTP module and the private-state fixture included. No run tested GLM against what the user would have answered.
- **Earlier today** I wrote that no question in any run was about a concept or a lifecycle. Two are; the finding is that none works from the glossary.

## Limits

- The feature is too small for three of the five lenses: it has almost no domain rule of its own, nothing to fake, and a repository that documents no conventions.
- The stand-in user's answers shaped every plan.
- One judge.

A trial that can measure this standard needs a feature with a real domain rule, a collaborator outside the behaviour, and written conventions to follow, and a stand-in user who answers as the user's own Decisions require.
