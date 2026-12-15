# Trial: spec-driven with GLM 5.3 Flash

Date: 2026-12-11. One run of the full spec-driven flow by a smaller model, to see where the workflow holds and where it breaks.

## Setup

- **Model:** `openrouter/z-ai/glm-5.3-flash` at thinking level `high`.
- **Harness:** omp 18.1.20 in print mode, one process per user turn, the same session continued each time. It was not opencode: opencode has no OpenRouter key here, and I did not copy the key out of omp's store.
- **Project:** a clone of `personal_assistant`, branch `feat/gemma-trial`, with no remote. The real project was not touched.
- **Feature:** delete a Conversation and search Conversations by text in the dummy Agent API (`src/personal_assistant/api.py`).
- **My role:** I played the user. I answered each grill question, mostly with the recommended option, chose Medium scope against the recommendation, ran `/spec-review`, accepted all Findings and said "execute".
- **Evidence:** `~/Documents/sdd-trials/2026-12-11-glm-5.3-flash-omp/` holds a readable transcript of every turn, the sessions of the main agent and both sub-agents, the raw event logs and the clone. It stays out of this repository, which is public, because it holds a private project's code.

This is one feature and one run. Treat each finding as an observation, not a rate.

## Result

The feature was built and is correct.

- `DELETE /conversations/{id}` and `GET /conversations?q=` were added in 19 lines of `api.py`, with 10 new tests in `tests/api/test_api.py`.
- I re-ran everything myself: 46 tests pass (36 before), `make check` passes, and `validate_spec.py`, `validate_tasks.py`, `validate_scenarios.py` and `validate_state.py` all exit 0 for the feature.
- The run took 10 user turns and about 11 minutes of model time. The main session made 154 tool calls and cost $0.51. The two sub-agents (reviewer and Verifier) are billed separately and are not in that figure.

The Change Review was not run.

## Mistakes

| # | Mistake | Caught by |
|---|---|---|
| 1 | The spec says "graphify is not installed". It is installed. GLM checked with Python's `importlib` instead of looking on PATH, then skipped the required graph search. | Nobody. The reviewer used graphify itself and still did not flag the claim. |
| 2 | omp has no `spec-reviewer` agent. GLM sent the review to omp's generic `reviewer` with a prompt it wrote itself. The reviewer never received `agents/spec-reviewer.md` or its tool limits, and the "context verbatim, add nothing" rule was broken. | Nobody. GLM mentioned it only inside the sub-agent prompt. |
| 3 | Task order was wrong: DEL-01.S1 ends with a search, but the delete Task came before the search Task. | The Task's gate, during Execute. The author, `validate_tasks.py` and the reviewer all missed it. |
| 4 | Recovering from 3 was messy. Delete code leaked into the search commit, GLM amended it, the edit also removed `create_conversation`, and it amended again. | GLM itself, by re-reading the file. |
| 5 | KEEP-01.S1 expected a 42-character Title where the code cuts at 40. | The Spec Reviewer (Major). |
| 6 | GLM added an `## Unchanged Behavior` criterion that I never asked for, and the spec says "the grill settled" it. The rule allows that section only when the grill did. | Nobody. |
| 7 | Scenario Givens described state no API call can produce (fixed ids, preset Titles). | The Spec Reviewer (Minor). |
| 8 | After "write the spec", GLM also wrote the design and the tasks in the same turn. It never confirmed the Core's modules with me, which `design.md`'s template expects. | Nobody. |
| 9 | The Verifier passed although `validate_scenarios.py --all` reported 34 errors, calling them pre-existing. `validate.md` says `--all` fails on any break. | Nobody. |
| 10 | The Verifier injected 6 faults (8 counting two it replaced), where the standard tier says 1 to 3. | Nobody. |
| 11 | GLM wrote all three delete tests before any code. `tdd` says one Scenario at a time. | Nobody. |
| 12 | Bookkeeping was left stale: traceability rows say "Implementing" after the PASS, `tasks.md` and `design.md` say "Draft", and the record's Q3 says the feature "has" a UI where it means "lacks". | Nobody. |
| 13 | GLM guessed the skill's script path (`~/.omp/skills/...`) and needed three extra calls to find it. | GLM itself. |

