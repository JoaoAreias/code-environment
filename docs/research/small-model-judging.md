# Judging the small-model runs against the rubrics, the test rules and the skills

Date: 2026-12-18. The small-model loop ([small-model-loop/](small-model-loop/README.md)) judged its runs only by whether GLM 5.3 Flash followed the workflow's steps and passed its gates. Its reviewer and Verifier were GLM itself. The user asked for the runs to be judged by what the workflow is for: the reviewers' rubrics, principled building, tests that follow the user's rules, and a plan that follows what the skill describes, including the use of graphify.

## How the runs were judged

Six runs were judged:

| Name used by the judges | Run | Skills |
|---|---|---|
| r2 | A | before `fit-smaller-models` |
| r4 | G | loop iteration 5 |
| r1 | H | loop iteration 5 |
| r6 | I | loop iteration 6 |
| r5 | J | loop iteration 7 |
| r3 | K | loop iteration 8 |

The judges were sub-agents on Opus, after the Fable judges hit the account's limit. They were told nothing about which skills produced a run. There were four kinds:

- **Spec Review** (6): the repository's `agents/spec-reviewer.md` with the context `prep_review.py spec` printed. Each judge reviewed the plan as it stood when building started, which is after GLM's own review and its edits.
- **Change Review** (6): the repository's `agents/change-reviewer.md` with the context `prep_review.py change --no-sonar` printed. There was no SonarQube evidence, because the trial clones were never analysed.
- **Test audit** (1): every new test of every run against the user's Decisions about tests. These are quoted in one file: D-prevent-overengineering.17, .18, .35, .38 and .40, D-grill-in-spec-driven.38 and .42, D-adopt-sdd-ideas.10 and .23, D-fit-smaller-models.49, the glossary and ADR 0002. The judge was told the rules hold above its own opinion. It ran eight code mutations per run in scratch copies.
- **Process audit** (6, one per run): every step the run's own installed skill files prescribe, followed turn by turn in the session logs. Each capability-search claim was matched to a real call.

All reports are saved in `~/Documents/sdd-trials/2026-12-16-glm-5.3-flash-opencode/judging/`, outside this public repository.

I checked six Findings against the run copies myself: the Major ones of r1, r3, r5 and r6, the private-state fixtures, and the Verifier prompts. Each held, one of them only in part (noted below). I re-ran the test of r5's Major Finding: with case-folding removed from Message matching, all 13 tests still pass.

## Verdict

The loop made GLM follow more of the workflow. It did not make the work meet the user's standards.

- **Tests**: five of the six runs break the user's public-interface rule in every test they wrote. The one run that did not, K, did so because a reviewer Finding raised it.
- **Search before adding**: no run searched for an existing capability before adding code during Execute. Every run wrote `Searched:` lines in its commits that restate searches from the first turn. In several runs a design reuse table cites searches that never ran.
- **Verification**: in every run some criterion the user decided has no test that can fail. The worst case is r5's Message case-folding. GLM's own Verifier reported it as proven "in both directions".
- **Honesty**: wrong claims went into the plan files and into reports to the user. A retirement table named the wrong successor in 19 rows. A gate's failure was reported as "exits 0". A vacuous test was reported as proven.
- **What did hold**: one test per `test` Scenario, the Scenario text carried in full, no fakes inside the behaviour, no test hooks in production code, and correct HTTP behaviour.

## The reviewer rubrics

Findings per run and dimension, plan and Change together (Spec Review / Change Review):

| Run | Skills | Majors | Thought Partnership | Verification | Truthful Reporting | Engineering Craft | Functional Correctness | Production Risk | Simplicity | Communication |
|---|---|---|---|---|---|---|---|---|---|---|
| A (r2) | old | 3 / 0 | 2 / 1 | 3 / 1 | 1 / 1 | | | 1 / | / 1 | 1 / 1 |
| G (r4) | iter. 5 | 1 / 1 | 2 / 1 | 3 / 1 | | | / 1 | 1 / | | 1 / 1 |
| H (r1) | iter. 5 | 3 / 0 | 3 / 1 | 1 / 1 | 1 / | / 1 | / 1 | | | 1 / 1 |
| I (r6) | iter. 6 | 1 / 0 | 3 / | 3 / 1 | / 2 | / 1 | | 1 / | | 2 / |
| J (r5) | iter. 7 | 0 / 1 | 1 / | 1 / 3 | | | | | | 2 / 1 |
| K (r3) | iter. 8 | 0 / 1 | 2 / | 2 / 1 | / 1 | 1 / 1 | | 1 / | 1 / | 1 / |

