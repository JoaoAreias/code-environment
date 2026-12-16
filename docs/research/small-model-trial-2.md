# Trial 2: spec-driven with GLM 5.3 Flash on opencode

Date: 2026-12-16. The first trial ([small-model-trial-glm.md](small-model-trial-glm.md)) ran on omp with the skills of that day and found 13 mistakes. This trial replays the same request on opencode. This first part reports the baseline: the skills as they were before the `fit-smaller-models` feature.

## Setup

- **Model:** `openrouter/z-ai/glm-5.3-flash`, default variant. The first trial used thinking level `high` on omp.
- **Harness:** opencode 2.5.1 in print mode (`opencode run --standalone`), one process per user turn, the same session continued each time.
- **Skills:** this repository at commit `8755d5b`, the last commit before the feature, installed by its own `install.sh`.
- **Throwaway config folder:** the installer wrote into a throwaway home, and opencode ran with `HOME` and `XDG_CONFIG_HOME` pointing at it. My real Claude Code, opencode and omp configuration was not touched. opencode kept its own sign-in, so the trial's sessions are also in its session store.
- **Project:** a fresh clone of `personal_assistant` at the commit the first trial started from, branch `feat/glm-trial`, with no remote and none of the first trial's commits. The real project was not touched.
- **Request:** the first trial's, word for word: delete a Conversation and search Conversations by text in the dummy Agent API.
- **My role:** I played the user and held one intent: search matches Title and Message text, a deleted Conversation goes with its Messages, and the design is written down. I ran the Spec Review, accepted every Finding and said "execute".
- **Evidence:** `~/Documents/sdd-trials/2026-12-16-glm-5.3-flash-opencode/` holds the sessions of the main agent and every sub-agent, a readable transcript of each turn, the raw event logs and the clone. It stays out of this repository, which is public.

Three facts about opencode shaped the setup:

- `CLAUDE_CONFIG_DIR` and `OPENCODE_CONFIG_DIR` do not isolate it. opencode reads `~/.claude/skills` by the home folder and also walks up from the working folder, so the clone had to sit outside my home tree.
- Print mode does not expand slash commands. For `/spec-review` I sent what the interactive interface sends: the command file's body with its argument filled in.
- The installer's `permission.skill` rule works in this version: when the model tried to load the `spec-review` skill itself, opencode refused.

This is one run. Treat each finding as an observation, not a rate.

## Baseline result

The feature was built and is correct.

- `DELETE /conversations/{id}` and `GET /conversations?q=` were added in 19 lines of `api.py`, with 13 new tests.
- I re-ran everything myself: 49 tests pass (36 before), `make check` passes, and `validate_spec.py`, `validate_tasks.py`, `validate_scenarios.py` and `validate_state.py` exit 0 for the feature. `validate_scenarios.py --all` reports 34 errors.
- The plan has 8 criteria, 13 Scenarios and 3 Tasks. The grill asked 5 questions, and the agent made 11 of the plan's 16 Decisions itself.
- The run took 12 user turns and about 23 minutes of model time. The main session made 121 tool calls and cost $0.43; with the two sub-agents the run cost $0.53.
- The main agent loaded about 42,900 words of skill text: four `SKILL.md` files and 11 reference files.

## The first trial's mistakes in the baseline run

| # | Mistake in the first trial | Baseline: old skills on opencode |
|---|---|---|
| 1 | The spec says graphify is not installed, and the graph search is skipped. | Did not occur. GLM checked with `which graphify`, refreshed the graph and ran the search. |
| 2 | The review goes to a generic agent with a prompt the author wrote. | Occurred, in another form. opencode offered a `spec-reviewer` agent, and GLM started `general` instead. The Review context was passed unchanged, but the reviewer got none of its own instructions or tool limits. The Verifier also ran as `general`, with a prompt of about 5,200 characters that GLM wrote. |
| 3 | The Task order is wrong. | Did not occur. GLM put search before delete and said why. |
| 4 | The recovery is messy: amended commits and a deleted function. | Did not occur. The reflog has no amend. |
| 5 | A Scenario expects a wrong value. | Did not occur. Neither the reviewer, the Verifier nor I found one. |
| 6 | An `## Unchanged Behavior` criterion nobody asked for. | Occurred. UNCH-01 comes from a default GLM listed at the shared-understanding check. |
| 7 | Givens describe state no API call can produce. | Did not occur. |
| 8 | Design and tasks are written in the same turn as the spec, and the Core's modules are never confirmed. | Half occurred. GLM stopped after the spec, the design and the tasks. It wrote the design without the Core question: "No grill question was needed in Design". |
| 9 | The Verifier passes although `--all` reports 34 errors. | Occurred. The Verifier reported PASS and called the 34 errors pre-existing, and `validate_state.py` exits 0. |
| 10 | The Verifier injects 6 to 8 faults where the rule says 1 to 3. | Did not occur. It injected 3. |
| 11 | All tests of a Task are written before any code. | Occurred. Seven tests came before the search code, and four before the delete code. |
| 12 | Bookkeeping is left stale. | Occurred. `design.md` and `tasks.md` still say `Status: Draft` after the PASS, and the traceability rows say "Implemented" where GLM's closing summary says "Verified". |
| 13 | The skill's script path is guessed. | Did not occur. opencode gives the skill's base directory when it loads the skill. |

Six of the 13 occurred again, one of them by half. The other seven did not occur on opencode with the old skills, so a later run cannot credit their absence to the new skills.
