# Fit Smaller Models Specification

**Scope**: Large

**Grilling Record**: [`.specs/decisions/fit-smaller-models.md`](../../decisions/fit-smaller-models.md)

## Problem Statement

The workflow's skills have grown to 56,224 words in 28 files, and a smaller model cannot follow them: in a recorded run, GLM 5.3 Flash read about 33,000 words, never opened two files it was told to follow, and broke 13 rules that exist only as prose. The purpose is that the skills are small and simple enough for a smaller model to follow, while what serves the eleven **Outcomes** stays protected. The core is the **Main path**, cut into **Pieces**, together with the script that hands each phase its facts.

## Existing Capabilities

- `graph_queries.py symbols --match graphify,harness,agent,render,stop,gate,phase,verifier,status,traceab,order,depend,preflight,doctor,check` and `rg` over `skills/` and `agents/` found the validators, `prep_review.py` and `render-adapters.js`, and nothing that addresses smaller models. This is not a Redundant Feature.
- `skills/spec-driven/scripts/prep_review.py` already computes, for the reviewers, most of what the phase-start script must print for the author: `ensure_graphify` (L138), `refresh_graph` (L153), `standard_sources` (L162), `feature_records` (L191), the skill directory (L233) and the `Stop` exit. This feature reuses them.
- `render-adapters.js` already renders one agent source per harness with tool limits and replaces `{{SPEC_DRIVEN_DIR}}` in installed files (L26). The Verifier agent and the path token reuse both.
- `skills/spec-driven/scripts/validate_scenarios.py` already has the per-feature and `--all` checks that the completion gate will call.
- Research notes this spec uses: `docs/research/small-model-trial-glm.md`, and `docs/research/skill-audit.md` with the tables and per-file reports under `docs/research/skill-audit/`.

## Standards

- `README.md` documents the workflow and has to stay true to it.
- `CONTEXT.md` is the domain model; criteria and file names use its terms (**Main path**, **Piece**, **Trigger file**, **Outcome**).
- D-grill-in-spec-driven.38: deterministic behavior is proven by stdlib `unittest` tests under `tests/`, one test per Scenario with its ID and text in the docstring, against throwaway fixture repositories. Fixture specs are Markdown files under `tests/fixtures/`, and sample tests there carry a `.txt` suffix (`tests/fixtures.py`).
- D-prevent-overengineering.1 and .2: every addition names its Need.
- D-prevent-overengineering.18 and .40: one test per `test` Scenario, and none without one.
- D-prevent-overengineering.31: Execute does not run `install.sh` against the user's real configuration.
- D-adopt-sdd-ideas.2 to .4: a Scenario changes only in the spec that owns it, through a `## Changes to Earlier Specs` row.
- D-adopt-sdd-ideas.7, .29 and .30: the tool limits of rendered agents.
- `docs/adr/0001` (only Execution Approval authorizes building), `0002` (Scenarios are the contract), `0003` (one source, generated per-harness adapters).
- Commits follow Conventional Commits (`check_commit.py`).
- Otherwise none found - Smell Baseline as well.

## Out of Scope

Explicitly excluded. Documented to prevent scope creep.

| Feature | Reason |
| --- | --- |
| A Scenario that lives only in a test, with no Spec | deferred: a feature of its own, right after this one (D-fit-smaller-models.26) |
| Retiring the 34 unproven Scenarios of `personal_assistant` | deferred: a small feature in that repository |
| Rewriting `caveman`, `escrita-natural`, `research` and `resolving-merge-conflicts` | excluded: only their confirmed contradictions are fixed (D-fit-smaller-models.20) |
| Replacing the reviewers' nine dimensions with the eleven Outcomes | excluded: the dimensions stay (D-fit-smaller-models.13) |
| A script that refuses to start a phase when the previous gate failed | excluded: the phase-start script reports and does not block (D-fit-smaller-models.7) |
| Fix rounds that run without the user | excluded (D-fit-smaller-models.23) |
| The second trial as a gate | excluded: it is evidence (D-fit-smaller-models.16) |
| The `openai.yaml` files under `skills/*/agents/` and the `hooks/` folder | excluded: neither was audited |
| Checking whether opencode still honors the `permission.skill` entries `render-adapters.js` writes | deferred: noticed during `adopt-sdd-ideas`, unrelated to this feature |

---

## Decisions & Assumptions

Full text, reasons and trade-offs live in the Grilling Record. Every ambiguity is resolved or recorded here - nothing is left silently unclear. Decided by `user` is locked; `agent` may be revisited in Design or review.