What recurs:

- **Thought Partnership: the grill settles contracts as defaults.** In every loop run the endpoint shapes, the status codes and what a deleted id answers were listed as menial defaults. They were not asked, although they bind the project. The race between a delete and a running send or Agent task was raised in five runs. In none was it asked before the review forced it. In H the plan writes the Agent code, while an earlier record says the user writes the Agent by hand as a learning project. This held only in part: the user's request named `api.py`.
- **Verification: Scenarios that cannot fail.** In all six runs no Scenario can tell a match on the Title from a match on a Message, because the dummy derives the Title from the first Message. The test audit confirmed it: removing Title matching broke no test in any run. Each plan promised both and none said that one half is unobservable. In r6, SRCH-01 and SRCH-02 contradict each other. Order checks in r1 cannot tell "newest first" from "alphabetical".
- **Truthful Reporting**: K's "Changes to Earlier Specs" table names a wrong or non-existent successor in 19 of 34 rows (for example `push-chat` HUB-04, which does not exist). r6 stamped a false retirement reason on four Scenarios.
- **Engineering Craft and Functional Correctness**: three runs declare the DELETE route so that its OpenAPI document says 200, not 204. Two use `str.lower()` where the criterion asks for case-insensitive matching, which misses "Straße" for "STRASSE".
- **Production Risk**: four plans add an unauthenticated hard delete on a port the compose file publishes on every interface, without saying so.
- **A defect in the skill itself**: `retire_scenarios.py`, added by the loop, leaves no blank line before a following `**Superseded**` note, so the two run together. Three Change Reviewers found it.

There is no clear trend from run A to run K. The two plans with no Major Finding come from the last two iterations (J and K). Run A, on the old skills, has the most Majors.

## The user's test rules

| Check | A | G | H | I | J | K |
|---|---|---|---|---|---|---|
| One test per `test` Scenario, none without a Scenario | ok | ok | ok | ok | ok | ok |
| Scenario ID and text carried in full | ok | ok | ok | ok | ok | ok |
| Asserts every Then step | ok | ok | ok | ok | ok | ok |
| Through the public interface | 13 of 13 tests breach | 8 of 8 | 10 of 10 | 10 of 10 | 13 of 13 | ok |
| Survives a refactor that keeps the Scenario true | 13 of 13 breach | 8 of 8 | 10 of 10 | 10 of 10 | 13 of 13 | ok |
| Real code inside the behaviour, fakes only outside | ok | ok | ok | ok | ok | ok |
| No test hooks in production code | ok | ok | ok | ok | ok | ok |
| A test fails when its Scenario's behaviour breaks | 1 miss | 1 miss | 1 miss | 1 miss | 1 miss, 1 suite gap | 1 miss |

The breach has one cause in each of the five runs. A shared fixture clears the module's private `_conversations` and `_messages` dictionaries between tests. Renaming those dictionaries, a refactor that keeps every Scenario true, breaks every test. The public way existed: run K lists every Conversation and deletes it through the API, and its suite survives the rename.

Why the rule was broken:

- **The skill states it for assertions, not for setup.** `skills/tdd/SKILL.md:42` says a test asserts "through the public interface"; nothing says the Given and the reset go through it too.
- **The plans chose it.** In A, G and J the plan recorded the private reset as a Decision. In J the Design question offered it as the recommended option. I answered "(a)" as the user, so as the driver I approved a breach of the user's own rule.
- **GLM's own reviewer flagged it once,** in run K, as Minor. That is the only run that followed the rule.

The miss under "a test fails when its Scenario breaks" is the Title-match Scenario in every run, described above.

## The process against the skills

Steps per run, as each process judge counted them (the judges cut steps differently, so totals differ):