Two of these come from the harness and not the model: omp's line-addressed edit tool failed twice and corrupted files four more times, and GLM rewrote whole files to recover. That tool is also what deleted `create_conversation` in mistake 4.

## What went well

- **The grill.** One question per turn, concrete options, a recommendation with its cost, and what each choice binds. It asked five questions and stopped.
- **Prior decisions.** Before asking anything, GLM found that `chat-ui` had deferred deleting Conversations and that D-chat-ui.12 fixes the list's shape, and it planned around both.
- **The Grilling Record.** It was created after the first answer and updated after every later one.
- **Gates.** GLM ran every validator and obeyed it. `validate_tasks.py` failed once on a dependency mismatch, and GLM fixed the file and re-ran it.
- **The Spec Review.** Even with an improvised prompt, the reviewer found the one real defect in the plan (mistake 5) and wrote a report in the right format.
- **Execute.** One Conventional Commit per Task, red before green, and no test weakened to pass.
- **Honesty.** GLM reported its own amend, its plan change and the wrong Task order in the final summary.

## What went badly

Every mistake that survived was in a place where the skill depends on the model reading prose and judging. Every mistake that was caught was caught by a script, a gate, or an independent agent.

- Mistakes 1, 6, 8, 9, 10, 11 and 12 are rules that exist only as sentences in a reference file.
- Mistake 3 is the clearest case. Three readers missed it, and the first thing that executed the plan found it at once.
- Mistake 2 shows what happens when the skill names something the harness lacks: the model does not stop, it improvises.

## What can be improved

Ranked by how much each would have changed this run.

1. **Render the reviewer agents for omp, or make the review skills stop when the agent is missing.** `install.sh` renders them for Claude Code and opencode only. One line in `spec-review` and `code-review` ("if the agent type does not exist, STOP") would have prevented mistake 2.
2. **Take the graphify check away from the model.** A script should report whether graphify is on PATH and run the search. `validate_spec.py` could also fail a spec that says graphify is missing when it is not.
3. **Check Task order by execution, not by reading.** Mistake 3 needs no new prose rule. A cheaper fix is a closure step in Tasks: for each Scenario, name every endpoint its steps call and confirm that this Task or an earlier one builds it.
4. **Decide what `--all` means in a repo with old breakage.** The real `personal_assistant` has 34 unproven Scenarios, because the Streamlit UI's tests were removed. Under the current rule no feature there can pass verification. Either retire those Scenarios with the new `retired` proof type, or have `validate_state.py` run `--all` itself so the Verifier cannot waive it.
5. **Remove the fields nobody enforces.** The traceability Status column and the `**Status**: Draft` lines went stale in this run and in earlier ones. Deleting them is simpler than adding a check.
6. **State the phase stops, if you want them.** `SKILL.md` says approvals are provisional but never says "end your turn after the spec gate". GLM read that as permission to continue.
7. **Require a Decision link in `## Unchanged Behavior`.** `validate_spec.py` can check that each criterion there cites a Decision, which makes mistake 6 visible.
8. **Give the scripts' path once, in a form the model cannot guess wrong.** `tasks.md` already tells the model not to search for the skill by path; the skill should print its own base directory.
9. **Put the fault count in the Verifier's prompt as a number.** I made the same mistake of over-running the sensor in the previous feature.

## Notes on the abandoned Gemma attempt

Before the switch to GLM, I set up Gemma 4 (`gemma4:e4b`) on ollama through opencode. Nothing was planned with it, but three facts matter for local models:

- ollama loads the model with a 4,096-token context by default. opencode's own system prompt is about 9,500 tokens, so the default cannot hold even one turn.
- `SKILL.md` is about 3,900 words and `specify.md` about 6,200. With opencode's prompt, Specify alone needs roughly 25,000 tokens before any project file is read. A 32k context is the practical minimum, and a 64k context still fit on the 8 GB GPU.
- GLM's Execute turn read 13.2 million input tokens across its calls. That is cheap on a hosted model and very slow on a local one.

The two ollama variants created for that test, `gemma4-sdd:32k` and `gemma4-sdd:64k`, have been removed.