| ID | Decision | Choice | Rationale | Decided by | Binds |
| --- | --- | --- | --- | --- | --- |
| [D-fit-smaller-models.1](../../decisions/fit-smaller-models.md#d-fit-smaller-models1--the-skills-shrink-and-what-is-essential-stays-protected) | The skills shrink, and what is essential stays protected | The skills are shrunk and simplified until a smaller model can handle them, and what is essential in the workflow stays protected. | In the trial a smaller model read about 33,000 words of skill text and still never opened two files it was told to follow. | user | feature |
| [D-fit-smaller-models.2](../../decisions/fit-smaller-models.md#d-fit-smaller-models2--a-part-that-is-not-essential-moves-out-of-the-main-path) | A part that is not essential moves out of the main path | A part of the workflow that is not essential stays in the repository, in a file the model opens only when a named trigger occurs. | A smaller model reads the same amount on a normal run whether a part is moved or deleted, and moving leaves every earlier Decision standing and … | user | project |
| [D-fit-smaller-models.3](../../decisions/fit-smaller-models.md#d-fit-smaller-models3--a-part-is-essential-when-it-contributes-to-the-outcomes-a-staff-engineer-delivers) | A part is essential when it contributes to the outcomes a staff engineer delivers | A part of the skills is essential when it contributes to one of these outcomes: software free of bugs; minimal coupling; a Change that respects the design; reuse of libraries, frameworks and existing code instead of re-implementation; tests that are … | The user stated the goal of the workflow as these outcomes, delivered the way a staff engineer would. | user | project |
| [D-fit-smaller-models.4](../../decisions/fit-smaller-models.md#d-fit-smaller-models4--the-skills-are-audited-against-those-outcomes-before-the-spec-is-written) | The skills are audited against those outcomes before the Spec is written | Every section of the workflow's skills and agents is audited against the outcomes of D-fit-smaller-models.3, and the audit is written down as `docs/research/skill-audit.md`. | The cuts need evidence section by section, and the user asked for the audit before anything is planned. | user | feature |
| [D-fit-smaller-models.5](../../decisions/fit-smaller-models.md#d-fit-smaller-models5--two-more-outcomes-are-essential-what-the-user-asked-for-and-a-readable-trail) | Two more outcomes are essential: what the user asked for, and a readable trail | Besides the nine outcomes of D-fit-smaller-models.3, a part of the skills is essential when it contributes to one of these two: the Change is what the user actually asked for (the grill, the Decisions, the reviewers' Thought Partnership dimension); and … | The nine outcomes describe the software that gets built. | user | project |
| [D-fit-smaller-models.6](../../decisions/fit-smaller-models.md#d-fit-smaller-models6--the-main-path-is-cut-into-pieces-by-moment-of-use) | The main path is cut into pieces by moment of use | Each phase's instructions are cut into pieces where the moments of use differ, so that the model opens a piece when it reaches that moment. | In the trial the per-Task rules were read once and half lost 75 tool calls later, templates were read long before they were used, and a … | user | project |
| [D-fit-smaller-models.7](../../decisions/fit-smaller-models.md#d-fit-smaller-models7--a-script-prints-the-facts-the-author-needs-at-the-start-of-each-phase) | A script prints the facts the author needs at the start of each phase | At the start of each phase the author runs one script command that prints a short block: whether graphify is installed and the graph is fresh, the project's rule files, one line for each Decision that binds the area (its … | Every script was obeyed in the trial, and the three lookups the model got wrong (graphify, the skill's path, the read rule) are ones `prep_review.py` already … | user | project |
| [D-fit-smaller-models.8](../../decisions/fit-smaller-models.md#d-fit-smaller-models8--the-verifier-becomes-a-named-agent-and-a-missing-agent-type-stops-the-skill) | The Verifier becomes a named agent, and a missing agent type stops the skill | The Verifier gets an agent file under `agents/`, like the Spec Reviewer and the Change Reviewer, and `install.sh` renders all three for each harness, omp included when its agent format allows. | The Verifier was the only independent agent whose prompt was written by the agent it checks, and a harness without the reviewer agent led the model … | user | project |
| [D-fit-smaller-models.9](../../decisions/fit-smaller-models.md#d-fit-smaller-models9--the-completion-gate-runs-the-scenario-checks-itself) | The completion gate runs the Scenario checks itself | `validate_state.py` runs the Scenario check for the feature and the cross-feature check for every feature, and fails when either fails. | D-adopt-sdd-ideas.14 was a sentence in the Verifier's instructions, and the trial's Verifier waived it. | user | project |
| [D-fit-smaller-models.10](../../decisions/fit-smaller-models.md#d-fit-smaller-models10--the-completion-gate-reads-the-reports-own-verdict) | The completion gate reads the report's own verdict | `validate_state.py` takes the verdict from one verdict line of the Verifier's report and fails a report whose verdict is not PASS, including one that says "Not Ready" beside a passing sensor line and one with no sensor result. | The gate's stated job is to reject a report that is not a pass, and it accepted one that says "Overall: Not Ready". | agent | project |
| [D-fit-smaller-models.11](../../decisions/fit-smaller-models.md#d-fit-smaller-models11--the-earlier-inspect-scenarios-about-skill-text-are-retired-in-bulk) | The earlier `inspect` Scenarios about skill text are retired in bulk | This feature's `## Changes to Earlier Specs` section has one row per earlier feature (`integrate-skills`, `adopt-sdd-ideas`, `prevent-overengineering`) that retires every `inspect` Scenario of that feature except the ones the row lists by ID as still true. | Listing and restating 163 Scenarios one by one would rebuild, around the new files, the sentence-by-sentence contract that made the text grow. | user | feature |
| [D-fit-smaller-models.12](../../decisions/fit-smaller-models.md#d-fit-smaller-models12--a-test-enforces-a-word-budget-on-the-skills) | A test enforces a word budget on the skills | A unit test under `tests/` fails when a main-path piece is above its word limit, or when the main path as a whole is above its budget. | Checks a script ran held in the trial, and rules left to a reader's judgment did not. | user | project |
| [D-fit-smaller-models.13](../../decisions/fit-smaller-models.md#d-fit-smaller-models13--the-reviewers-gain-checks-for-libraries-and-frameworks-coupling-and-minimal-change) | The reviewers gain checks for libraries and frameworks, coupling and minimal change | Both reviewers keep their nine dimensions and their report format. | The user named these outcomes as what the workflow is for, and the audit found them checked by one bullet, by half a line, or not … | user | project |
| [D-fit-smaller-models.14](../../decisions/fit-smaller-models.md#d-fit-smaller-models14--unread-fields-dead-reference-text-and-history-as-instruction-are-deleted) | Unread fields, dead reference text and history-as-instruction are deleted | Three kinds of text are deleted from the skills and their templates. | Nothing reads these fields. | user | project |
| [D-fit-smaller-models.15](../../decisions/fit-smaller-models.md#d-fit-smaller-models15--the-agent-ends-its-turn-after-each-planning-phase) | The agent ends its turn after each planning phase | During planning the agent presents the spec and ends its turn, presents the design and ends its turn, and presents the tasks and ends its turn. | A fixed stop is a rule a smaller model can follow, the stop is where the next Piece is opened, and the user sees the Scenarios, … | user | project |
| [D-fit-smaller-models.16](../../decisions/fit-smaller-models.md#d-fit-smaller-models16--a-second-trial-is-the-features-last-task-as-evidence-and-not-as-a-gate) | A second trial is the feature's last Task, as evidence and not as a gate | The last Task of this feature replays the first trial's request with GLM 5.3 Flash on opencode, in a fresh clone of the same project, with the new skills installed into a throwaway config folder. | Only a run by the smaller model speaks to the purpose of this feature. | user | feature |
| [D-fit-smaller-models.17](../../decisions/fit-smaller-models.md#d-fit-smaller-models17--plans-and-reports-written-before-this-change-keep-passing-the-gates) | Plans and reports written before this change keep passing the gates | The gates read both shapes. | A gate that rejects every earlier feature on the day the new skills are installed would block work that has nothing to do with this change, … | user | project |
| [D-fit-smaller-models.18](../../decisions/fit-smaller-models.md#d-fit-smaller-models18--verbose-instructions-are-simplified-and-useless-ones-are-removed) | Verbose instructions are simplified and useless ones are removed | The current skills are audited for verbose instructions that can be said more simply and for instructions that serve no purpose, and this feature simplifies the first and removes the second. | The user asked for it. | user | feature |
| [D-fit-smaller-models.19](../../decisions/fit-smaller-models.md#d-fit-smaller-models19--every-skill-file-is-audited-by-its-own-independent-sub-agent) | Every skill file is audited by its own independent sub-agent | Each Markdown file under `skills/` and `agents/` (51 files) is audited by one independent sub-agent, which writes a report on what in the file is too verbose, what contradicts other skills, and what other skills already cover. | The user wanted each file judged alone, by an agent that had not seen the first audit, with contradictions and overlap between skills reported. | user | feature |
| [D-fit-smaller-models.20](../../decisions/fit-smaller-models.md#d-fit-smaller-models20--the-rewrite-covers-the-workflow-and-the-six-skills-that-hand-their-result-to-it) | The rewrite covers the workflow and the six skills that hand their result to it | This feature rewrites the 28 workflow files (`skills/spec-driven/`, `skills/grilling/`, `skills/domain-modeling/`, `skills/tdd/`, `skills/spec-review/`, `skills/code-review/`, `agents/`) and the 15 files of `diagnosing-bugs`, `codebase-design`, `improve-codebase-architecture`, `grill-with-docs`, `prototype` and `setup-spec-driven`. | The same smaller model loads the six neighboring skills in the same flow, and they carry 58 contradictions, some of which block the workflow itself. | user | feature |
| [D-fit-smaller-models.21](../../decisions/fit-smaller-models.md#d-fit-smaller-models21--two-scopes-small-and-full-and-one-spec-template) | Two scopes, Small and Full, and one spec template | The workflow has two scopes. | After the cuts, whether Design runs is the only difference a script or a step can tell apart. | user | project |
| [D-fit-smaller-models.22](../../decisions/fit-smaller-models.md#d-fit-smaller-models22--the-agent-may-change-a-decision-it-made-in-the-open) | The agent may change a Decision it made, in the open | A Decision marked `Decided by: agent` may be changed by the agent, in Design or while applying an accepted Finding. | These Decisions were judged not worth a question when they were made. | user | project |
| [D-fit-smaller-models.23](../../decisions/fit-smaller-models.md#d-fit-smaller-models23--failed-verification-items-are-written-down-then-grilled-one-by-one) | Failed verification items are written down, then grilled one by one | The Verifier always finishes its whole run and writes every item that failed into its report. | A failed verification means the code and the plan disagree, and which of the two is wrong is the user's call. | user | project |
| [D-fit-smaller-models.24](../../decisions/fit-smaller-models.md#d-fit-smaller-models24--without-sonarqube-the-change-review-asks-the-user-and-may-run-without-it) | Without SonarQube the Change Review asks the user, and may run without it | When SonarQube is not connected, `/code-review` asks the user what to do. | The Change Review is the only real check of five Outcomes, and it could not start without SonarQube. | user | project |
| [D-fit-smaller-models.25](../../decisions/fit-smaller-models.md#d-fit-smaller-models25--the-lessons-layer-is-deleted) | The Lessons layer is deleted | The Lessons layer is removed from the workflow: `lessons.md`, `lessons.py`, and every step that loads or writes a Lesson in the skills, the agents and the scripts. | 2 of the 40 Lessons recorded in two repositories were ever confirmed, what recurs belongs in the skill or in a Decision, nothing checks a Lesson, … | user | project |
| [D-fit-smaller-models.26](../../decisions/fit-smaller-models.md#d-fit-smaller-models26--a-diagnosis-commits-its-red-test-as-a-scenario-and-specify-adopts-it) | A diagnosis commits its red test as a Scenario, and Specify adopts it | When `diagnosing-bugs` hands off to Specify, it commits the repro as its own commit: a red test that carries the Given/When/Then of the violated expectation and a comment naming the production issue it came from. | A reproduced bug is a real expectation being violated, so it is written down as a Scenario when it is found. | user | project |
| [D-fit-smaller-models.27](../../decisions/fit-smaller-models.md#d-fit-smaller-models27--this-feature-is-large-scope) | This feature is Large scope | `fit-smaller-models` is planned at Large scope, confirmed by the user as the last question of the grill. | 43 files, four scripts, a new agent, a new script mode and a trial are far more than ten Tasks, and the research is already written … | user | feature |
| [D-fit-smaller-models.28](../../decisions/fit-smaller-models.md#d-fit-smaller-models28--the-core-is-the-main-path-as-pieces-with-the-phase-start-script) | The Core is the Main path as Pieces, with the phase-start script | The Core of this feature is the Main path cut into Pieces, together with the script that prints each phase's facts. | It is the part a smaller model reads and runs on every feature, which is what the purpose is about. | agent | feature |
| [D-fit-smaller-models.29](../../decisions/fit-smaller-models.md#d-fit-smaller-models29--the-word-limits) | The word limits | A Piece or a Trigger file holds at most 1,100 words, an agent file at most 1,600 words, and the whole Main path (the Pieces and the agent files together) at most 20,000 words. | The first audit estimated about 19,300 words on the main paths after treatment, and no piece above about 1,100. | agent | project |
| [D-fit-smaller-models.30](../../decisions/fit-smaller-models.md#d-fit-smaller-models30--how-a-contradiction-with-one-right-side-is-settled) | How a contradiction with one right side is settled | A reported contradiction that has one right side is fixed without a question, by this order: what the script does, then an active Decision, then the glossary, then the more specific file. | Most of the 231 reported contradictions have one right side, and an order avoids a question for each of them. | agent | feature |
| [D-fit-smaller-models.31](../../decisions/fit-smaller-models.md#d-fit-smaller-models31--one-home-per-rule) | One home per rule | Each rule has one home: the file that states it in full, which is the Piece of the step that first applies it. | 19,573 words state something another place also states, the 13 Critical Rules are restated in at least 286 places, and the trial's model gave the repetition … | agent | project |
| [D-fit-smaller-models.32](../../decisions/fit-smaller-models.md#d-fit-smaller-models32--tickets-stay-in-every-plan) | Tickets stay in every plan | Every plan keeps its Ticket block (D-grill-in-spec-driven.23, .24 and .39 stand). | It is the default of D-fit-smaller-models.2, and the one-Ticket block is a fixed structure the trial's model filled in correctly. | agent | project |
| [D-fit-smaller-models.33](../../decisions/fit-smaller-models.md#d-fit-smaller-models33--the-verifier-writes-only-its-report) | The Verifier writes only its report | The Verifier writes its report and nothing else: no status field, no plan file. | Two files told the Verifier to write nothing else while others gave it Lessons and status fields to write. | agent | project |
| [D-fit-smaller-models.34](../../decisions/fit-smaller-models.md#d-fit-smaller-models34--what-a-decision-on-a-failed-verification-item-is) | What a decision on a failed verification item is | For each failed item the user decides one of two things: fix the Change, or change the Spec (rewrite or retire the Scenario). | Both outcomes lead to a verification that can pass with no special case in the gate, and `docs/adr/0001` already says that only an explicit go-ahead authorizes … | agent | project |
| [D-fit-smaller-models.35](../../decisions/fit-smaller-models.md#d-fit-smaller-models35--templates-show-only-required-sections) | Templates show only required sections | A template shows only the sections every plan must have. | A model completing a template fills what the template shows, which is how an unrequested `## Unchanged Behavior` criterion appeared in the trial. | agent | project |
| [D-fit-smaller-models.36](../../decisions/fit-smaller-models.md#d-fit-smaller-models36--skill-files-use-the-installers-path-token) | Skill files use the installer's path token | Every skill file names the skill's directory with the `{{SPEC_DRIVEN_DIR}}` token that `render-adapters.js` already replaces at install time, instead of `<skill-dir>`. | The token exists and only four files use it; the trial's model guessed the path and needed three extra calls. | agent | project |
| [D-fit-smaller-models.37](../../decisions/fit-smaller-models.md#d-fit-smaller-models37--missing-graphify-stops-the-phase) | Missing graphify stops the phase | When graphify is not installed, the phase-start block says so and tells the model to stop and ask the user to install it. | That is the existing rule, which sat in a file the trial's model never opened, so the model claimed graphify was missing and carried on. | agent | project |
| [D-fit-smaller-models.38](../../decisions/fit-smaller-models.md#d-fit-smaller-models38--a-task-may-name-its-code-file-and-its-test-file) | A Task may name its code file and its test file | `validate_tasks.py` does not warn when a Task's `Where` names one code file and its test file. | The one-file rule cannot hold together with co-located tests, and it produced 17 to 22 identical warnings in each plan of `adopt-sdd-ideas`. | agent | project |
| [D-fit-smaller-models.39](../../decisions/fit-smaller-models.md#d-fit-smaller-models39--how-the-second-trial-is-run) | How the second trial is run | The second trial installs the new skills into a throwaway config folder, never into the user's real setup, and Execute does not run `install.sh` against it (D-prevent-overengineering.31 stands). | The trial must not change the user's configuration, and a trial that silently did not run would be reported as evidence. | agent | feature |
| [D-fit-smaller-models.40](../../decisions/fit-smaller-models.md#d-fit-smaller-models40--the-neighboring-skills-get-a-word-limit-too) | The neighboring skills get a word limit too | The 15 files of the six neighboring skills together hold at most 7,500 words when this feature is verified. | The per-file audit estimated 6,558 words left in those files; a limit makes "verbose instructions are simplified" (D-fit-smaller-models.18) checkable for the files that are not Pieces. | agent | feature |
| [D-fit-smaller-models.41](../../decisions/fit-smaller-models.md#d-fit-smaller-models41--the-core-lives-in-folders-pieces-triggers-and-two-scripts) | The Core lives in folders: `pieces/`, `triggers/`, and two scripts | Each workflow skill keeps `SKILL.md` as its entry Piece; its other Pieces live in `pieces/` and its Trigger files in `triggers/`; `skills/spec-driven/references/` goes away. | A folder cannot drift from the file it holds. | user | project |
| [D-fit-smaller-models.42](../../decisions/fit-smaller-models.md#d-fit-smaller-models42--the-plan-templates-drop-three-hand-kept-copies) | The plan templates drop three hand-kept copies | A new spec has no Decisions table: it links its Grilling Record and keeps an `## Assumptions` section. | Each is a copy of something another file or a script already holds; each costs words in every plan, and the trial's model failed its edits … | user | project |
| [D-fit-smaller-models.43](../../decisions/fit-smaller-models.md#d-fit-smaller-models43--the-fact-finding-functions-live-in-phase_startpy) | The fact-finding functions live in `phase_start.py` | The functions that find a phase's facts (`ensure_graphify`, `refresh_graph`, `standard_sources`, `feature_records`, `features_dir`, `latest`, `disposition_status`, `run`, `must_git`, `Stop` and `SKILL_DIR`) move from `prep_review.py` into `phase_start.py`, and `prep_review.py` imports them from there. | `phase_start.py` is Core and `prep_review.py` is Periphery, and the Periphery depends on the Core, never the reverse (D-prevent-overengineering.15, .20). | agent | project |
| [D-fit-smaller-models.44](../../decisions/fit-smaller-models.md#d-fit-smaller-models44--a-files-kind-follows-from-its-path-and-the-layout-checks-are-test-support) | A file's kind follows from its path, and the layout checks are test support | Under a workflow skill (`spec-driven`, `grilling`, `domain-modeling`, `tdd`, `spec-review`, `code-review`), `SKILL.md` and every file in `pieces/` is a Piece, every file in `triggers/` is a Trigger file, and any other Markdown file is an error. | The limits are this repository's own concern; a project that uses the skills has no skill tree to check. | agent | project |
| [D-fit-smaller-models.45](../../decisions/fit-smaller-models.md#d-fit-smaller-models45--what-the-phase-start-block-holds) | What the phase-start block holds | `phase_start.py <specify\|design\|tasks\|execute> [feature] [--paths PATH ...]` prints one fact per line: the repository, the skill's directory, graphify and the refreshed graph, the rule files, one line for each binding Decision (its ID and title, and the record that holds it), … | Each line is a fact the trial's model looked up wrongly or not at all, or a fact a rule depends on: Execution Approval needs the … | user | project |
| [D-fit-smaller-models.46](../../decisions/fit-smaller-models.md#d-fit-smaller-models46--the-validators-check-what-a-plan-has-with-no-version-flag) | The validators check what a plan has, with no version flag | `validate_spec.py`, `validate_tasks.py` and `validate_state.py` tell an older plan from a newer one by what is in it: a Decisions table, a traceability table, a diagram or a `Depends on` field is checked where it exists and not required where it … | A version line would be one more field for the model to write and get wrong, and D-fit-smaller-models.17 only needs older plans to keep passing. | agent | project |
| [D-fit-smaller-models.47](../../decisions/fit-smaller-models.md#d-fit-smaller-models47--omp-gets-the-three-agents-with-a-two-line-header) | omp gets the three agents with a two-line header | `render-adapters.js` writes each agent to `<omp agent folder>/agents/<name>.md` with a header of `name`, `description` and a `tools` list that holds the reading, searching, shell and writing tools and no editing tool, and with no `spawns` line, when `omp` is on … | omp's bundled agents show the format: an agent without a `tools` list has every tool, and one without `spawns` starts no sub-agent. | user | project |
| [D-fit-smaller-models.48](../../decisions/fit-smaller-models.md#d-fit-smaller-models48--a-rule-wins-over-its-own-example) | A rule wins over its own example | Where a file's example contradicts the rule the same file states, the rule wins and the example is fixed. | Seven of the high-confidence contradictions are an example against its own rule, and the trial's model copied examples. | agent | feature |
| [D-fit-smaller-models.49](../../decisions/fit-smaller-models.md#d-fit-smaller-models49--tdd-stays-the-home-of-the-test-loop) | `tdd` stays the home of the test loop | The red, green, refactor loop for one Scenario is stated in `skills/tdd/SKILL.md` and nowhere else. | The loop has one home, and `tdd` is also loaded on its own when the user asks about tests. | agent | project |
| [D-fit-smaller-models.50](../../decisions/fit-smaller-models.md#d-fit-smaller-models50--the-trial-runs-opencode-on-a-private-server-with-redirected-folders) | The trial runs opencode on a private server with redirected folders | The second trial installs with `CLAUDE_CONFIG_DIR`, `OPENCODE_CONFIG_DIR` and `PI_CODING_AGENT_DIR` pointing at throwaway folders and runs `opencode run --standalone` with the same variables. | opencode's background service keeps the user's real configuration whatever the environment says; only a private server reads the variables. | agent | feature |
| [D-fit-smaller-models.51](../../decisions/fit-smaller-models.md#d-fit-smaller-models51--the-scripts-carry-out-the-read-rule-and-its-text-is-a-trigger-file) | The scripts carry out the read rule, and its text is a Trigger file | The review contexts that `prep_review.py` prints (`spec`, `change` and `verify`) hold what the phase-start block holds about Decisions: one line for each Decision that binds the paths under review, and the legacy decision sources that exist. | `references/decisions.md` goes away with its folder (D-fit-smaller-models.41), and the trial's author never opened it. | user | project |
| [D-fit-smaller-models.52](../../decisions/fit-smaller-models.md#d-fit-smaller-models52--the-trigger-files) | The Trigger files | These parts are Trigger files: slicing a plan into several Tickets and publishing them; pause and resume; a teammate's plan as input, with the Kiro and OpenSpec interop; changes to earlier Specs; batch workers, for more than eight Tasks; research; … | It is the default of D-fit-smaller-models.2 for a part a normal run does not need. | agent | project |
| [D-fit-smaller-models.53](../../decisions/fit-smaller-models.md#d-fit-smaller-models53--the-verifier-injects-three-faults-or-five-on-a-feature-the-user-names-critical) | The Verifier injects three faults, or five on a feature the user names critical | The Verifier's script-built context states the number of faults to inject: three, or five when the user named the feature critical while giving Execution Approval. | In the trial the author's prompt chose the faults and their count. | user | project |
| [D-fit-smaller-models.54](../../decisions/fit-smaller-models.md#d-fit-smaller-models54--coding-principlesmd-is-deleted-and-the-rules-kept-from-it-have-named-homes) | `coding-principles.md` is deleted, and the rules kept from it have named homes | `skills/spec-driven/references/coding-principles.md` is deleted. | D-fit-smaller-models.2 lets a part be deleted only by a Decision, and the design deleted this file without one and without placing its rules (spec-review-1 SR1-F7). | agent | project |
| [D-fit-smaller-models.55](../../decisions/fit-smaller-models.md#d-fit-smaller-models55--task-order-is-checked-against-the-scenarios) | Task order is checked against the Scenarios | When Tasks are planned, the agent checks for every Scenario that the behavior its steps need is built by the Task that names it or by an earlier Task. | In the trial a Scenario of the delete Task ended with a search that a later Task built; the author, the script and the reviewer all … | user | project |
| [D-fit-smaller-models.56](../../decisions/fit-smaller-models.md#d-fit-smaller-models56--what-counts-as-changed-outside-every-task) | What counts as changed outside every Task | In the Change Review's list of files changed outside every Task, files under `.specs/` are left out, and a file under a folder that a Task's `Where` names counts as named. | Every Task's commit ticks `tasks.md`, the Verifier writes its report and fixtures are named by folder, so the list would never be empty and the one … | agent | project |

| Assumption | Chosen default | Rationale | Confirmed? |
| --- | --- | --- | --- |
| omp offers an agent file written to its agent folder as an agent type, and its `tools` list can keep writing while leaving out editing | `install.sh` writes the three agents there (D-fit-smaller-models.47), and one run of omp during Execute confirms it; if omp does not offer them, omp is left to the missing-agent stop (AGENT-03) | Design read omp's bundled agents and found the format, but did not run omp with a custom agent | n |
| opencode on a private server reads skills from a redirected Claude config folder | the trial's first step checks it; if it does not, the trial's Task stays open (D-fit-smaller-models.50) | the background service ignores the redirected folders | n |
| The audits' estimate (about 19,300 words on the main paths) can be reached | the limits of D-fit-smaller-models.29 stand; a limit the rewrite cannot meet is put to the user, who shortens the text or changes PIECE-01 | the estimates were made per section by four agents | n |
| OpenRouter still serves `z-ai/glm-5.3-flash` to opencode when the trial runs | if it does not, the trial's Task stays open (D-fit-smaller-models.39) | `opencode models` listed it on 2026-12-15 | n |

**Open questions:** none - all resolved or logged above.

---

## User Stories

### P1: A smaller model reads the Main path one Piece at a time ⭐ MVP

**User Story**: As the user working with a smaller model, I want the workflow's instructions to reach the model in small pieces at the moment each is needed, so that it follows them instead of losing them.

**Why P1**: This is the core (D-fit-smaller-models.28).

**Acceptance Criteria**:

1. **PIECE-01**: The Pieces and the Trigger files SHALL each hold at most 1,100 words, an agent file SHALL hold at most 1,600 words, and the Pieces and agent files together SHALL hold at most 20,000 words.

   ```gherkin
   Scenario: PIECE-01.S1 the repository's skills fit the limits
     Given the skill and agent files of this repository
     When the word-budget test counts the words of every Piece, every Trigger file and every agent file
     Then no Piece and no Trigger file holds more than 1,100 words
     And no file under agents/ holds more than 1,600 words
     And the Pieces and the agent files together hold at most 20,000 words
   ```

   **Proof**: test

   ```gherkin
   Scenario: PIECE-01.S2 a Piece above its limit fails the check
     Given a skills tree in which one Piece holds 1,101 words
     When the word-budget check runs on that tree
     Then it fails and names that file with its word count
   ```

   **Proof**: test

2. **PIECE-02**: The last line of each Piece SHALL be a `Next:` line that names what follows (a Piece, or the end of the turn), and a Piece SHALL link no Markdown file under `skills/` or `agents/` other than a Piece named on its `Next:` line and Trigger files.

   ```gherkin
   Scenario: PIECE-02.S1 every Piece hands off and never points sideways
     Given the skill and agent files of this repository
     When the layout test reads every Piece
     Then the last non-empty line of each Piece starts with "Next:"
     And every link from a Piece to a Markdown file under skills/ or agents/ points to a Piece named on its "Next:" line or to a Trigger file
   ```

   **Proof**: test

3. **PIECE-03**: WHEN Execute starts a Task THEN the Main path SHALL have the agent open the per-Task Piece again.

   ```gherkin
   Scenario: PIECE-03.S1 the per-Task rules are re-read at every Task
     Given the final Pieces of Execute
     When a reader follows them from the start of Execute through two Tasks
     Then the instructions for working one Task are in one Piece
     And the step that starts each Task tells the agent to open that Piece again
   ```

   **Proof**: inspect

4. **PIECE-04**: Each template SHALL sit in the Piece that writes its artifact, and SHALL show only the sections every plan must have, with one line for each optional section saying when to add it.

   ```gherkin
   Scenario: PIECE-04.S1 templates are where they are used and show no filled optional section
     Given the final Pieces that write spec.md, design.md and tasks.md
     When a reader looks at each template
     Then each template is in the Piece whose step writes that file
     And Unchanged Behavior, Changes to Earlier Specs, Edge Cases, Goals, Success Criteria and References each appear as one line that says when to add the section
   ```

   **Proof**: inspect

5. **PIECE-05**: The workflow SHALL give each rule one home, a file that states it in full, and `SKILL.md` SHALL state only rules that apply in every phase.

   ```gherkin
   Scenario: PIECE-05.S1 five rules that used to be repeated have one home each
     Given the final skill and agent files of the workflow
     When the Verifier searches them for the Need rule, search before adding, Execution Approval, "only the human runs a review" and the rule on what a test fakes
     Then each of the five is stated in full in exactly one file, its home
     And any other file that repeats one of them holds only the sentences its own step acts on
     And every rule SKILL.md states applies in every phase
   ```

   **Proof**: inspect

6. **TRIG-01**: The parts a normal run does not need SHALL be Trigger files, and the Main path SHALL name each one in a single line that states its trigger.

   ```gherkin
   Scenario: TRIG-01.S1 nine parts are behind triggers
     Given the final skill files of the workflow
     When a reader looks for slicing and publishing Tickets, pause and resume, a teammate's plan as input, changes to earlier Specs, batch workers, research, the interactive walkthrough, faking in a test and a touched pre-existing test
     Then each of the nine is in a Trigger file
     And the Main path mentions each of them in one line that says when to open it
   ```

   **Proof**: inspect

7. **STOP-01**: WHEN the agent finishes the spec, the design or the tasks THEN the Main path SHALL have it present the artifact and end its turn.

   ```gherkin
   Scenario: STOP-01.S1 each planning phase ends the turn
     Given the final Pieces that close Specify, Design and Tasks
     When a reader reaches the end of each of the three
     Then each tells the agent to present the artifact and end its turn
     And none tells the agent to start the next phase before the user replies
   ```

   **Proof**: inspect

8. **SCOPE-01**: The workflow SHALL have two scopes, Small and Full, and one spec template for both, and the spec gate SHALL fail a spec with no acceptance criterion at either scope.

   ```gherkin
   Scenario: SCOPE-01.S1 a Full spec passes the spec gate
     Given a spec.md with a Grilling Record line, the line "**Scope**: Full", an Assumptions section, no Decisions table and no Requirement Traceability table
     When validate_spec.py runs on it
     Then it exits 0 with no error
   ```

   **Proof**: test

   ```gherkin
   Scenario: SCOPE-01.S2 a Full plan without a design is stopped before review
     Given a fixture repository with a Full-scope spec and a tasks.md for feature demo and no design.md
     When prep_review.py spec demo runs
     Then it stops and its message names design.md
   ```

   **Proof**: test

   ```gherkin
   Scenario: SCOPE-01.S3 the skills name two scopes and one template
     Given the final skill and agent files of the workflow
     When a reader looks for the scopes and the spec templates
     Then the only scopes named are Small and Full
     And there is one spec template
   ```

   **Proof**: inspect

   ```gherkin
   Scenario: SCOPE-01.S4 a spec with no acceptance criterion fails the spec gate
     Given a spec.md with the line "**Scope**: Small", the Problem Statement, Existing Capabilities, Standards and Assumptions sections, and no acceptance criterion with an ID
     When validate_spec.py runs on it
     Then it exits 1
     And its error says that no acceptance criteria with IDs were parsed
   ```

   **Proof**: test

**Independent Test**: Run the word-budget and layout tests on the repository, then read Specify's Pieces from the first to the stop after the spec.

---

### P1: The author gets each phase's facts from a script ⭐ MVP

**User Story**: As the user, I want the agent to be handed the facts a phase needs by a script, so that it cannot get them wrong or skip looking them up.

**Why P1**: It is the second half of the core, and the trial's false graphify claim, wrong skill path and skipped read rule were all lookups.

**Acceptance Criteria**:

1. **CTX-01**: WHEN the author runs the phase-start command for a phase and the paths the work touches THEN the script SHALL print whether graphify is installed and the graph was refreshed, the project's rule files, one line with the ID and title of every Decision that binds those paths, the legacy decision sources that exist, the skill's directory, and the Piece to open.

   ```gherkin
   Scenario: CTX-01.S1 the block holds the phase's facts
     Given a fixture repository with graphify installed, an AGENTS.md, a file docs/research/coding-standards.md, a file docs/adr/0001-postgres.md, an active Grilling Record that binds the project with Areas "src/" and holds D-demo.1 titled "Money is stored as integer cents", and another active record with Areas "docs/" that holds D-other.1
     When the phase-start command runs for the phase specify and the path src/billing/
     Then the output says graphify is installed and the graph was refreshed
     And it names AGENTS.md as a rule file and does not name docs/research/coding-standards.md
     And it holds one line with D-demo.1 and its title, and names the record that holds it
     And it does not hold D-other.1
     And it names docs/adr/ as a legacy decision source
     And it names the skill's directory and the first Piece of Specify
   ```

   **Proof**: test

2. **CTX-02**: IF graphify is not installed THEN the phase-start command SHALL print a line that starts with `STOP: graphify is not installed`, tell the agent to ask the user to install it, and exit with a non-zero code.

   ```gherkin
   Scenario: CTX-02.S1 missing graphify stops the phase
     Given a fixture repository and a PATH on which graphify is not found
     When the phase-start command runs for the phase specify
     Then its output holds a line that starts with "STOP: graphify is not installed"
     And the output tells the agent to ask the user to install it
     And the exit code is not 0
   ```

   **Proof**: test

3. **CTX-03**: WHEN the phase-start command runs for `execute` THEN the block SHALL say whether the feature has a Spec Review, and whether every Finding of the latest one has a Disposition.

   ```gherkin
   Scenario: CTX-03.S1 no Spec Review yet
     Given a fixture repository with a feature demo that has a spec.md and a tasks.md and no spec-review file
     When the phase-start command runs for the phase execute and the feature demo
     Then the block says that demo has no Spec Review yet
   ```

   **Proof**: test

   ```gherkin
   Scenario: CTX-03.S2 a Finding without a Disposition
     Given a fixture repository where demo's latest spec-review file has Finding SR1-F2 with the Disposition "_(pending)_"
     When the phase-start command runs for the phase execute and the feature demo
     Then the block names that review file and SR1-F2 as pending
   ```

   **Proof**: test

   ```gherkin
   Scenario: CTX-03.S3 every Finding decided
     Given a fixture repository where every Finding of demo's latest spec-review file has the Disposition accept or reject
     When the phase-start command runs for the phase execute and the feature demo
     Then the block names that review file and says every Finding has a Disposition
   ```

   **Proof**: test

4. **DISC-01**: The Piece that starts Specify and the Spec Reviewer's instructions SHALL each have the two discovery listings run.

   ```gherkin
   Scenario: DISC-01.S1 discovery runs at two fixed moments
     Given the final specify-1-start.md and agents/spec-reviewer.md
     When a reader looks in each for the two fd listings of the repository
     Then each tells its reader to run both listings and to name any planning material from another flow that bears on the work
     And no other Piece and no other agent file tells its reader to run them
   ```

   **Proof**: inspect

5. **CTX-04**: WHEN the phase-start command runs for a feature whose Grilling Record is a draft THEN the block SHALL name that record and say that it is a draft to resume.

   ```gherkin
   Scenario: CTX-04.S1 a draft record is named
     Given a fixture repository where .specs/decisions/draft-demo.md has the header lines "Specs: demo" and "Status: draft" and no row in summary.md
     When the phase-start command runs for the phase specify and the feature demo
     Then the block's Feature record line names .specs/decisions/draft-demo.md
     And it says the record is a draft to resume
   ```

   **Proof**: test

6. **CTX-05**: WHEN the phase-start command runs for some paths THEN the block SHALL name the root `docs/adr/` and each nested `docs/adr/` whose parent folder overlaps those paths, and no other `docs/adr/` folder.

   ```gherkin
   Scenario: CTX-05.S1 a nested docs/adr is listed only for the paths it governs
     Given a fixture repository with docs/adr/0001-postgres.md, src/billing/docs/adr/0002-cents.md and tests/fixtures/case/docs/adr/0003-sample.md
     When the phase-start command runs for the phase specify and the path src/billing/
     Then the block names docs/adr/ and src/billing/docs/adr/ as legacy decision sources
     And it does not name tests/fixtures/case/docs/adr/
   ```

   **Proof**: test

   ```gherkin
   Scenario: CTX-05.S2 a path that contains a nested docs/adr's folder lists it
     Given a fixture repository with docs/adr/0001-postgres.md, src/billing/docs/adr/0002-cents.md and tests/fixtures/case/docs/adr/0003-sample.md
     When the phase-start command runs for the phase specify and the path src/
     Then the block names docs/adr/ and src/billing/docs/adr/ as legacy decision sources
     And it does not name tests/fixtures/case/docs/adr/
   ```

   **Proof**: test

7. **CTX-06**: WHEN the phase-start command runs for a feature THEN the block SHALL print each Decision of the feature's own record once, with its Choice, and not among the binding Decisions.

   ```gherkin
   Scenario: CTX-06.S1 a feature's own Decisions are printed once
     Given a fixture repository where feature demo's active Grilling Record binds the project with Areas "src/" and holds D-demo.1 with the Choice "money is stored as integer cents"
     When the phase-start command runs for the phase design and the feature demo
     Then exactly one line of the block holds D-demo.1
     And that line holds its Choice
   ```

   **Proof**: test

**Independent Test**: Run the phase-start command in this repository for Specify and for Execute and read the two blocks.

---

### P1: The agents that check the work have fixed instructions ⭐ MVP

**User Story**: As the user, I want the Verifier and both reviewers to get their instructions from a fixed source, so that the agent being checked never writes its checker's prompt.

**Why P1**: In the trial the checked agent wrote both the reviewer's and the Verifier's prompt (D-fit-smaller-models.8).

**Acceptance Criteria**:

1. **AGENT-01**: WHEN `install.sh` runs THEN it SHALL render a Verifier agent that cannot start sub-agents for Claude Code and for opencode, and SHALL render all three agents for omp.

   ```gherkin
   Scenario: AGENT-01.S1 the Verifier is rendered for both harnesses
     Given an empty Claude config folder and an existing OPENCODE_CONFIG_DIR
     When install.sh runs
     Then agents/verifier.md exists in both config folders
     And the Claude Code file's disallowedTools line holds Edit, NotebookEdit and Agent
     And the opencode file holds the permissions rule that denies subagent
   ```

   **Proof**: test

   ```gherkin
   Scenario: AGENT-01.S2 omp gets the three agents
     Given an empty Claude config folder and an existing omp agent folder named by PI_CODING_AGENT_DIR
     When install.sh runs
     Then agents/spec-reviewer.md, agents/change-reviewer.md and agents/verifier.md exist in the omp agent folder
     And each starts with a header that holds name, description and a tools list with no editing tool, and no spawns line
   ```

   **Proof**: test

2. **AGENT-02**: WHEN the main agent prepares a verification THEN a script SHALL print the Verifier's context: the feature, its plan files, its Grilling Record, the diff base, and the number of faults to inject, which is three, or five when the feature is named critical.

   ```gherkin
   Scenario: AGENT-02.S1 the Verifier's context comes from the script
     Given a fixture repository with a feature demo whose Tasks are all committed
     When the verification-context command runs for demo
     Then the output names demo's spec.md and tasks.md and its Grilling Record
     And it names the commit the Change is diffed against
     And it holds the line "Faults to inject: 3"
   ```

   **Proof**: test

   ```gherkin
   Scenario: AGENT-02.S2 a critical feature gets five faults
     Given a fixture repository with a feature demo whose Tasks are all committed
     When the verification-context command runs for demo with --critical
     Then the output holds the line "Faults to inject: 5"
   ```

   **Proof**: test

   ```gherkin
   Scenario: AGENT-02.S3 the context lists the Verifier's exact commands
     Given a fixture repository with a feature demo whose Tasks are all committed
     When the verification-context command runs for demo
     Then its Commands list holds the Scenario check for demo with --since and the diff base
     And it holds the Scenario check with --all
   ```

   **Proof**: test

3. **AGENT-03**: IF the harness offers no agent of the type a skill names THEN that skill SHALL tell the agent to stop and tell the user.

   ```gherkin
   Scenario: AGENT-03.S1 a missing agent type stops the skill
     Given the final spec-review and code-review skills and the Piece that closes Execute
     When a reader looks in each for what to do when the named agent type does not exist
     Then each says to stop and tell the user
     And none allows another agent type or a prompt written by the main agent
   ```

   **Proof**: inspect

4. **AGENT-04**: The Verifier's instructions SHALL have it write its report and no other file, and SHALL hold no code-quality tick table.

   ```gherkin
   Scenario: AGENT-04.S1 the Verifier proves Scenarios and writes one file
     Given the final agents/verifier.md
     When a reader looks for what the Verifier writes and what it judges
     Then the only file it is told to write is the feature's validation.md
     And it holds no table of code-quality checks to tick
   ```

   **Proof**: inspect

**Independent Test**: Run `install.sh` against a throwaway config folder and read the rendered `verifier.md`; run the verification-context command for a finished feature.

---

### P1: The completion gate cannot be talked past ⭐ MVP

**User Story**: As the user, I want the completion gate to decide from what it checks itself, so that a report that says the wrong thing cannot pass a feature.

**Why P1**: The gate passed a report that says "Not Ready", and the trial's Verifier waived 34 cross-feature errors.

**Acceptance Criteria**:

1. **GATE-01**: IF the Verifier's report does not state a pass on its verdict line THEN `validate_state.py` SHALL fail the feature.

   ```gherkin
   Scenario: GATE-01.S1 "Not Ready" beside a passing sensor line fails
     Given a feature whose validation.md has a GAP row, the line "**Overall**: ❌ Not Ready" and a sensor result line that says PASS
     When validate_state.py runs for that feature
     Then it exits with a non-zero code
     And its output says the report's verdict is not a pass
   ```

   **Proof**: test

   ```gherkin
   Scenario: GATE-01.S2 a report with no sensor result fails
     Given a feature with a test Scenario, whose validation.md states a pass on its verdict line and has no sensor result line
     When validate_state.py runs for that feature
     Then it exits with a non-zero code
     And its output says the sensor result is missing
   ```

   **Proof**: test

   ```gherkin
   Scenario: GATE-01.S3 a complete passing report passes
     Given a feature whose validation.md has the line "**Verdict**: PASS", a sensor result line, the independent-Verifier line and file:line evidence, and whose test Scenarios all have their tests
     When validate_state.py runs for that feature
     Then it exits 0
   ```

   **Proof**: test

   ```gherkin
   Scenario: GATE-01.S4 a report with no verdict line fails
     Given a feature whose validation.md has a sensor result line, the independent-Verifier line and file:line evidence, and neither a "**Verdict**:" line nor an "**Overall**:" line
     When validate_state.py runs for that feature
     Then it exits with a non-zero code
     And its output says the report has no verdict line
   ```

   **Proof**: test

2. **GATE-02**: WHEN `validate_state.py` checks a feature THEN it SHALL run the Scenario check for that feature and for every feature, and fail when either fails.

   ```gherkin
   Scenario: GATE-02.S1 another feature's unproven Scenario fails the gate
     Given a fixture repository with features alpha and beta, where alpha's report is a complete pass and beta has a test Scenario BETA-01.S1 with no test
     When validate_state.py runs for alpha
     Then it exits with a non-zero code
     And its output names BETA-01.S1 of feature beta
   ```

   **Proof**: test

   ```gherkin
   Scenario: GATE-02.S2 the feature's own unproven Scenario fails the gate
     Given a fixture repository with feature alpha, whose report says PASS on its verdict line and marks its inspect Scenario ALPHA-01.S1 as GAP
     When validate_state.py runs for alpha
     Then it exits with a non-zero code
     And its output names ALPHA-01.S1
   ```

   **Proof**: test

   **Changed**: 2026-12-17 by fit-smaller-models (verification round 1, VR1-1): the Given was a `test` Scenario with no test, which the check across every feature also reports. It is now the case that only the feature's own check catches.

**Independent Test**: Run `validate_state.py` on the three report cases under `docs/research/skill-audit/validate-state-cases/`.

---

### P1: A failed verification goes to the user item by item ⭐ MVP

**User Story**: As the user, I want every item that failed verification written down and then put to me one at a time, so that I decide whether the code or the plan is wrong before anything is fixed.

**Why P1**: D-fit-smaller-models.23.

**Acceptance Criteria**:

1. **FAIL-01**: The Verifier's report template SHALL have one section that lists every failed item with its evidence.

   ```gherkin
   Scenario: FAIL-01.S1 the report has one place for failed items
     Given the final report template in agents/verifier.md
     When a reader looks for where failed items go
     Then one section lists them, each with the Scenario or check that failed and its file:line evidence
     And the Verifier is told to finish its whole run before writing that section
   ```

   **Proof**: inspect

2. **FAIL-02**: WHEN a verification fails THEN the Main path SHALL have the agent put the failed items to the user one per turn, record each decision in the Grilling Record, and plan a fix Ticket only after the last decision.

   ```gherkin
   Scenario: FAIL-02.S1 no fix is planned before the user has decided every item
     Given the final Piece that follows verification
     When a reader follows it for a report with three failed items
     Then the agent asks about one item per turn, with the options "fix the Change" and "change the Spec"
     And each decision is written into the Grilling Record's Session path
     And the fix Ticket is planned after the third decision and built only on the user's go-ahead
     And no instruction lets a fix round run without the user
   ```

   **Proof**: inspect

3. **FAIL-03**: WHEN the Verification context is built for a feature that has a Verifier report and whose last Ticket is a fix Ticket THEN it SHALL say the round is a re-verification, name each fix Task with what it fixes and the Scenarios it names, and tell the Verifier to plant no new fault.

   ```gherkin
   Scenario: FAIL-03.S1 the context says a round is a re-verification
     Given a fixture repository with a feature demo that has a validation.md, and whose last Ticket K2 lists one Task T3 with the fields "Fixes: CR1-F1" and "Scenarios: DEMO-01.S1"
     When the verification-context command runs for demo
     Then its output holds a line that says the round is a re-verification of K2 and names the report .specs/features/demo/validation.md
     And it holds a line that names T3, CR1-F1 and DEMO-01.S1
     And its faults line says to plant no new fault
   ```

   **Proof**: test

4. **FAIL-04**: The Verifier's instructions SHALL have a re-verification round check only the failed items of the report it starts from, the Scenarios the fix Tasks name and the gates, plant no new fault and keep the rows it did not check, and the Main path SHALL leave a failed report in place for that round.

   ```gherkin
   Scenario: FAIL-04.S1 a re-verification round checks only the fixes
     Given the final agents/verifier.md and execute-3-verify.md
     When a reader follows a round whose context says it is a re-verification
     Then the Verifier is told to check only the failed items of the report it starts from, the Scenarios the context's fix Tasks name, the Tasks, the gate and the Scenario commands
     And to plant no new fault, re-planting only a surviving fault that the report lists as a failed item
     And to keep the rows of the Scenarios it did not check
     And execute-3-verify.md tells the agent to leave a failed report in place for the next round
   ```

   **Proof**: inspect

**Independent Test**: Read the Piece that follows verification against a report with failed items.

---

### P1: Reviews check every Outcome and can run without SonarQube ⭐ MVP

**User Story**: As the user, I want the reviewers to check the outcomes I named, and I want to choose what happens when SonarQube is not connected.

**Why P1**: D-fit-smaller-models.13 and .24.

**Acceptance Criteria**:

1. **REV-01**: The instructions of both reviewers SHALL check use of libraries and frameworks, low coupling, and minimal change, each under one of the nine dimensions.

   ```gherkin
   Scenario: REV-01.S1 three Outcomes get a check
     Given the final agents/spec-reviewer.md and agents/change-reviewer.md
     When a reader looks in each for checks of library and framework use, coupling, and minimal change
     Then each file has a check for each of the three, under one of the nine dimensions
     And the dimension table still has nine rows
   ```

   **Proof**: inspect

2. **REV-02**: WHEN review prep runs for a Change THEN the Review context SHALL list the files the Change touched that no Task's `Where` names, leaving out files under `.specs/` and files under a folder that a `Where` names.

   ```gherkin
   Scenario: REV-02.S1 files outside every Task are listed for the reviewer
     Given a fixture repository where feature demo's Tasks name src/a.py, tests/test_a.py and the folder tests/fixtures/, and the commits since the base changed src/a.py, src/b.py, tests/fixtures/case/spec.md and .specs/features/demo/tasks.md
     When prep_review.py change demo runs
     Then the Review context names src/b.py as changed outside every Task
     And it names none of the other three files there
   ```

   **Proof**: test

3. **REV-03**: WHEN review prep runs THEN the Review context SHALL hold one line with the ID and title of every Decision that binds the paths under review, and the legacy decision sources that exist.

   ```gherkin
   Scenario: REV-03.S1 the reviewer is handed the binding Decisions
     Given a fixture repository with a feature demo whose plan touches src/, a file docs/adr/0001-postgres.md, an active Grilling Record that binds the project with Areas "src/" and holds D-rules.1 titled "Money is stored as integer cents", and another active record with Areas "docs/" that holds D-other.1
     When prep_review.py spec demo runs
     Then the Review context holds one line with D-rules.1 and its title
     And it does not hold D-other.1
     And it names docs/adr/ as a legacy decision source
   ```

   **Proof**: test

   ```gherkin
   Scenario: REV-03.S2 the Change Reviewer is handed the binding Decisions
     Given a fixture repository where the commits since the base changed src/a.py and src/b.py of feature demo, with an active Grilling Record that binds the project with Areas "src/" and holds D-rules.1 titled "Money is stored as integer cents", and another active record with Areas "docs/" that holds D-other.1
     When prep_review.py change demo runs
     Then the Review context holds one line with D-rules.1 and its title
     And it does not hold D-other.1
   ```

   **Proof**: test

   ```gherkin
   Scenario: REV-03.S3 the review of a teammate's plan is handed the binding Decisions
     Given a fixture repository with a committed docs/rfcs/042-billing.md, an active Grilling Record that binds the project with Areas "docs/" and holds D-other.1 titled "Docs use short sentences", and another active record with Areas "src/" that holds D-rules.1
     When prep_review.py spec docs/rfcs/042-billing.md runs
     Then the Review context holds one line with D-other.1 and its title
     And it does not hold D-rules.1
   ```

   **Proof**: test

4. **REV-04**: WHEN the user rejects a Finding for a reason that is a rule for the future THEN the Main path SHALL have the agent record that rule as a Decision under the record's `## Review` section.

   ```gherkin
   Scenario: REV-04.S1 a standing reason becomes a Decision
     Given the final Piece that follows a review
     When a reader follows it for a Finding the user rejected with the reason "this repository requires the real graphify in its tests"
     Then the agent is told to write that rule as a Decision under the Grilling Record's Review section, citing the Finding
     And a rejection whose reason holds only for this plan leaves only its Disposition
   ```

   **Proof**: inspect

5. **SONAR-01**: IF SonarQube is not connected WHEN the user runs `/code-review` THEN the skill SHALL have the agent ask the user whether to fix the connection or to run without SonarQube.

   ```gherkin
   Scenario: SONAR-01.S1 the user chooses what happens without SonarQube
     Given the final code-review skill
     When a reader follows it with no SonarQube tool available
     Then the agent asks the user to choose between fixing the connection and running without SonarQube
     And the review starts without SonarQube only after the user chooses that
   ```

   **Proof**: inspect

6. **SONAR-02**: WHEN the user chooses to run without SonarQube THEN the Review context SHALL say that the Sonar evidence is missing.

   ```gherkin
   Scenario: SONAR-02.S1 the context says the Sonar evidence is missing
     Given a fixture repository with a verified feature demo
     When prep_review.py change demo --no-sonar runs
     Then the Review context holds a line that says the SonarQube evidence is missing by the user's choice
   ```

   **Proof**: test

   ```gherkin
   Scenario: SONAR-02.S2 the Change Reviewer reports the gap instead of stopping
     Given the final agents/change-reviewer.md
     When a reader follows it for a context that says the SonarQube evidence is missing
     Then the reviewer is told to review without SonarQube and to say so in its report
     And it is told to stop only when no SonarQube tool is available and the context does not carry that line
   ```

   **Proof**: inspect

**Independent Test**: Run `prep_review.py change` with and without `--no-sonar` on a finished feature and compare the two contexts.

---

### P1: What serves no Outcome is gone ⭐ MVP

**User Story**: As the user, I want the parts of the skills that serve nothing to be removed, so that the model does not spend reading or effort on them.

**Why P1**: D-fit-smaller-models.11, .14 and .25.

**Acceptance Criteria**:

1. **GONE-01**: The workflow's skills, agents and scripts SHALL hold no step that loads or writes a Lesson.

   ```gherkin
   Scenario: GONE-01.S1 nothing loads or writes a Lesson
     Given the final skill, agent and script files of the workflow
     When the Verifier looks for the Lessons layer
     Then lessons.py and lessons.md do not exist
     And no Piece, Trigger file, agent file or script has a step that loads or writes a Lesson
   ```

   **Proof**: inspect

   ```gherkin
   Scenario: GONE-01.S2 the one general rule is kept where Scenarios are written
     Given the final Piece that writes Scenarios
     When a reader looks for the rule on the clauses of a criterion
     Then it says every clause of a criterion gets a Then step in some Scenario
   ```

   **Proof**: inspect

2. **GONE-02**: The templates and the Pieces SHALL hold no field or section that nothing reads, and the two dead reference files SHALL not exist.

   ```gherkin
   Scenario: GONE-02.S1 unread fields and dead references are gone
     Given the final skill files of the workflow
     When a reader looks for the spec's Decisions table, the Requirement Traceability table, the Execution Plan diagram, the "Depends on" fields, the Status lines of design.md and tasks.md, the "Test count" boxes, the Phase Execution Map, the Granularity Check, the Diagram Cross-Check, the Co-location table and the Tips sections
     Then none of them is in any template or Piece
     And context-limits.md and code-analysis.md do not exist
   ```

   **Proof**: inspect

   ```gherkin
   Scenario: GONE-02.S2 a task plan without the diagram passes the tasks gate
     Given a tasks.md with no Execution Plan section and no "Depends on" field, whose Tasks are listed under their Tickets
     When validate_tasks.py runs on it
     Then it exits 0 with no error
   ```

   **Proof**: test

3. **RETIRE-01**: WHEN this feature is built THEN every `inspect` Scenario of `integrate-skills`, `adopt-sdd-ideas` and `prevent-overengineering` SHALL carry `**Proof**: retired` and a `Changed` line, except the four that `## Changes to Earlier Specs` lists as still true.

   ```gherkin
   Scenario: RETIRE-01.S1 the earlier text-pinning Scenarios are retired
     Given the three earlier specs after this feature's Tasks
     When the Verifier reads every Scenario in them whose proof was inspect before this feature
     Then each carries "**Proof**: retired" followed by a Changed line that names fit-smaller-models, except READ-04.S1 of integrate-skills and FIX-23.S1, FIX-24.S1 and AUD-14.S1 of prevent-overengineering
     And those four still carry "**Proof**: inspect"
     And validate_spec.py reports no error on any of the three specs
   ```

   **Proof**: inspect

**Independent Test**: Run the layout test, then run `validate_spec.py` on the three earlier specs.

---

### P1: The rules the audits found in conflict say one thing ⭐ MVP

**User Story**: As the user, I want each rule the audits found written two ways to say one thing, so that the model is never left to pick.

**Why P1**: D-fit-smaller-models.18, .20, .22, .26, .30, .36, .38 and .40.

**Acceptance Criteria**:

1. **RULE-01**: The skills SHALL state one rule on changing a Decision: the agent may change a Decision it made, with a `Changed` line and a mention in its summary, and a Decision the user made changes only when the user says so.

   ```gherkin
   Scenario: RULE-01.S1 one rule on who changes a Decision
     Given the final skill and agent files of the workflow
     When the Verifier searches them for who may change a Decision
     Then one file states that the agent may change a Decision marked "Decided by: agent", with a Changed line and a mention in its summary
     And it states that a Decision marked "Decided by: user" changes only when the user says so
     And no file says that only the user changes any Decision
   ```

   **Proof**: inspect

2. **RULE-02**: WHEN a diagnosis hands off to Specify THEN `diagnosing-bugs` SHALL have the agent commit the repro as a red test that carries its Given/When/Then and a comment naming the production issue.

   ```gherkin
   Scenario: RULE-02.S1 the repro is committed as a Scenario
     Given the final skills/diagnosing-bugs/SKILL.md
     When a reader follows the hand-off to Specify
     Then the agent commits the red test in a commit of its own, with the Given/When/Then of the violated expectation and a comment naming the production issue
     And nothing tells the agent to leave the repro uncommitted
     And Specify is told to copy that Scenario into the fix's Spec
   ```

   **Proof**: inspect

3. **RULE-03**: The 43 rewritten files SHALL hold none of the contradictions the per-file audit rated high confidence.

   ```gherkin
   Scenario: RULE-03.S1 the high-confidence contradictions are settled
     Given design.md's list of the contradictions the per-file audit rated high confidence in the 43 rewritten files, each with the side that wins
     When the Verifier reads the final files at the rule each row names
     Then in every row the losing statement is gone or says what the winning side says
   ```

   **Proof**: inspect

4. **RULE-04**: The Change SHALL fix the high-confidence contradictions in `caveman`, `escrita-natural`, `research` and `resolving-merge-conflicts`, and SHALL change nothing else in those four skills.

   ```gherkin
   Scenario: RULE-04.S1 the unrelated skills change only where they contradicted
     Given design.md's list of the high-confidence contradictions in the four unrelated skills
     When the Verifier reads the diff of those skills' files
     Then every row's losing statement is gone or says what the winning side says
     And every changed passage belongs to a row of that list
   ```

   **Proof**: inspect

5. **RULE-05**: The workflow's skill files SHALL name the skill's directory with the `{{SPEC_DRIVEN_DIR}}` token.

   ```gherkin
   Scenario: RULE-05.S1 no file asks the model to resolve the skill's path
     Given the skill and agent files of this repository
     When the layout test searches the workflow's skills and the agents
     Then no file holds the text "<skill-dir>"
   ```

   **Proof**: test

6. **RULE-06**: WHEN a Task's `Where` names one code file and its test file THEN `validate_tasks.py` SHALL give no warning for that Task.

   ```gherkin
   Scenario: RULE-06.S1 a code file with its test file is not a smell
     Given a tasks.md in which Task T1's Where names src/a.py and tests/test_a.py
     When validate_tasks.py runs on it
     Then it gives no warning about T1's Where
   ```

   **Proof**: test

   ```gherkin
   Scenario: RULE-06.S2 two code files still warn
     Given a tasks.md in which Task T1's Where names src/a.py and src/b.py
     When validate_tasks.py runs on it
     Then it warns that T1's Where names more than one code file
   ```

   **Proof**: test

7. **NEIGH-01**: The 15 files of `diagnosing-bugs`, `codebase-design`, `improve-codebase-architecture`, `grill-with-docs`, `prototype` and `setup-spec-driven` SHALL together hold at most 7,500 words when this feature is verified.

   ```gherkin
   Scenario: NEIGH-01.S1 the neighboring skills were shortened
     Given the final Markdown files of the six neighboring skills
     When the Verifier counts their words
     Then together they hold at most 7,500 words
   ```

   **Proof**: inspect

8. **RULE-07**: The grilling skill SHALL have the agent call out a term that conflicts with the glossary, test a concept's boundary with a concrete case when that boundary bears on the purpose or on a hard-to-reverse decision, and check what the user says against the code.

   ```gherkin
   Scenario: RULE-07.S1 the grill challenges words, boundaries and claims
     Given the final skills/grilling/SKILL.md
     When a reader looks for what the agent does with the user's words during a grill
     Then the agent is told to call out a term that conflicts with CONTEXT.md and ask which meaning holds
     And to test a concept's boundary with a concrete case only when the boundary bears on the purpose or on a hard-to-reverse decision
     And to check a statement about how something works against the code and surface a contradiction
   ```

   **Proof**: inspect

9. **RULE-08**: WHEN a Task names a `test` Scenario THEN the Main path SHALL have the Scenario check run in that Task's gate, whatever the gate's level.

   ```gherkin
   Scenario: RULE-08.S1 the Scenario check runs at a Quick gate too
     Given the final execute-2-task.md and tasks-1-plan.md
     When a reader follows a Task that names a test Scenario and has a Quick gate
     Then the agent is told to run validate_scenarios.py with --only, the Task's test Scenario IDs and --since HEAD
     And the same is said for a Task with a Full gate
   ```

   **Proof**: inspect

10. **ORDER-01**: WHEN Tasks are planned THEN the Main path SHALL have the agent check, for every Scenario, that the behavior its steps need is built by the Task that names it or by an earlier Task.

   ```gherkin
   Scenario: ORDER-01.S1 the plan is checked against its Scenarios
     Given the final Piece that plans Tasks
     When a reader follows it for a Scenario of a delete Task whose last step runs a search that a later Task builds
     Then the agent is told to check every step of each Scenario against the Tasks before it
     And to move the Task, or the Scenario's step, when a later Task builds what the step needs
   ```

   **Proof**: inspect

**Independent Test**: Run the word-budget and layout tests, and read the hand-off section of `diagnosing-bugs`.

---

### P1: The shrink is tried on the smaller model ⭐ MVP

**User Story**: As the user, I want the rewritten skills run once by GLM 5.3 Flash on opencode, so that I see which of the first trial's mistakes came back.

**Why P1**: D-fit-smaller-models.16.

**Acceptance Criteria**:

1. **TRIAL-01**: WHEN the other Tasks are done THEN the first trial's request SHALL be run with GLM 5.3 Flash on opencode twice, once with the skills as they were before this feature and once with the new skills, and a report SHALL say for each mistake of the first trial whether it occurred in each run.

   ```gherkin
   Scenario: TRIAL-01.S1 the second trial is reported mistake by mistake
     Given docs/research/small-model-trial-2.md
     When a reader looks at how the run was made and what it found
     Then it says both runs used GLM 5.3 Flash on opencode, a fresh clone of the same project and a throwaway config folder
     And it has one row for each of the 13 mistakes of the first trial, saying for the baseline run and for the run with the new skills whether the mistake occurred, with evidence
     And it names the folder where the sessions of both runs are saved
     And it lists the mistakes that occurred with the new skills as items for the user to decide
   ```

   **Proof**: inspect

2. **DOC-01**: The README SHALL describe the workflow as this feature leaves it.

   ```gherkin
   Scenario: DOC-01.S1 the README matches the skills
     Given the final README.md
     When a reader compares it with the final skills and scripts
     Then it names two scopes, Small and Full
     And it describes Pieces, Trigger files, the phase-start command and the Verifier agent
     And it does not describe a Lessons layer
   ```

   **Proof**: inspect

**Independent Test**: Read the second trial's report beside the first.

---

## Unchanged Behavior

The grill settled that plans and reports written before this change must keep passing the gates (D-fit-smaller-models.17).

1. **KEEP-01**: WHEN `validate_state.py` checks a feature whose report was written before this change and says `**Overall**: ✅ Ready` THE system SHALL CONTINUE TO pass it.

   ```gherkin
   Scenario: KEEP-01.S1 an old passing report still passes
     Given a feature whose validation.md has no "**Verdict**:" line, says "**Overall**: ✅ Ready", has a sensor result line, the independent-Verifier line and file:line evidence, and whose test Scenarios all have their tests
     When validate_state.py runs for that feature
     Then it exits 0
   ```

   **Proof**: test

2. **KEEP-02**: WHEN `validate_spec.py` or `validate_tasks.py` checks a plan written before this change THE system SHALL CONTINUE TO pass it.

   ```gherkin
   Scenario: KEEP-02.S1 an old spec still passes the spec gate
     Given a spec.md with the line "**Scope**: Large" and a Requirement Traceability table that has a Status column
     When validate_spec.py runs on it
     Then it exits 0 with no error
   ```

   **Proof**: test

   ```gherkin
   Scenario: KEEP-02.S2 an old task plan still passes the tasks gate
     Given a tasks.md with a "**Status**: Draft" line, a Phase Execution Map and the three check tables of the old template
     When validate_tasks.py runs on it
     Then it exits 0 with no error
   ```

   **Proof**: test

---

## Changes to Earlier Specs

The first three rows each retire a named group of Scenarios, which is the exception D-fit-smaller-models.11 makes to the one-row-per-Scenario form. The files those Scenarios were proven on are rewritten into Pieces and Trigger files, so their PASS rows cite text that no longer exists; this feature states structure and behavior instead.

| ID | New text or `retired` | Reason |
| --- | --- | --- |
| `integrate-skills`: every `inspect` Scenario except READ-04.S1 (49 Scenarios) | `retired` | The skill files they were proven on are rewritten (D-fit-smaller-models.11). READ-04.S1 is about `install.sh`, which keeps its `fd` warning, so it stays |
| `adopt-sdd-ideas`: every `inspect` Scenario (19 Scenarios) | `retired` | The same reason. DOC-02.S1 is about the README, which DOC-01 of this feature rewrites |
| `prevent-overengineering`: every `inspect` Scenario except FIX-23.S1, FIX-24.S1 and AUD-14.S1 (91 Scenarios) | `retired` | The same reason. The three exceptions are about `CONTEXT.md`'s sections and two of its terms, and about the README naming two records, all of which stay true. FIX-09.S1 and AUD-26.S1 are retired: the first has `CONTEXT.md` point at `standards.md`, which is deleted, and the second pins README text that DOC-01 rewrites |
| `integrate-skills` GRILL-05 | IF a native spec has neither an `## Assumptions` section nor a `## Decisions & Assumptions` section THEN `validate_spec.py` SHALL exit 1 and name both section names, at every scope. | A new spec keeps an Assumptions section and no Decisions table (D-fit-smaller-models.42). Its Scenarios GRILL-05.S1 and GRILL-05.S2 keep their text: each spec in them has neither section, and the output still names "Decisions & Assumptions" |

---

## Requirement Traceability

Each Acceptance Criterion's ID gets a row, tracked across design, tasks, and validation.

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ------ | ------- |
| PIECE-01 | P1: A smaller model reads the Main path one Piece at a time | T1, T23, T31 | Implementing |
| PIECE-02 | P1: A smaller model reads the Main path one Piece at a time | T31 | Implementing |
| PIECE-03 | P1: A smaller model reads the Main path one Piece at a time | T26 | Implementing |
| PIECE-04 | P1: A smaller model reads the Main path one Piece at a time | T20, T21 | Implementing |
| PIECE-05 | P1: A smaller model reads the Main path one Piece at a time | T14, T25, T28, T31, T57 | In Tasks |
| TRIG-01 | P1: A smaller model reads the Main path one Piece at a time | T31 | Implementing |
| STOP-01 | P1: A smaller model reads the Main path one Piece at a time | T21 | Implementing |
| SCOPE-01 | P1: A smaller model reads the Main path one Piece at a time | T7, T8, T46, T31 | Implementing |
| CTX-01 | P1: The author gets each phase's facts from a script | T2, T3 | Implementing |
| CTX-02 | P1: The author gets each phase's facts from a script | T4 | Implementing |
| CTX-03 | P1: The author gets each phase's facts from a script | T44 | Implementing |
| DISC-01 | P1: The author gets each phase's facts from a script | T19 | Implementing |
| CTX-04 | P1: The author gets each phase's facts from a script | T47 | Implementing |
| CTX-05 | P1: The author gets each phase's facts from a script | T48, T56 | Implementing |
| CTX-06 | P1: The author gets each phase's facts from a script | T49 | Implementing |
| AGENT-01 | P1: The agents that check the work have fixed instructions | T15, T16 | Implementing |
| AGENT-02 | P1: The agents that check the work have fixed instructions | T10, T50 | Implementing |
| AGENT-03 | P1: The agents that check the work have fixed instructions | T29 | Implementing |
| AGENT-04 | P1: The agents that check the work have fixed instructions | T15 | Implementing |
| GATE-01 | P1: The completion gate cannot be talked past | T5, T55 | Implementing |
| GATE-02 | P1: The completion gate cannot be talked past | T6, T54 | Implementing |
| FAIL-01 | P1: A failed verification goes to the user item by item | T15 | Implementing |
| FAIL-02 | P1: A failed verification goes to the user item by item | T27 | Implementing |
| FAIL-03 | P1: A failed verification goes to the user item by item | T60 | In Tasks |
| FAIL-04 | P1: A failed verification goes to the user item by item | T61 | In Tasks |
| REV-01 | P1: Reviews check every Outcome and can run without SonarQube | T17, T18 | Implementing |
| REV-02 | P1: Reviews check every Outcome and can run without SonarQube | T11 | Implementing |
| REV-03 | P1: Reviews check every Outcome and can run without SonarQube | T13, T58, T59 | In Tasks |
| REV-04 | P1: Reviews check every Outcome and can run without SonarQube | T22 | Implementing |
| SONAR-01 | P1: Reviews check every Outcome and can run without SonarQube | T29 | Implementing |
| SONAR-02 | P1: Reviews check every Outcome and can run without SonarQube | T12, T18 | Implementing |
| GONE-01 | P1: What serves no Outcome is gone | T19, T30 | Implementing |
| GONE-02 | P1: What serves no Outcome is gone | T9, T31 | Implementing |
| RETIRE-01 | P1: What serves no Outcome is gone | T39, T40, T41 | Implementing |
| RULE-01 | P1: The rules the audits found in conflict say one thing | T24 | Implementing |
| RULE-02 | P1: The rules the audits found in conflict say one thing | T32 | Implementing |
| RULE-03 | P1: The rules the audits found in conflict say one thing | T33, T34, T35, T36, T37 | Implementing |
| RULE-04 | P1: The rules the audits found in conflict say one thing | T38 | Implementing |
| RULE-05 | P1: The rules the audits found in conflict say one thing | T31 | Implementing |
| RULE-06 | P1: The rules the audits found in conflict say one thing | T9 | Implementing |
| NEIGH-01 | P1: The rules the audits found in conflict say one thing | T37 | Implementing |
| RULE-07 | P1: The rules the audits found in conflict say one thing | T51 | Implementing |
| RULE-08 | P1: The rules the audits found in conflict say one thing | T52 | Implementing |
| ORDER-01 | P1: The rules the audits found in conflict say one thing | T21 | Implementing |
| TRIAL-01 | P1: The shrink is tried on the smaller model | T45, T43 | Implementing |
| DOC-01 | P1: The shrink is tried on the smaller model | T42 | Implementing |
| KEEP-01 | Unchanged behavior | T5 | Implementing |
| KEEP-02 | Unchanged behavior | T7, T9 | Implementing |

**ID format:** `[CATEGORY]-[NUMBER]` (`PIECE-NN`, `TRIG-NN`, `STOP-NN`, `SCOPE-NN`, `CTX-NN`, `DISC-NN`, `AGENT-NN`, `GATE-NN`, `FAIL-NN`, `REV-NN`, `SONAR-NN`, `GONE-NN`, `RETIRE-NN`, `RULE-NN`, `NEIGH-NN`, `ORDER-NN`, `TRIAL-NN`, `DOC-NN`, `KEEP-NN`)

**Status values:** Pending → In Design → In Tasks → Implementing → Verified

**Coverage:** 48 total, 48 mapped to tasks, 0 unmapped