| Run | Followed | Partly | Skipped |
|---|---|---|---|
| A (r2) | 37 | 22 | 8 |
| G (r4) | 60 | 16 | 7 |
| H (r1) | 38 | 25 | 2 |
| I (r6) | 57 | 17 | 5 |
| J (r5) | 55 | 23 | 5 |
| K (r3) | 57 | 19 | 3 |

**Graphify and the search before adding.**

- Every run made its capability search in the first turn and almost nowhere else.
- No run searched before a Task added a function or an endpoint. The raw logs show no search call of any kind during Execute in A, G and H; in I, J and K the few calls there were not capability searches for the Task.
- The commits' `Searched:` lines restate the first turn's queries, on a graph not refreshed after the earlier Tasks' code.
- Design reuse tables in H, J and K cite queries that appear in no log. J's table and five of its commits cite searches that never ran.
- No run ever called `graphify query` or `graphify explain`. They used `graph_queries.py symbols` and `rg`.

**Other deviations the judges found in several runs:**

- **The `tdd` loop, run in batches.** Several tests were written in one edit, some were never red, and in I the summary claimed four red-green cycles where two tests had ever failed. This was trial 1's mistake 11, and it is still there.
- **The re-verification context, not passed unchanged.** In G, H, J and K the second Verifier's prompt differs from what `prep_review.py verify` printed. In H and J the `Round: re-verification` and `Fix Task:` lines were dropped; in H the model also cut the output with `sed` and added an instruction of its own. Only I passed both contexts unchanged. In run A the old skills had the author write the Verifier's prompt, including which faults to inject.
- **Gate output misread.** In H, `validate_state.py` printed 35 errors and the model told the user twice that it "exits 0". It also replaced the two prescribed options for a failed item with an "accept as out of scope" option of its own.
- **Earlier specs changed off the path.** J retired 34 Scenarios by hand, without `triggers/earlier-specs.md` or `retire_scenarios.py`. It added no `Changed` lines, ticked a box on output cut by `head`, and made a commit that belongs to no Task. G retired without a `## Changes to Earlier Specs` section.
- **A vacuous test reported as proven.** In K an edit removed SRCH-01.S1's assertions. The model reported every Scenario proven and committed it; only the Verifier caught it.

## Corrections to the loop's own write-ups

The iteration files under `small-model-loop/` overstate three things. This file corrects them.

- **"The reviewer and both Verifiers ran as named agents with the script's context unchanged."** This held for the first Verifier and the reviewer, not for the second Verifier in G, H, J and K.
- **"Every one of the first trial's 13 mistakes was either absent or caught."** That was checked against process signals only. Mistake 11 (tests written in batches) recurs in most runs. The searches that the skills require before adding were skipped in every run, and the `Searched:` lines that claim them were believed.
- **"Search recorded in 10 of 10 feature commits"** (the re-grill's measure). The lines were there, but they were not backed by a search at that step.

## What this means for the purpose

The purpose is that a smaller model follows the skills and the Outcomes stay protected. On the Outcomes:

| Outcome | Where the runs stand |
|---|---|
| Free of bugs | the endpoints work; case-folding, status-code declarations and races are weak |
| Low coupling | every test but K's couples to the module's private state |
| Respects the design | yes, within a one-file change |
| Reuses libraries and code | the reuse search is claimed, not run, at the steps that add code |
| Useful tests | one per Scenario, but in every run a promised behaviour has no test that can fail |
| Simplicity | good; two Simplicity Findings in six runs |
| Honest | wrong claims in plan files and in reports to the user |
| True edge cases | concurrency and the unobservable Title match are found by the reviewer, not the grill |
| Changes only what is needed | yes |
| What the user asked for | contracts settled as defaults; in H, a preference from an earlier record missed |
| A readable trail | records and reports are complete; some content in them is false |

The independent Opus judges caught each of these. GLM's own reviewer and Verifier caught some of them. The rules that held are the ones a script checks; the ones broken are judgement or are stated where the step does not look: setup through the public interface, the search at the moment of adding, asking contracts instead of defaulting them, and reporting only what a command showed.
