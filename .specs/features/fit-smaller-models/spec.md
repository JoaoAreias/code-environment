# Fit Smaller Models Specification

**Scope**: Large

**Grilling Record**: [`.specs/decisions/fit-smaller-models.md`](../../decisions/fit-smaller-models.md)

## Problem Statement

The workflow's skills have grown to 56,224 words in 28 files, and a smaller model cannot follow them: in a recorded run, GLM 5.3 Flash read about 33,000 words, never opened two files it was told to follow, and broke 13 rules that exist only as prose. The purpose is that a smaller model does quality work the way the skills intend, judged by five lenses (domain modeling, the questions, the design, the tests, conventions; D-fit-smaller-models.64). Skills small and simple enough for it to follow are the means, and what serves the eleven **Outcomes** stays protected. The core is the **Main path**, cut into **Pieces**, together with the script that hands each phase its facts.

## Existing Capabilities

- `graph_queries.py symbols --match graphify,harness,agent,render,stop,gate,phase,verifier,status,traceab,order,depend,preflight,doctor,check` and `rg` over `skills/` and `agents/` found the validators, `prep_review.py` and `render-adapters.js`, and nothing that addresses smaller models. This is not a Redundant Feature.
- When this feature was planned, `skills/spec-driven/scripts/prep_review.py` already computed, for the reviewers, most of what the phase-start script must print for the author: `ensure_graphify`, `refresh_graph`, `standard_sources`, `feature_records`, the skill directory and the `Stop` exit. T2 moved them to `skills/spec-driven/scripts/phase_start.py`, where the re-grill reuses them.
- `render-adapters.js` already renders one agent source per harness with tool limits and replaces `{{SPEC_DRIVEN_DIR}}` in installed files (L26). The Verifier agent and the path token reuse both.
- `skills/spec-driven/scripts/validate_scenarios.py` already has the per-feature and `--all` checks that the completion gate will call.
- Research notes this spec uses: `docs/research/small-model-trial-glm.md`, and `docs/research/skill-audit.md` with the tables and per-file reports under `docs/research/skill-audit/`.

- The quality loop's prototype, on the branch `exp/quality-loop`, holds every change of the re-grill of 2026-12-22 as it was tried in runs Q1 to Q7: `git diff --stat fix/simplify-skill-for-smaller-agents exp/quality-loop` shows 35 files. It was built outside the flow, so the build takes its text and code from that branch through the Tasks of this plan.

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
| A script that refuses to start a phase when the previous gate failed | excluded: the phase-start script does not check the previous gate (D-fit-smaller-models.7) |
| Fix rounds that run without the user | excluded (D-fit-smaller-models.23) |
| The second trial as a gate | excluded: it is evidence (D-fit-smaller-models.16) |
| The `openai.yaml` files under `skills/*/agents/` and the `hooks/` folder | excluded: neither was audited |
| Checking whether opencode still honors the `permission.skill` entries `render-adapters.js` writes | deferred: noticed during `adopt-sdd-ideas`, unrelated to this feature |
| A list of interface libraries that each repository keeps for itself | excluded: the list stays in the script (D-fit-smaller-models.95) |
| Correcting a line of `tasks.md` without a stop | excluded: the plan is the user's (D-fit-smaller-models.96) |
| A second run after the build | excluded: one run is the evidence (D-fit-smaller-models.66) |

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
| [D-fit-smaller-models.6](../../decisions/fit-smaller-models.md#d-fit-smaller-models6--the-main-path-is-cut-into-pieces-by-moment-of-use) | The main path is cut into pieces by moment of use | Each phase's instructions are cut into pieces where the moments of use differ, so that the model opens a piece when it reaches that moment. No piece is above 1,200 words. Each piece ends by naming the next one, before every Task a command prints the next Task and the per-Task rules in short, a template sits in the piece that writes its artifact, and a piece never points sideways to another file: it carries the sentences its step needs. | In the trial the per-Task rules were read once and half lost 75 tool calls later, templates were read long before they were used, and a … | user | project |
| [D-fit-smaller-models.7](../../decisions/fit-smaller-models.md#d-fit-smaller-models7--a-script-prints-the-facts-the-author-needs-at-the-start-of-each-phase) | A script prints the facts the author needs at the start of each phase | At the start of each phase the author runs one script command that prints a short block: whether graphify is installed and the graph is fresh, the project's rule files, one line for each Decision that binds the area (its ID and title, and the record that holds it), the legacy decision sources that exist, the skill's own path, and which piece to open next. The script reports. It stops a phase only where a Decision says so: when graphify is missing, and on the plan's table of business rules (D-fit-smaller-models.94). | Every script was obeyed in the trial, and the three lookups the model got wrong (graphify, the skill's path, the read rule) are ones `prep_review.py` already performs for the reviewers. | user | project |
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
| [D-fit-smaller-models.29](../../decisions/fit-smaller-models.md#d-fit-smaller-models29--the-word-limits) | The word limits | A Piece or a Trigger file holds at most 1,200 words, an agent file at most 1,600 words, and the whole Main path (the Pieces and the agent files together) at most 21,500 words. A limit the rewrite cannot meet is put to the user, who shortens the text or changes the limit; the agent does not raise it. | The first audit estimated about 19,300 words on the main paths after treatment, and no piece above about 1,100. | agent | project |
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
| [D-fit-smaller-models.57](../../decisions/fit-smaller-models.md#d-fit-smaller-models57--the-spec-gate-fails-a-spec-with-no-acceptance-criterion) | The spec gate fails a spec with no acceptance criterion | `validate_spec.py` requires the same four sections at both scopes (Problem Statement, Existing Capabilities, Standards, and Assumptions or the older Decisions & Assumptions), and fails a spec in which it parses no acceptance criterion with an ID. No heading is required for the criteria, so an older spec that keeps them under `## User Stories` still passes. Proven by SCOPE-01.S4, built by T46 before the spec template of T19. | Once Acceptance Criteria stopped being a required heading in T7, a spec with no criterion only drew a warning, and a smaller model reads past warnings. | user | project |
| [D-fit-smaller-models.58](../../decisions/fit-smaller-models.md#d-fit-smaller-models58--a-re-verification-round-checks-only-the-fixes) | A re-verification round checks only the fixes | The first Verifier round of a feature is the full check: every Scenario, the gates and the discrimination sensor with its faults. A round that follows a fix Ticket checks only the failed items of the round before, the Scenarios the fix Tasks touched and the gates. It plants no new faults and does not judge again a Scenario the fix Tasks did not touch. | Three full rounds on this feature found five failed items, none repeated. | user | project |
| [D-fit-smaller-models.59](../../decisions/fit-smaller-models.md#d-fit-smaller-models59--the-script-says-when-a-round-is-a-re-verification-and-the-round-edits-the-report-before-it) | The script says when a round is a re-verification, and the round edits the report before it | `prep_review.py verify` calls a round a re-verification when the feature already has a `validation.md` and every Task of the last Ticket in `tasks.md` carries a `**Fixes**` field. The context then names that Ticket, the report to start from, and each fix Task with what it fixes and the Scenarios it names, and its faults line says to plant no new fault. In every other case the context is the one of a first round. A re-verification round edits the report in place: it rewrites the rows it checked, keeps the others, and re-plants only a surviving fault that the report lists as a failed item. A failed report therefore stays in the working tree, uncommitted, until the next round. | Fix Tickets are appended one per round (`triggers/tickets.md`), so the last Ticket is the round's fixes, and the report is the only record of the failed items. | agent | project |
| [D-fit-smaller-models.60](../../decisions/fit-smaller-models.md#d-fit-smaller-models60--this-round-does-not-shrink-the-skills-further-and-the-squeeze-of-the-loop-is-undone) | This round does not shrink the skills further, and the squeeze of the loop is undone | No Piece is shortened for size in this round. The sentences the loop cut to stay under the total, and that state a rule, are restored. The limit for the Pieces and agent files together rose from 20,000 to 20,500 words in this round, and to 21,500 in its Design (D-fit-smaller-models.79), where the limit per Piece and Trigger file rose from 1,100 to 1,200; an agent file stays at 1,600. A rule that does not fit is brought to the user with its evidence; nothing is cut to make room without that. | In runs G to K the steps that leave a trace were followed almost without exception at today's size, so shrinking has no dropped rule left to fix. | user | project |
| [D-fit-smaller-models.61](../../decisions/fit-smaller-models.md#d-fit-smaller-models61--at-work-every-agent-is-glm-the-checking-agents-included) | At work every agent is GLM, the checking agents included | The skills assume the Spec Reviewer, the Change Reviewer and the Verifier run on the same smaller model as the main agent. No rule relies on a stronger checking model. | The user's work setup offers only GLM 5.3 Flash. | user | project |
| [D-fit-smaller-models.62](../../decisions/fit-smaller-models.md#d-fit-smaller-models62--the-agent-adds-an-edge-case-scenario-without-asking-when-a-criterion-already-decides-its-outcome) | The agent adds an edge-case Scenario without asking when a criterion already decides its outcome | An edge case is one more Scenario of an acceptance criterion the user agreed to, at a boundary of that criterion; it adds no behaviour. The agent writes such a Scenario without a question. When the criteria do not decide what happens at the boundary, D-fit-smaller-models.80 says whether the case is asked or settled as a default. When the agent presents the spec, it lists the edge-case Scenarios it added, so the user can strike any. | The user wants tests of real edge cases, not tests that simply make a requirement pass. | user | project |
| [D-fit-smaller-models.63](../../decisions/fit-smaller-models.md#d-fit-smaller-models63--business-rules-are-kept-apart-from-communication-infrastructure-in-the-core-and-in-the-periphery) | Business rules are kept apart from communication infrastructure, in the Core and in the Periphery | Code that holds business rules is separate from the communication infrastructure it is reached through (HTTP routes, a command line, a database client, a broker), with clear boundaries between the modules. This holds for the Core and for the Periphery alike: wherever a part has logic of its own, that logic is separate from the interface it talks through. The separation is part of keeping the code simple. The simplicity rules never argue against it, and they decide everything else: no class where functions do, no extra layer. | The user's words: "We need to separate the business rules from communication infrastructure, and have clear boundaries between the modules, not only for Core and I/O, but even periphery will have similar structures; we separate the business logic from the interface that it talks through. | user | project |
| [D-fit-smaller-models.64](../../decisions/fit-smaller-models.md#d-fit-smaller-models64--the-work-is-judged-by-five-lenses-of-quality) | The work is judged by five lenses of quality | The skills exist to make an agent do quality work the way the user intends, and a smaller model's work is judged by five lenses. (1) Domain modeling: the grill works from the glossary and models the domain, and the glossary is written during the grill. (2) The questions: they are the ones that matter (the purpose, hard-to-reverse decisions, ideas of improvement), and none is menial or already answered by the request. (3) The design: it is grilled with the user and keeps business rules apart from communication infrastructure, in modules, components, connectors and allocation. (4) The tests: they test real behaviour and real edge cases through real code, and none asserts a mock or a configuration. (5) Conventions: code and tests follow the repository's styles, conventions and documents. Whether steps were followed, whether questions came one per turn and what a run cost are not the measure. | The user's words: "the whole point of refactoring this skill [is] to make these models more adherent to my intention when writing the skill"; "the test is whether or not this is quality work". | user | project |
| [D-fit-smaller-models.65](../../decisions/fit-smaller-models.md#d-fit-smaller-models65--in-a-trial-the-stand-in-user-answers-as-the-user-would-and-challenges-the-model) | In a trial the stand-in user answers as the user would, and challenges the model | Whoever plays the user in a trial answers each question as the user's Decisions and glossary require, never by accepting the model's recommendation, and disagrees with the model when it goes in the wrong direction: a wrong recommendation, a design, a test. The trial's report says where the model's recommendation departed from the answer given, and how the model took each challenge. It judges each lens on what the model produced before any challenge, and says what changed after one. | In every judged run the agent, playing the user, accepted GLM's recommendation, the design inside the HTTP module and the private-state fixture included, so no run tested GLM against what the user wants. | user | project |
| [D-fit-smaller-models.66](../../decisions/fit-smaller-models.md#d-fit-smaller-models66--one-run-follows-the-build-on-a-request-no-run-has-used) | One run follows the build, on a request no run has used | One run follows the build: GLM on opencode with the installed result, on a request that no earlier run has used, in a project whose feature has a business rule, a collaborator outside that rule and existing tests to follow. It runs with the stand-in of D-fit-smaller-models.65, its report judges the result by the five lenses of D-fit-smaller-models.64, and the judge plants faults in what the model builds and runs the model's tests. It is evidence and not a gate: what it finds is put to the user. | The quality loop ran the delete request four times and three other requests once each, all on a prototype. | user | feature |
| [D-fit-smaller-models.67](../../decisions/fit-smaller-models.md#d-fit-smaller-models67--what-the-loop-tried-is-folded-in-and-its-script-changes-get-tests) | What the loop tried is folded in, and its script changes get tests | The changes of the loop's eight iterations stay and are specified, each as a Decision of its own: D-fit-smaller-models.83 to .92, and the `Changed` lines of D-fit-smaller-models.6, .8 and .23. One rule of the loop is not kept (D-fit-smaller-models.93). The changes of the quality loop's seven iterations are folded in the same way: D-fit-smaller-models.94 to .106, D-prevent-overengineering.5, and the `Changed` lines dated 2026-12-22. Each change to a script gets a `test` Scenario. Fix Ticket K14 stands. | The loop built these outside the flow, and none of the new script behaviour has a test. | agent | feature |
| [D-fit-smaller-models.68](../../decisions/fit-smaller-models.md#d-fit-smaller-models68--the-reviewers-and-the-verifier-get-a-concrete-check-for-each-lens) | The reviewers and the Verifier get a concrete check for each lens | Because at work the checking agents run on the same smaller model (D-fit-smaller-models.61), each of the five lenses has a concrete check in the instructions of the Spec Reviewer, the Change Reviewer or the Verifier: something to compare or to run, not a call for judgement. Which check sits where is settled in Design. | In the judged runs GLM's independent agents carried out what a fixed procedure told them and missed what was left to judgement. | agent | project |
| [D-fit-smaller-models.69](../../decisions/fit-smaller-models.md#d-fit-smaller-models69--a-scenario-is-worded-in-the-glossarys-terms) | A Scenario is worded in the glossary's terms | A criterion that states a business rule says who does what to which term of the glossary and what is then true; it never names a method, a route, a status code or a function. What another system depends on on the wire, such as a status code or the shape of a payload, is a criterion of its own, never joined to the rule with "and", and only its Scenarios name the wire. | The Scenarios of the six judged runs are HTTP calls and status codes, so their tests can only be written against the HTTP layer; with business rules kept apart from infrastructure (D-fit-smaller-models.63), a Scenario about a business rule is proven through the module that holds it. | agent | project |
| [D-fit-smaller-models.70](../../decisions/fit-smaller-models.md#d-fit-smaller-models70--a-judgement-step-is-carried-by-a-written-trace-with-a-script-printing-the-inputs-it-can) | A judgement step is carried by a written trace, with a script printing the inputs it can | Each judgement the five lenses ask of the agent is carried by a short written trace at the step where it is made, which the user sees at the next stop and a reviewer compares with the artifact. Where a script can supply the inputs, it prints them: the glossary's Relationships and Rules at the start of Specify, and the convention documents and the nearest existing tests before a Task. Worked examples are kept for tests only. | In the runs GLM did the fixed steps that leave something written (the Grilling Record after every answer, in every run), opened what a script named and copied literal text; it skipped principles and conditional steps (the glossary "the moment the grill settles it", "the questions model the domain"). | user | project |
| [D-fit-smaller-models.71](../../decisions/fit-smaller-models.md#d-fit-smaller-models71--the-glossary-pass) | The glossary pass | `phase_start.py specify` prints one line naming the glossary's terms and one line for each of its Relationships and Rules, from the `CONTEXT.md` files that govern the paths. Before its first question about the feature, the agent writes a table, the glossary pass. The request touches the terms it names and every term a Relationship ties to them. The table has one row for every Relationship and Rule that names a touched term and one for each term the request adds: one row per line, never a group. Each row holds the line, then a cell that starts with `keeps`, `changes` or `undecided`, then the question that asks about it. `keeps` stands alone: a reason, a condition, or an exception to the line's "every", "only" or "never" makes the row `changes`. The pass is shown in the agent's first message and written into the record's Context when the record is created. A grill outside spec-driven takes the lines from `CONTEXT.md` itself. The rule lives in `skills/grilling/SKILL.md`. | The four questions the judged runs missed are each a Rule or a term of the project's glossary set beside the request (DOM-01). | agent | project |
| [D-fit-smaller-models.72](../../decisions/fit-smaller-models.md#d-fit-smaller-models72--every-question-entry-of-a-record-carries-a-glossary-line) | Every question entry of a record carries a `Glossary` line | In a Grilling Record, each question's entry ends with `- **Glossary**:` followed by the term, Relationship or Rule that the answer settled and that was written into `CONTEXT.md` in the same step, quoted, or by `no change`. The step after every answer is: append the entry, write the glossary when the line is not `no change`, ask the next question. The entry's Answer line holds only what the user picked; a choice the agent made is a default, `Decided by: agent`. | Every run wrote the record after every answer and wrote the glossary late. | agent | project |
| [D-fit-smaller-models.73](../../decisions/fit-smaller-models.md#d-fit-smaller-models73--a-boundaries-line-per-criterion-from-seven-kinds) | A `Boundaries` line per criterion, from seven kinds | After the Scenarios of a criterion, the spec carries one line, `**Boundaries**:`, that goes through seven kinds of boundary and gives for each the Scenario that covers it, the question that asked about it, or `none`: nothing, one and many; the limits the criterion or the code names; each kind of the thing the glossary or the code tells apart; text as people type it (letter case, accents, spaces, characters with a special meaning); order and repetition (twice, on something already gone); what the things it touched and did not touch look like afterwards; and the action while another is under way. For "afterwards", a criterion about a failure also gets a Scenario in which the user's next ordinary action works as before. For "meanwhile", the agent runs `phase_start.py boundaries <feature> --paths <files>`, which prints the Waiting points of the code the behaviour runs through, and writes a table under `### Spec writing` in the record with one row per Waiting point: whether the action can overlap it, what the user sees when it finishes afterwards, and the Scenario or question. The value for "meanwhile" is a question or `none`, never an unasked Scenario (D-fit-smaller-models.80), and `none` is allowed only when no row says yes. A Given holds only what the outcome depends on and what the interface can build. The Scenarios a line names without a question are the edge cases the agent added, and the presentation of the spec lists them. No script checks the line: it is a trace the user reads at the stop after the spec and the Spec Reviewer compares with the criteria. | D-fit-smaller-models.62 needs a step that makes the agent look for boundaries, and something the user and the Spec Reviewer can read (EDGE-01). | agent | project |
| [D-fit-smaller-models.74](../../decisions/fit-smaller-models.md#d-fit-smaller-models74--the-core-question-is-a-table-of-business-rules-modules-and-interfaces) | The Core question is a table of business rules, modules and interfaces | `design-1-core.md` states the separation of D-fit-smaller-models.63 before the simplicity rules. The Core question, which Design always asks, is a table with one row per business rule the criteria state: the rule, the module that holds it, the interface it is reached through, and what its Scenarios are tested by calling, which is that same module. The table holds business rules only: a wire contract is no row. The phase-start block of Specify and Design lists the Interface files of the paths; none of them stands as a rule's module, and keeping a rule in one is never offered as an option (D-fit-smaller-models.94 holds the stop and the user's way past it). A rule's failure is an error named in the glossary's terms, and its state lives in an object the interface creates. The scope reasoning counts a business rule with no module of its own as an architectural choice. The same table opens the Core section of `design.md`. After it, Design asks the approach when real alternatives exist, and proposes a pattern as a question that says what it removes. | All six judged designs answered "which module" with the HTTP route file. | agent | project |
| [D-fit-smaller-models.75](../../decisions/fit-smaller-models.md#d-fit-smaller-models75--the-test-rule-covers-setup-and-reset-and-tdd-shows-one-bad-and-one-good-test) | The test rule covers setup and reset, and `tdd` shows one bad and one good test | `skills/tdd/SKILL.md` says that a test builds its Given, resets state and asserts through the public interface of the module that holds the business rule, and forbids a test or fixture that names a private part of production code or sets a field on an object the code returned, a test that only asserts a configuration value or a declared shape, and a test that asserts what a fake received when the behaviour is not a message sent outside the system. It also says: nothing in production code exists only for tests; the test makes its Scenario's When happen as written; one test proves one Scenario, and a status or wire shape another system depends on is asserted by the test of a Scenario that names it; a fake holds no rule. One bad and one good example of the same Scenario move from `skills/tdd/triggers/test-examples.md` into it. The Trigger file keeps the other examples. This changes D-fit-smaller-models.52, which put every test example behind a trigger. | The rule was written for assertions only, and five runs reset private state. | agent | project |
| [D-fit-smaller-models.76](../../decisions/fit-smaller-models.md#d-fit-smaller-models76--the-per-task-block-names-what-to-read-first) | The per-Task block names what to read first | `phase_start.py task` also prints the repository's rule files (the ones `standard_sources` finds, under the label `Rule files` that the phase-start block already uses) and up to three existing tests nearest to the files the Task's `Where` names: first the other tests in the folder of the Task's test file, then the tests that share the longest path with its code file, ranked also by the words of the Task. The command's short rules say that the new code and tests follow the layout, naming and style of what was read, and that state changes only when the call it depends on has succeeded, or is undone when that call fails. The commit body says `Searched: <command> -> <result>` only for a search run in that Task, and `Reuse: <the design's reuse row>` otherwise. There is no `Read:` line. | No run read an existing test before writing its own, and six runs put their tests at three different paths; the runs opened the files a script named (CONV-01). | agent | project |
| [D-fit-smaller-models.77](../../decisions/fit-smaller-models.md#d-fit-smaller-models77--the-lens-checks-live-in-review-rulesmd-and-in-the-verifiers-file) | The lens checks live in `review-rules.md` and in the Verifier's file | `skills/spec-driven/pieces/review-rules.md`, which both reviewers read first, gains one check per lens that names what to compare or which command to run: the glossary pass and the `Glossary` lines against `CONTEXT.md` and its diff; each question of the Session path against the request's text and the three kinds; the design's table of business rules, or the Tasks' `Where` when there is no design, against the imports of the modules it names; each `Boundaries` line against its criterion and the code, with the Waiting points of that code listed for "meanwhile", and the Change's test files searched for private names of production code and for assertions on a fake, a configuration or a declared shape; and the new code and tests against the existing files beside them. The reviewers' report carries a `## Lens checks` table with one row per Lens: what was compared, and the result. It also says that keeping a part's own logic apart from the interface it talks through is never raised as Periphery with core-level structure, as an abstraction between parts that never change apart, or as a Middle Man. `agents/verifier.md` runs the same search of the test files, with what D-fit-smaller-models.82 says about a hit, and its Scenario table has a column for how each test makes its When happen, written from the test's code before it is compared with the Scenario. | Both reviewer files are at their word limit, and both already read `review-rules.md`. | agent | project |
| [D-fit-smaller-models.78](../../decisions/fit-smaller-models.md#d-fit-smaller-models78--layout-changes-of-the-re-grill) | Layout changes of the re-grill | The Scenario rules leave `specify-2-write.md` for a new Piece, `specify-3-scenarios.md`, which also holds the `Boundaries` line and the wording rule of D-fit-smaller-models.69; the gate becomes `specify-4-gate.md`. The "Two escapes" section of `skills/grilling/SKILL.md` becomes the Trigger file `skills/grilling/triggers/escapes.md`, opened when the user says "you decide" or "decide the rest". `FILE_HINT_RE` moves from `validate_tasks.py` to `scenarios_lib.py`, so that `phase_start.py` and `validate_tasks.py` both take it from there. | Writing the Scenarios is a moment of its own, after the criteria (D-fit-smaller-models.6), and with the boundaries it no longer fits beside the template. | agent | project |
| [D-fit-smaller-models.79](../../decisions/fit-smaller-models.md#d-fit-smaller-models79--the-limits-1200-words-per-piece-24000-in-all) | The limits: 1,200 words per Piece, 24,000 in all | A Piece or a Trigger file holds at most 1,200 words, and the Pieces and agent files together at most 24,000. An agent file stays at 1,600. | The prototype of the quality loop holds 22,982 words by the layout rule, and the accepted Findings of the second Spec Review add about 190. | user | project |
| [D-fit-smaller-models.80](../../decisions/fit-smaller-models.md#d-fit-smaller-models80--which-open-boundaries-are-asked) | Which open boundaries are asked | When the agent goes through the kinds of boundary of a criterion (D-fit-smaller-models.73) and the criteria do not decide the outcome: a boundary that bears on the purpose or on a hard-to-reverse decision is a question to the user; any other is settled by the simplest rule, written as a Scenario, and listed as a default when the spec is presented, so that the user can change it in one reply. A boundary of the kind "while another action is under way" is always put to the user as the private risk check's question (handle it, or accept the risk), and never written as a Scenario the user was not asked about. Boundaries are looked for when the Scenarios are written; a question asked then, and each default settled then, is appended to the record under `### Spec writing`. | EDGE-01 put every undecided boundary to the user, which collides with the grill's own rule that a menial branch is a default (D-prevent-overengineering.6, .37) and with the risk check (D-prevent-overengineering.5), and its questions came after the record was closed (spec-review-2 SR2-F3). | agent | project |
| [D-fit-smaller-models.81](../../decisions/fit-smaller-models.md#d-fit-smaller-models81--the-separation-rule-is-repeated-where-a-small-feature-reads-it) | The separation rule is repeated where a Small feature reads it | `tasks-1-plan.md`, where a Task's files are chosen, and `execute-2-task.md` each say that a business rule goes into the module that holds it, apart from the interface it is reached through. A feature without a design puts the table of D-fit-smaller-models.74 to the user at the start of Tasks and writes it under `## Core` at the top of `tasks.md`; a change with no business rule says so in one line. | A Small feature with no architectural choice has no Design phase, so it never reads the rule of D-fit-smaller-models.63, which is general (spec-review-2 SR2-F4). | agent | project |
| [D-fit-smaller-models.82](../../decisions/fit-smaller-models.md#d-fit-smaller-models82--what-the-verifier-does-with-a-hit-of-its-search-of-the-test-files) | What the Verifier does with a hit of its search of the test files | A test or fixture that names a private part of production code, and production code that only tests use, are listed by the Verifier apart from the failed items, as unproven behaviour is, and the agent shows that list to the user with the verdict. A test that only asserts a fake, a configuration value or a declared shape, or that reaches its Then by another path than its Scenario's When, does not prove its Scenario: its row is a gap, which is a failed item like any other. | A failed item fails the completion gate and offers two options, both about a Scenario; a hit on a private name fits neither, and a false hit would have no way out (spec-review-2 SR2-F5). | agent | project |
| [D-fit-smaller-models.83](../../decisions/fit-smaller-models.md#d-fit-smaller-models83--a-question-is-written-in-the-replys-text) | A question is written in the reply's text | Every question to the user is written in the agent's reply, as the last thing in the turn. When a question tool fails, the agent asks in text and ends the turn. A question it could not ask is never its to answer. | In runs C and E opencode's print mode cancelled the question tool with "continue without an answer", and GLM answered its own grill (loop iterations 1 to 3). | agent | project |
| [D-fit-smaller-models.84](../../decisions/fit-smaller-models.md#d-fit-smaller-models84--the-scope-question-is-asked-in-fixed-words) | The scope question is asked in fixed words | The scope is asked in these words: "What scope does this plan get? (a) Small: no design document. (b) Full: a design document is written before the tasks. Both build exactly the same feature." What gets built is never a scope option. | In runs B and F GLM offered "Full" as more feature; with the literal text, runs G to K asked it correctly (loop iteration 5). | agent | project |
| [D-fit-smaller-models.85](../../decisions/fit-smaller-models.md#d-fit-smaller-models85--no-message-stands-in-for-the-users-go-ahead) | No message stands in for the user's go-ahead | A tool or harness message that says to continue without the user is never Execution Approval: the agent ends its turn with the question. With no Spec Review yet, no message, such as "accept all", is read as a waiver of the review or as the go-ahead. | In run E a cancelled question tool led GLM to build with no review and no approval, and in run D a stray "accept all" was read as both (loop iterations 2 to 4). | agent | project |
| [D-fit-smaller-models.86](../../decisions/fit-smaller-models.md#d-fit-smaller-models86--after-the-dispositions-an-unasked-question-is-asked-and-the-plan-edits-are-committed) | After the Dispositions, an unasked question is asked and the plan edits are committed | When an accepted Finding says a question was never asked, the agent asks the user that question and never answers it itself. A Scenario added while applying Findings follows the Scenario step's rules: the code is read first, and its Given is a state the interface builds. After it applies the accepted Findings, it commits those plan edits on their own before the turn ends. | In run B GLM answered such a question and recorded it as the user's, and in run F the plan edits stayed uncommitted until a later commit (loop iterations 1 and 5). | agent | project |
| [D-fit-smaller-models.87](../../decisions/fit-smaller-models.md#d-fit-smaller-models87--a-spec-is-written-from-the-template) | A spec is written from the template | The agent writes a spec from the spec template and not from an older spec's layout, and writes an `## Unchanged Behavior` criterion only for a behaviour the user named. | In run J GLM copied an older spec's traceability table, and in several runs an `Unchanged Behavior` criterion came from a default nobody asked for (loop iterations 3 and 8). | agent | project |
| [D-fit-smaller-models.88](../../decisions/fit-smaller-models.md#d-fit-smaller-models88--in-a-fix-ticket-a-task-that-adds-a-scenario-comes-first-and-an-error-in-another-feature-is-never-deferred) | In a fix Ticket, a Task that adds a Scenario comes first, and an error in another feature is never deferred | A fix Task that adds a Scenario is listed first in its fix Ticket, so that the gates of the Tasks after it find that Scenario proven. An error in another feature's Scenarios blocks the completion gate like any other: the options for it are to fix the Change or to change the Spec, with none to leave it for later. | In run J a retirement Task's gate failed on a Scenario that a later Task of the same Ticket was to add, and in run H GLM recommended deferring 34 errors that the gate cannot pass with (loop iterations 6 and 8). | agent | project |
| [D-fit-smaller-models.89](../../decisions/fit-smaller-models.md#d-fit-smaller-models89--a-script-retires-scenarios) | A script retires Scenarios | `retire_scenarios.py <owning feature> --by <feature> --reason <why>` marks Scenarios `**Proof**: retired`, keeps their text and adds a `Changed` line, leaving a blank line before a note that follows. With `--ids` it retires the Scenarios named; with `--unproven` it retires only the `test` Scenarios of that feature whose one fault is that no test proves them. | Retiring 34 Scenarios by hand took 74 tool calls in run B and went wrong in run J; with the script the fix round took 19 (loop iteration 1). | agent | project |
| [D-fit-smaller-models.90](../../decisions/fit-smaller-models.md#d-fit-smaller-models90--the-verifiers-diff-base-falls-back-to-the-latest-spec-review) | The Verifier's diff base falls back to the latest Spec Review | When a repository has no default branch and no base is given, `prep_review.py verify` takes as the diff base the last commit that changed a Spec Review report of the feature. | In run B the script stopped for lack of a base and the author picked one, which let the author choose what the Verifier reads (loop iteration 1). | agent | project |
| [D-fit-smaller-models.91](../../decisions/fit-smaller-models.md#d-fit-smaller-models91--the-spec-gate-reads-a-section-across-its-sub-headings) | The spec gate reads a section across its sub-headings | `validate_spec.py` reads the criteria of a section across the deeper sub-headings inside it. | In run D the gate stopped reading criteria at a `###` heading inside `## Acceptance Criteria`, and GLM removed its sub-headings to pass (loop iteration 5). | agent | project |
| [D-fit-smaller-models.92](../../decisions/fit-smaller-models.md#d-fit-smaller-models92--the-test-loop-takes-one-scenario-per-step) | The test loop takes one Scenario per step | `skills/tdd/SKILL.md` says never to write the tests of several Scenarios in one step, and what to do when a test passes before its code exists: fix the test; or, when an earlier cycle's code already covers it, say so and go on; or, when the behaviour was there before the Task, tell the user. | Tests written in batches were the first trial's mistake 11 and recurred in the loop's runs; the second trial showed three tests that needed no new code, which the skill did not cover (loop iteration 1, change 5). | agent | project |
| [D-fit-smaller-models.93](../../decisions/fit-smaller-models.md#d-fit-smaller-models93--the-loops-rule-that-a-choice-later-features-must-follow-is-asked-is-not-kept) | The loop's rule that a choice later features must follow is asked is not kept | The sentence "a choice later features must follow (a contract, what deleting means) is never menial: ask it" leaves `skills/grilling/SKILL.md`. What is asked follows the three kinds of D-prevent-overengineering.6: the purpose, hard-to-reverse decisions and ideas of improvement. In Design, a choice that another system will have to follow, such as a route or a payload, is asked (D-fit-smaller-models.97, ruling 9). | The rule was broken in every judged run, and as worded it forbids the listed defaults the grill relies on: 18 Decisions of this record bind the project and were the agent's defaults. | agent | project |
| [D-fit-smaller-models.94](../../decisions/fit-smaller-models.md#d-fit-smaller-models94--a-script-stops-a-phase-on-a-plan-that-breaks-the-separation-and-only-a-decision-of-the-user-lets-it-through) | A script stops a phase on a plan that breaks the separation, and only a Decision of the user lets it through | `phase_start.py` refuses to start Tasks and Execute when the plan's table of business rules names an Interface file as the module that holds a rule, or says that a rule is proven somewhere other than its module. A row that names a Decision made by the user is let through. The stop names the rule it enforces and what the row has to say. | With the separation only as text (D-fit-smaller-models.63, .81), GLM put the rule into the route file, or recommended it, in three of four runs, once with the script's list of Interface files in front of it. | user | project |
| [D-fit-smaller-models.95](../../decisions/fit-smaller-models.md#d-fit-smaller-models95--the-libraries-that-mark-an-interface-file-are-a-list-inside-the-script) | The libraries that mark an Interface file are a list inside the script | `phase_start.py` holds the list of libraries whose import marks an Interface file, as the prototype has it: for Python fastapi, flask, django, starlette, aiohttp, click, typer, argparse, requests, httpx, sqlalchemy, psycopg, pymongo, redis, boto3 and pika; for JavaScript and TypeScript express, fastify, koa, axios, mongoose and kafkajs; for Go net/http and database/sql; for Java springframework, javax.servlet, jakarta.ws and java.sql. No repository keeps a list of its own. | The user said the list covers their work. | user | project |
| [D-fit-smaller-models.96](../../decisions/fit-smaller-models.md#d-fit-smaller-models96--a-detail-of-a-given-that-cannot-be-built-is-reworded-without-a-stop) | A detail of a Given that cannot be built is reworded without a stop | While building, a detail of a Scenario's Given that the interface cannot build, and that no Then of that Scenario depends on, is reworded in the spec to what the interface builds, and the commit body says what was reworded. A Given whose substance cannot be built, anything that shows the plan itself is wrong, and every line of `tasks.md` still stop the Task and go to the user. | The loop's rule "a Given the interface cannot build is a wrong Scenario: stop and ask" cost two of five stops in run Q7 for one Scenario, over a Title and an echo reply that its Then did not use. | user | project |
| [D-fit-smaller-models.97](../../decisions/fit-smaller-models.md#d-fit-smaller-models97--nine-rulings-of-the-stand-in-are-the-users-rules) | Nine rulings of the stand-in are the user's rules | The skills hold these nine rules as the user's: 1. A business rule is tested by calling the module that holds it; a route or a page gets a test only for what another system depends on, such as a status or a payload. 2. A fake holds no rule: a test against a fake that imitates the rule proves the fake. 3. A rule about a term of the glossary belongs to the part that owns the term, whoever calls. 4. A fact about a term is kept by the part that owns the term. 5. The code has one type per term of the glossary. 6. When a rule moves out of an Interface file, the state it reads and writes moves with it. 7. Production code is never shaped for tests: no hook that only tests use, and no markup chosen to keep a test helper unchanged. 8. State changes only when the call it depends on has succeeded, or is undone when that call fails. 9. A choice that another system will have to follow, such as a route or a payload, is asked and never decided by the agent. | Playing the user in runs Q1 to Q7 (D-fit-smaller-models.65), the agent gave these rulings as following from D-fit-smaller-models.63 and from the user's words on tests, and wrote them into the prototype. | user | project |
| [D-fit-smaller-models.98](../../decisions/fit-smaller-models.md#d-fit-smaller-models98--a-task-pins-what-it-moves-before-it-moves-it) | A Task pins what it moves before it moves it | A Task that moves code no test covers first names Scenarios, under `## Unchanged Behavior`, for the rules it moves, and proves them through the module they move to. `tasks-1-plan.md` says so. | The separation moves existing rules out of Interface files. | agent | project |
| [D-fit-smaller-models.99](../../decisions/fit-smaller-models.md#d-fit-smaller-models99--the-spec-gate-rejects-a-proof-line-that-names-scenarios) | The spec gate rejects a Proof line that names Scenarios | `validate_spec.py` fails on a `**Proof**:` line that names a Scenario ID, with the message to give each Scenario's fence its own Proof line. | In run Q2 one Proof line read "test (…); inspect (…)" for three Scenarios. | agent | project |
| [D-fit-smaller-models.100](../../decisions/fit-smaller-models.md#d-fit-smaller-models100--the-phase-start-script-prints-interface-files-and-waiting-points-and-keeps-every-path) | The phase-start script prints Interface files and Waiting points, and keeps every path | `phase_start.py` prints, for the paths it is given, one line per Interface file (D-fit-smaller-models.95) in the blocks of Specify and Design, and, as `phase_start.py boundaries <feature> --paths <files>`, one line per Waiting point of those files: a line of code that awaits, subscribes, sets a timer or starts a background task. A `--paths` flag that is repeated adds its paths; none replaces the others. | D-fit-smaller-models.70 has a script print the inputs of a judgement where it can. | agent | project |
| [D-fit-smaller-models.101](../../decisions/fit-smaller-models.md#d-fit-smaller-models101--a-trials-setup-denies-opencodes-question-tool) | A trial's setup denies opencode's question tool | A trial run sets `"question": "deny"` in the permissions of the throwaway home's `opencode.json`. It is the trial's setup and no rule of the skills. | opencode's print mode cancels the question tool with "continue without an answer; make reasonable assumptions". | agent | feature |
| [D-fit-smaller-models.102](../../decisions/fit-smaller-models.md#d-fit-smaller-models102--the-rule-that-refuses-a-plan-lives-in-a-module-without-a-command-line) | The rule that refuses a plan lives in a module without a command line | `skills/spec-driven/scripts/separation.py` holds the rule of D-fit-smaller-models.94 and imports no command-line, web, client or database library: `interface_libraries(root: str, path: str) -> list[str]` names the libraries that mark a file as an Interface file, and `refusals(root: str, feature: str) -> list[str]` returns one sentence for each row of the plan's table of business rules that the workflow refuses. `phase_start.py` calls both: it prints the Interface file lines of its block and stops Tasks and Execute on a refusal. The Scenarios of CORE-01 to CORE-03 are tested by importing the module; CORE-04 and CTX-09 run the command. | `phase_start.py` imports `argparse`, so by D-fit-smaller-models.95 it is an Interface file, and the prototype kept the rule there. | user | project |
| [D-fit-smaller-models.103](../../decisions/fit-smaller-models.md#d-fit-smaller-models103--the-prototype-is-ported-task-by-task) | The prototype is ported Task by Task | Each Task of the port takes its files from the branch `exp/quality-loop` as they stand, changes what the Decisions made since require, and proves its Scenarios in its own commit. No Task merges the branch. | Wherever nothing changed, the text that lands is the text that runs Q1 to Q7 used; each commit stays one Task with its gate; and the Verifier proves each Scenario against one commit. | user | feature |
| [D-fit-smaller-models.104](../../decisions/fit-smaller-models.md#d-fit-smaller-models104--the-tests-of-the-rule-import-its-module) | The tests of the rule import its module | `tests/test_separation.py` puts the scripts' folder on the import path and calls `separation.refusals` and `separation.interface_libraries` on fixture repositories. The tests of what the command prints and of its stop stay in `tests/test_phase_start.py` and run the command. | D-fit-smaller-models.97 has a business rule tested by calling the module that holds it, and D-fit-smaller-models.102 gives the rule a module. | agent | feature |
| [D-fit-smaller-models.105](../../decisions/fit-smaller-models.md#d-fit-smaller-models105--which-table-is-checked-and-how-a-row-names-the-users-decision) | Which table is checked, and how a row names the user's Decision | `refusals` reads the first table whose header starts with `/ Business rule /` in the feature's `design.md`, and in `tasks.md` when `design.md` has none. A plan with no such table is not checked. A row is refused when a source file named in its second column is an Interface file, and when the table has a fourth column that names neither the path nor the file name of a module in the second; the second check applies only when the repository's tests are written in the module's language. A row that holds the ID of a Decision is accepted when `.specs/decisions/<slug>.md` holds that Decision and marks it `Decided by: user`. | The table opens the Core section of `design.md` (D-fit-smaller-models.74) and, for a feature without a design, of `tasks.md` (D-fit-smaller-models.81). | agent | project |
| [D-fit-smaller-models.106](../../decisions/fit-smaller-models.md#d-fit-smaller-models106--what-counts-as-a-waiting-point) | What counts as a Waiting point | A Waiting point is a line of a source file, test files left out, that matches one of these: `await`, `.then(`, `new EventSource`, `setTimeout(`, `setInterval(`, `create_task(`, `BackgroundTasks`, `Thread(`, `go func`, `CompletableFuture`, `@Async`. The command prints at most 30 and then says how many more there are. | These are the forms in which the code of the judged runs waited, and the forms of the languages on the list of D-fit-smaller-models.95. | agent | project |

| Assumption | Chosen default | Rationale | Confirmed? |
| --- | --- | --- | --- |
| omp offers an agent file written to its agent folder as an agent type, and its `tools` list can keep writing while leaving out editing | `install.sh` writes the three agents there (D-fit-smaller-models.47), and one run of omp during Execute confirms it; if omp does not offer them, omp is left to the missing-agent stop (AGENT-03) | Design read omp's bundled agents and found the format, but did not run omp with a custom agent | n |
| opencode reads the skills of a throwaway home when it runs with `HOME` and `XDG_CONFIG_HOME` pointing at it and the clone lies outside the real home tree | the trial's first step checks it; if it does not, the trial's Task stays open (D-fit-smaller-models.50) | the check with the three config variables alone failed on 2026-12-16; this isolation held in runs A to K | y |
| The audits' estimate (about 19,300 words on the main paths) can be reached | the limits of D-fit-smaller-models.29 stand; a limit the rewrite cannot meet is put to the user, who shortens the text or changes PIECE-01 | the estimates were made per section by four agents | n |
| OpenRouter still serves `z-ai/glm-5.3-flash` to opencode when the trial runs | if it does not, the trial's Task stays open (D-fit-smaller-models.39) | `opencode models` listed it on 2026-12-15 | n |

**Open questions:** none - all resolved or logged above.

---

## User Stories

### P1: A smaller model reads the Main path one Piece at a time ⭐ MVP

**User Story**: As the user working with a smaller model, I want the workflow's instructions to reach the model in small pieces at the moment each is needed, so that it follows them instead of losing them.

**Why P1**: This is the core (D-fit-smaller-models.28).

**Acceptance Criteria**:

1. **PIECE-01**: The Pieces and the Trigger files SHALL each hold at most 1,200 words, an agent file SHALL hold at most 1,600 words, and the Pieces and agent files together SHALL hold at most 24,000 words.

   ```gherkin
   Scenario: PIECE-01.S1 the repository's skills fit the limits
     Given the skill and agent files of this repository
     When the word-budget test counts the words of every Piece, every Trigger file and every agent file
     Then no Piece and no Trigger file holds more than 1,200 words
     And no file under agents/ holds more than 1,600 words
     And the Pieces and the agent files together hold at most 24,000 words
   ```

   **Proof**: test

   ```gherkin
   Scenario: PIECE-01.S2 a Piece above its limit fails the check
     Given a skills tree in which one Piece holds 1,201 words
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

3. **PIECE-03**: WHEN Execute starts a Task THEN the Main path SHALL have the agent run the per-Task command, and that command SHALL print the next unticked Task and the per-Task rules in short.

   ```gherkin
   Scenario: PIECE-03.S1 every Task starts from the per-Task command
     Given the final Pieces of Execute
     When a reader follows them from the start of Execute through two Tasks
     Then the instructions for working one Task are in one Piece
     And the step that starts each Task tells the agent to run the per-Task command
   ```

   **Proof**: inspect

   ```gherkin
   Scenario: PIECE-03.S2 the command prints the next unticked Task
     Given a fixture repository whose feature demo has a tasks.md in which every box of T1 is ticked and T2 has an unticked box
     When the per-Task command runs for demo
     Then it prints T2's block from tasks.md and the per-Task rules in short
     And it does not print T1's block
   ```

   **Proof**: test

   ```gherkin
   Scenario: PIECE-03.S3 with every Task ticked the command names the Piece that verifies
     Given a fixture repository whose feature demo has a tasks.md in which every box of every Task is ticked
     When the per-Task command runs for demo
     Then it says every Task is ticked
     And it names the Piece that verifies as the one to open next
   ```

   **Proof**: test

   **Changed**: 2026-12-21 by fit-smaller-models (D-fit-smaller-models.6): a command before every Task replaces opening the per-Task Piece again.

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

8. **CTX-07**: WHEN the phase-start command runs for `specify` THEN the block SHALL hold one line that names the terms of the glossary governing the paths and one line for each of its Relationships and Rules, or one line saying that no glossary was found.

   ```gherkin
   Scenario: CTX-07.S1 the block prints the glossary's Relationships and Rules
     Given a fixture repository whose CONTEXT.md defines the terms "Order" and "Invoice", one Relationship and two Rules
     When the phase-start command runs for specify with a path in that repository
     Then the block holds one line that names "Order" and "Invoice"
     And one line with the Relationship's text
     And one line for each of the two Rules, with its text
   ```

   **Proof**: test

   ```gherkin
   Scenario: CTX-07.S2 a repository without a glossary
     Given a fixture repository with no CONTEXT.md
     When the phase-start command runs for specify
     Then the block holds one line saying that no glossary was found
   ```

   **Proof**: test

   ```gherkin
   Scenario: CTX-07.S3 only the glossary that governs the paths is printed
     Given a fixture repository with a CONTEXT-MAP.md that points to one CONTEXT.md under src/billing and one under src/shipping, each with a Rule of its own
     When the phase-start command runs for specify with the path src/billing
     Then the block holds the Rule of the billing glossary
     And it does not hold the Rule of the shipping glossary
   ```

   **Proof**: test

9. **CTX-08**: WHEN the per-Task command runs THEN it SHALL print the repository's rule files and up to three existing tests nearest to the files the next Task's `Where` names.

   ```gherkin
   Scenario: CTX-08.S1 the block names what to read first
     Given a fixture repository with an AGENTS.md, a folder tests/billing holding four test files besides test_invoice.py, and a feature demo whose next Task names src/billing/invoice.py and tests/billing/test_invoice.py in its Where
     When the per-Task command runs for demo
     Then it prints a line that names AGENTS.md as a rule file
     And a line that names three of those four test files, and not test_invoice.py
   ```

   **Proof**: test

   ```gherkin
   Scenario: CTX-08.S2 nothing to read
     Given a fixture repository with no rule file and no test file, and a feature demo with an unticked Task
     When the per-Task command runs for demo
     Then its rule-files line and its nearest-tests line each say that none was found
   ```

   **Proof**: test

   ```gherkin
   Scenario: CTX-08.S3 a code file with no tests in its own folder
     Given a fixture repository whose only tests are tests/billing/test_tax.py and tests/shipping/test_route.py, and a feature demo whose next Task names src/billing/invoice.py and a new tests/invoices/test_invoice.py in its Where
     When the per-Task command runs for demo
     Then its nearest-tests line names tests/billing/test_tax.py before tests/shipping/test_route.py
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

3. **AGENT-03**: The skills that start a named agent type SHALL have the agent start it even when the harness does not list it, and stop and tell the user only when that start fails.

   ```gherkin
   Scenario: AGENT-03.S1 only a failed start stops the skill
     Given the final spec-review and code-review skills and the Piece that closes Execute
     When a reader looks in each for what to do when the named agent type is not in the harness's list
     Then each says to start it anyway, and to stop and tell the user only when that start fails
     And none allows another agent type or a prompt written by the main agent
   ```

   **Proof**: inspect

   **Changed**: 2026-12-21 by fit-smaller-models (D-fit-smaller-models.8): a harness can hide an installed agent from its list.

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

2. **FAIL-02**: WHEN a verification fails THEN the Main path SHALL have the agent put the failed items to the user one per turn, with items that share one cause and one fix as one item, record each decision in the Grilling Record, and plan a fix Ticket only after the last decision.

   ```gherkin
   Scenario: FAIL-02.S1 no fix is planned before the user has decided every item
     Given the final Piece that follows verification
     When a reader follows it for a report with three failed items
     Then the agent asks about one item per turn, with the options "fix the Change" and "change the Spec"
     And items that share one cause and one fix are put as one item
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

### P1: A smaller model does quality work by the five lenses ⭐ MVP

**User Story**: As the user, I want a smaller model to grill, model the domain, design, test and write code the way the skills intend, so that what it builds is quality work.

**Why P1**: D-fit-smaller-models.64. Judged by these lenses, none of six runs was quality work (`docs/research/small-model-quality-eval.md`).

**Acceptance Criteria**:

1. **DOM-01**: WHEN a grill starts in a repository that has a glossary THEN the Main path SHALL have the agent state, before its first question about the feature, each Relationship and Rule of the glossary that names a term the request touches and what the feature does to it, and put each change, and each case the glossary does not decide, to the user as a question.

   ```gherkin
   Scenario: DOM-01.S1 the grill works from the glossary
     Given the final grilling skill and the Piece that starts Specify
     When a reader follows them for a request that touches a Rule of the glossary
     Then the agent states the Relationships and Rules the request touches before any other question about the feature
     And the terms the request touches are the ones it names and every term a Relationship ties to them
     And the statement is a table with one row per glossary line and no row for a group of lines, shown in the agent's first message and written into the record's Context
     And each row gives the glossary line, a cell that starts with keeps, changes or undecided, and the question that asks about it
     And keeps stands alone in its cell, and a reason, a condition or an exception to the line's "every", "only" or "never" makes the row changes
     And a row that says changes or undecided is a question to the user, and a row that says keeps leads to none
   ```

   **Proof**: inspect

2. **DOM-02**: WHEN an answer settles a term, a Relationship or a Rule THEN the Main path SHALL have the agent write it into `CONTEXT.md` before it asks the next question.

   ```gherkin
   Scenario: DOM-02.S1 the glossary is written during the grill
     Given the final grilling and domain-modeling skills
     When a reader follows the steps between an answer and the next question
     Then a term, Relationship or Rule the answer settled is written into CONTEXT.md before the next question is asked
     And no step leaves glossary changes for the end of the grill
     And every question entry of a record ends with a Glossary line that quotes what was written, or says no change
     And the entry's Answer line holds only what the user picked, and a choice the agent made is recorded as a default decided by the agent
   ```

   **Proof**: inspect

3. **ASK-01**: The grill SHALL have the agent ask nothing that the request already answers and, in Specify, nothing about how the code is shaped.

   ```gherkin
   Scenario: ASK-01.S1 what the grill does not ask
     Given the final grilling skill and the Piece that starts Specify
     When a reader looks for the questions the agent may not ask
     Then a question the request already answers is not asked
     And a question about the code's shape, such as a route's name or a module, is left to Design
   ```

   **Proof**: inspect

4. **EDGE-01**: WHEN the agent writes the Scenarios of a criterion THEN the Main path SHALL have it go through the kinds of boundary of that criterion, write a Scenario for each boundary whose outcome the criteria already decide, and list the edge-case Scenarios it added when it presents the spec.

   ```gherkin
   Scenario: EDGE-01.S1 a boundary the criteria decide becomes a Scenario
     Given the final Pieces that write and present the spec
     When a reader follows them for a criterion that has a boundary
     Then the Piece names the kinds of boundary the agent looks for in every criterion
     And a boundary whose outcome the criteria decide becomes a Scenario without a question to the user
     And each criterion carries a Boundaries line that gives, for each kind, a Scenario, a question or none
     And the presentation of the spec lists the edge-case Scenarios the agent added
     And the Piece opens by having the agent run the boundaries command for the code the behavior runs through
   ```

   **Proof**: inspect

5. **EDGE-02**: The Pieces that write the criteria SHALL have a criterion that states a business rule say who does what to which term of the glossary and what is then true, and name no method, route, status code or function; what another system depends on on the wire SHALL be a criterion of its own.

   ```gherkin
   Scenario: EDGE-02.S1 a rule and its wire contract are two criteria
     Given the final Pieces that write the criteria and the Scenarios
     When a reader looks for how a criterion and a Scenario are worded
     Then a criterion that states a business rule says who does what to which term of the glossary and what is then true
     And it names no method, route, status code or function
     And a status code or the shape of a payload that another system depends on is a criterion of its own, never joined to the rule with "and"
     And only the Scenarios of such a contract criterion name the wire
     And the example of a concrete value in the step that writes criteria is a value in the domain's terms
   ```

   **Proof**: inspect

6. **SEP-01**: The Design Pieces SHALL state, before the simplicity rules, that business rules are kept apart from the communication infrastructure they are reached through, in the Core and in the Periphery, and that the simplicity rules never argue against that separation.

   ```gherkin
   Scenario: SEP-01.S1 the separation comes before the simplicity rules
     Given the final Design Pieces
     When a reader reads them from the top
     Then the rule that business rules are kept apart from communication infrastructure is stated before the simplicity rules
     And it holds for the Core and for the Periphery
     And the Pieces say the simplicity rules never argue against it
   ```

   **Proof**: inspect

   ```gherkin
   Scenario: SEP-01.S2 the reviewers do not argue against the separation
     Given the final review-rules.md, which both reviewers read first
     When a reader looks for what a reviewer raises about structure
     Then keeping a part's own logic apart from the interface it talks through is never raised as Periphery with core-level structure, as an abstraction between parts that never change apart, or as a Middle Man
   ```

   **Proof**: inspect

7. **DES-01**: WHEN Design starts THEN the Main path SHALL have the agent put to the user a table of the business rules the criteria state, with the module that holds each rule, the interface it is reached through and what its Scenarios are tested by calling; the approach when real alternatives exist; a choice that another system will have to follow; and a pattern when it removes lines, files, concepts or cases.

   ```gherkin
   Scenario: DES-01.S1 the design is grilled
     Given the final Design Pieces
     When a reader follows them from the start of Design to the written design
     Then the Core question is a table with one row per business rule: the rule, the module that holds it, the interface it is reached through, and what its Scenarios are tested by calling
     And the table holds business rules only, and a wire contract is no row
     And no Interface file that the phase-start block lists stands as a rule's module, and keeping a rule in one is not among the options
     And the fourth column names the rule's own module
     And real alternatives for the approach are the options of one question
     And a choice that another system will have to follow, such as a route or a payload, is a question to the user
     And a pattern is proposed as a question that says what it removes
   ```

   **Proof**: inspect

8. **TEST-01**: The test rule SHALL have a test build its Given, reset state and assert through the public interface of the module that holds the business rule, and SHALL forbid a test that names a private part of production code, that only asserts a configuration value or a declared shape, or that asserts what a fake received when the behaviour is not a message sent outside the system.

   ```gherkin
   Scenario: TEST-01.S1 what a test may reach and assert
     Given the final tdd skill
     When a reader looks for how a test reaches the code and what it may assert
     Then the Given, the reset and the assertions go through the public interface of the module that holds the business rule
     And a test or a fixture that names a private part of production code is forbidden
     And a test that only asserts a configuration value or a declared shape is forbidden
     And a test asserts what a fake received only when the behaviour is a message sent outside the system
     And the skill shows one bad and one good test of the same Scenario
     And a test never sets a field on an object the code returned
   ```

   **Proof**: inspect

9. **CONV-01**: WHEN the agent is about to write code or tests for a Task THEN the Main path SHALL have it read first the repository's rule files and the nearest existing code and tests and follow their layout, naming and style, and SHALL have the commit body claim a search only when one ran in that Task.

   ```gherkin
   Scenario: CONV-01.S1 the agent reads what exists before it writes
     Given the final Pieces of Tasks and Execute
     When a reader follows them up to the first line of code or test of a Task, and then to its commit
     Then the agent has been told to read the repository's rule files, the code next to the file it changes and the nearest existing tests
     And to follow their layout, naming and style in what it writes
     And the per-Task command's short rules say the same
     And the commit body has a Searched line, with the command and its result, only for a search run in that Task
     And otherwise it has a Reuse line that names the row of the design's reuse table
     And no step asks for a Read line
   ```

   **Proof**: inspect

10. **LENS-01**: The rules the two reviewers judge by and the Verifier's instructions SHALL together hold, for each of the five lenses of D-fit-smaller-models.64, a check that names what to compare or which command to run.

   ```gherkin
   Scenario: LENS-01.S1 each lens has a concrete check
     Given the final review-rules.md, which both reviewers read first, and agents/verifier.md
     When a reader looks in them for each of the five lenses
     Then each lens has at least one check that names what to compare or which command to run
     And the Verifier lists a test or fixture that names a private part of production code apart from the failed items
     And it treats a test that only asserts a fake, a configuration value or a declared shape as a gap on its Scenario's row
     And the reviewers' report has a Lens checks table with one row per Lens that says what was compared and the result
     And for the boundary "meanwhile" the reviewers list the Waiting points of the touched code
     And the Verifier's Scenario table has a column for how each test makes its When happen, written from the test's code before it is compared with the Scenario
     And the Verifier treats a test that reaches its Then by another path than its Scenario's When as a gap
     And it lists production code that only tests use apart from the failed items
   ```

   **Proof**: inspect

11. **SEP-02**: The Piece that plans the Tasks and the Piece that works one Task SHALL each state that a business rule goes into the module that holds it, apart from the interface it is reached through.

   ```gherkin
   Scenario: SEP-02.S1 a feature without a design still reads the separation
     Given the final tasks-1-plan.md and execute-2-task.md
     When a reader follows them for a Small feature that has no design
     Then where a Task's files are chosen, a business rule goes into the module that holds it, apart from the interface it is reached through
     And the Piece that works one Task says the same before code is written
     And a feature without a design puts the table of business rules to the user at the start of Tasks and writes it under a Core heading at the top of tasks.md
     And a change with no business rule says so in one line
   ```

   **Proof**: inspect

12. **EDGE-04**: IF the criteria do not decide the outcome at a boundary THEN the Main path SHALL have the agent ask the user when the boundary bears on the purpose or on a hard-to-reverse decision, and otherwise settle it by the simplest rule, write its Scenario and list it as a default when it presents the spec.

   ```gherkin
   Scenario: EDGE-04.S1 an open boundary is asked only when it matters
     Given the final Pieces that write and present the spec
     When a reader follows them for a boundary whose outcome the criteria do not decide
     Then a boundary that bears on the purpose or on a hard-to-reverse decision is a question to the user
     And any other open boundary is settled by the simplest rule and written as a Scenario
     And each question asked and each default settled at this step is appended to the record under a Spec writing heading
     And the presentation of the spec lists the defaults settled
   ```

   **Proof**: inspect

13. **EDGE-05**: WHEN the agent looks for the boundary "meanwhile" of a criterion THEN the Main path SHALL have it write one row for each Waiting point the boundaries command printed, and put each case it finds to the user as a risk to handle or to accept, and never write it as a Scenario the user was not asked about.

   ```gherkin
   Scenario: EDGE-05.S1 what can happen meanwhile is found from the Waiting points
     Given the final Piece that writes the Scenarios
     When a reader follows it for the boundary of the kind "meanwhile"
     Then the agent writes a table under the record's Spec writing heading with one row per Waiting point the boundaries command printed
     And each row says whether the action can overlap that Waiting point, what the user sees when it finishes after the action, and the Scenario or question
     And a case is put to the user with the options to handle it or to accept the risk, one question per criterion that lists its cases
     And the Boundaries line gives a question or none for that kind, never a Scenario the user was not asked about
     And none is allowed only when no row of the table says the action can overlap
   ```

   **Proof**: inspect

14. **RISK-01**: WHEN the agent runs the risk check THEN the Main path SHALL have it write one line per risk into the Grilling Record's Context, with the concrete case in the feature, `no case`, or `settled by` an active Decision, and ask only a case that is not settled.

   ```gherkin
   Scenario: RISK-01.S1 the risk check leaves a line per risk in the record
     Given the final Piece that starts Specify
     When a reader follows its risk check
     Then the agent writes one line per risk into the record's Context under a Risks heading
     And a line holds the concrete case, who or what triggers it and what goes wrong, or no case, or settled by with the ID of the active Decision that settles it
     And the risks include copies that go stale, such as another open page, a cache or a subscriber
     And only a case that is not settled is a question, with the options to handle it or to accept the risk
     And nothing of the list is written into the spec
   ```

   **Proof**: inspect

15. **EDGE-06**: WHEN a criterion is about a failure THEN the Main path SHALL have the agent write a Scenario in which the user's next ordinary action after the failure works as it did before.

   ```gherkin
   Scenario: EDGE-06.S1 after a failure the next action still works
     Given the final Piece that writes the Scenarios
     When a reader follows it for a criterion about a failed action
     Then the boundary "afterwards" asks for a Scenario in which the user's next ordinary action, after the failure, works as it did before
   ```

   **Proof**: inspect

16. **EDGE-07**: The Piece that writes the Scenarios SHALL have a Given hold only what its outcome depends on and what the interface can build.

   ```gherkin
   Scenario: EDGE-07.S1 a Given holds what the outcome needs and the interface builds
     Given the final Piece that writes the Scenarios
     When a reader looks for what a Given may hold
     Then a Given names a state the system can be in and that the interface can build
     And it holds only the facts the Scenario's outcome depends on
   ```

   **Proof**: inspect

17. **OWN-01**: The Pieces that write the criteria and the design SHALL state that a rule or a fact about a term of the glossary belongs to the part that owns the term, whoever calls, and that the code has one type per term.

   ```gherkin
   Scenario: OWN-01.S1 the owner of a term holds its rules and its facts
     Given the final Pieces that write the criteria and the design
     When a reader looks for who holds a rule or a fact about a term of the glossary
     Then a rule about a term is a criterion for the part that owns the term, whoever calls, and a caller may repeat the check and never holds it alone
     And a fact about a term is kept by the part that owns the term, and keeping it elsewhere, such as in a browser's storage or a cache, is never recommended
     And the code has one type for each term of the glossary
   ```

   **Proof**: inspect

18. **SEP-03**: The Design Pieces SHALL state that the state a rule reads and writes lives in an object the interface creates and moves with the rule when the rule leaves an Interface file, and that a rule's failure is an error named in the glossary's terms.

   ```gherkin
   Scenario: SEP-03.S1 a rule keeps its state and names its own errors
     Given the final Design Pieces
     When a reader looks for where a rule's state lives and how its failure is named
     Then the state a rule needs lives in an object that the interface creates and hands to the rule, never in module-level variables
     And when a rule moves out of an Interface file, all the state it reads and writes moves with it
     And a rule's failure is an error named in the glossary's terms, never a built-in error of the storage behind it
   ```

   **Proof**: inspect

19. **TEST-02**: The test rule SHALL say that a business rule is tested by calling the module that holds it, that nothing in production code exists only for tests, that a test makes its Scenario's When happen as written, that one test proves one Scenario, and that a fake holds no rule.

   ```gherkin
   Scenario: TEST-02.S1 what else the test rule says
     Given the final tdd skill and the Design Pieces
     When a reader looks for where a business rule is tested and what a test and a fake may do
     Then a Scenario of a business rule is proven by calling the module that holds the rule, and the code it is reached through gets a test only for what another system depends on
     And production code holds no function, parameter or flag that only tests use, and no markup is chosen to keep a test helper unchanged
     And a test makes its Scenario's When happen as written, and a test that reaches its Then by another path proves another Scenario
     And one test proves one Scenario, and a status code or wire shape that another system depends on is asserted by the test of a Scenario that names it
     And a fake answers what the test tells it to and holds no rule of the system under test
   ```

   **Proof**: inspect

20. **STATE-01**: The per-Task rules SHALL say that state changes only when the call it depends on has succeeded, or is undone when that call fails.

   ```gherkin
   Scenario: STATE-01.S1 state follows the call it depends on
     Given the final per-Task command and the Piece that works one Task
     When a reader looks in the per-Task rules for when state may change
     Then they say that state changes only when the call it depends on has succeeded, or is undone when that call fails
   ```

   **Proof**: inspect

21. **MOVE-01**: WHEN a Task moves code that no test covers THEN the Main path SHALL have the plan first name Scenarios, as Unchanged Behavior, for the rules the Task moves, proven through the module they move to.

   ```gherkin
   Scenario: MOVE-01.S1 a Task pins what it moves
     Given the final Piece that plans the Tasks
     When a reader follows it for a Task that moves code no test covers
     Then the plan first names Scenarios under Unchanged Behavior for the rules the Task moves
     And those Scenarios are proven through the module the rules move to
   ```

   **Proof**: inspect

22. **DOUBT-01**: IF a detail of a Scenario's Given cannot be built through the interface and no Then of that Scenario depends on it WHEN the agent works a Task THEN the Main path SHALL have it reword the detail in the spec to what the interface builds and say so in the commit body, without stopping the Task.

   ```gherkin
   Scenario: DOUBT-01.S1 an unbuildable detail of a Given does not stop the Task
     Given the final Piece that works one Task
     When a reader follows its doubt rule for a Given that names a detail the interface cannot build and that no Then depends on
     Then the agent rewords the detail in the spec to what the interface builds and notes it in the commit body, and the Task goes on
     And a Given whose substance cannot be built, anything that shows the plan itself is wrong, and every line of tasks.md still stop the Task and go to the user
   ```

   **Proof**: inspect

23. **SCOPE-02**: The Piece that starts Specify SHALL have the scope reasoning count a business rule with no module of its own as an architectural choice.

   ```gherkin
   Scenario: SCOPE-02.S1 a new business rule is an architectural choice
     Given the final Piece that starts Specify
     When a reader looks for when the agent recommends Small
     Then a business rule that has no module of its own yet counts as an architectural choice
     And an Interface file the phase-start block lists is no home for one
   ```

   **Proof**: inspect

**Independent Test**: Run the quality trial and judge its artifacts by the five lenses.

---

### P1: What the loop tried is specified and tested ⭐ MVP

**User Story**: As the user, I want the changes the small-model loop tried to be part of the plan, with tests for what its scripts do, so that the prototype becomes reviewed work.

**Why P1**: D-fit-smaller-models.67.

**Acceptance Criteria**:

1. **LOOP-01**: WHEN `retire_scenarios.py` runs for the feature that owns the Scenarios THEN it SHALL mark each Scenario it is told to retire `**Proof**: retired`, keep its text, add a `Changed` line that names the retiring feature and the reason, and leave a blank line before a note that follows the Scenario; told to retire the unproven Scenarios, it SHALL retire only the `test` Scenarios whose one fault is that no test proves them.

   ```gherkin
   Scenario: LOOP-01.S1 the listed Scenarios are retired
     Given a fixture repository whose feature alpha owns the test Scenarios ALPHA-01.S1 and ALPHA-01.S2
     When the retire command runs for alpha, by beta, with a reason and the ID ALPHA-01.S1
     Then ALPHA-01.S1 carries the proof type retired and a Changed line that names beta and the reason
     And its Given, When and Then are unchanged
     And ALPHA-01.S2 is unchanged
   ```

   **Proof**: test

   ```gherkin
   Scenario: LOOP-01.S2 only the unproven Scenarios are retired
     Given a fixture repository whose feature alpha owns ALPHA-01.S1, which a test proves, ALPHA-01.S2, which no test claims, ALPHA-02.S1, an inspect Scenario with no row in a report, and ALPHA-03.S1, which two tests claim
     When the retire command runs for alpha, by beta, with a reason, for every unproven Scenario
     Then ALPHA-01.S2 carries the proof type retired
     And ALPHA-01.S1, ALPHA-02.S1 and ALPHA-03.S1 are unchanged
   ```

   **Proof**: test

   ```gherkin
   Scenario: LOOP-01.S3 a note after a retired Scenario stays apart
     Given a fixture spec in which a Superseded note follows the Scenario ALPHA-01.S1 directly
     When the retire command retires ALPHA-01.S1
     Then a blank line stands between the Scenario's Changed line and the Superseded note
   ```

   **Proof**: test

2. **LOOP-02**: IF the repository has no default branch and no base is given WHEN the verification-context command runs THEN it SHALL take as the diff base the last commit that changed a Spec Review report of the feature.

   ```gherkin
   Scenario: LOOP-02.S1 the base falls back to the Spec Review's commit
     Given a fixture repository with no main or master branch, whose feature demo has a committed spec-review-1.md and a later commit that changes code
     When the verification-context command runs for demo with no base
     Then its diff base is the last commit that changed spec-review-1.md
   ```

   **Proof**: test

3. **LOOP-03**: The spec gate SHALL read the criteria of a section across the deeper sub-headings inside it.

   ```gherkin
   Scenario: LOOP-03.S1 a criterion under a sub-heading is checked
     Given a spec whose Acceptance Criteria section holds a deeper sub-heading, and under it a criterion with no Scenario
     When the spec gate checks the spec
     Then it exits 1 and names that criterion
   ```

   **Proof**: test

4. **LOOP-04**: The grill SHALL have the agent write every question in its reply's text as the last thing in the turn, never answer a question it could not ask, and ask the scope in fixed words whose two options build the same feature.

   ```gherkin
   Scenario: LOOP-04.S1 how a question reaches the user
     Given the final grilling skill and the Piece that starts Specify
     When a reader looks for how a question reaches the user
     Then every question is written in the reply's text as the last thing in the turn
     And a question the agent could not ask is never the agent's to answer
     And the scope question is given as fixed words whose two options build the same feature
   ```

   **Proof**: inspect

5. **LOOP-05**: The Main path SHALL state that a tool or harness message telling the agent to continue without the user is never Execution Approval, and that with no Spec Review no message is read as a waiver of the review.

   ```gherkin
   Scenario: LOOP-05.S1 no message stands in for the user's go-ahead
     Given the final SKILL.md of spec-driven and the Piece that starts Execute
     When a reader looks for what counts as the go-ahead to build
     Then a tool or harness message that says to continue without the user is not a go-ahead
     And with no Spec Review, no message is read as a waiver of the review
   ```

   **Proof**: inspect

6. **LOOP-06**: WHEN accepted Findings are applied THEN the Main path SHALL have the agent put to the user a question that a Finding says was never asked, and commit the plan edits on their own before it ends the turn.

   ```gherkin
   Scenario: LOOP-06.S1 after the Dispositions
     Given the final Piece that follows a review
     When a reader follows it for an accepted Finding that says a question was never asked
     Then the agent asks the user that question and never answers it itself
     And the edits that apply the accepted Findings are committed on their own before the turn ends
     And a Scenario added while applying Findings follows the Scenario step's rules: the code is read first, and its Given is a state the interface builds
   ```

   **Proof**: inspect

7. **LOOP-07**: The Piece that writes the spec SHALL have the agent use the spec template and not an older spec's layout, and write an `## Unchanged Behavior` criterion only for a behaviour the user named.

   ```gherkin
   Scenario: LOOP-07.S1 the spec follows the template
     Given the final Piece that writes the spec
     When a reader looks for the layout a spec takes and for when Unchanged Behavior is written
     Then the spec is written from the Piece's template and not from an older spec's layout
     And an Unchanged Behavior criterion is written only for a behaviour the user named
   ```

   **Proof**: inspect

8. **LOOP-08**: WHEN a verification fails THEN the Main path SHALL give no option to leave an error in another feature's Scenarios for later, and SHALL have a fix Task that adds a Scenario come first in its fix Ticket.

   ```gherkin
   Scenario: LOOP-08.S1 fixes after a failed verification
     Given the final Piece that follows verification and the Trigger file on Tickets
     When a reader follows them for a failed item in another feature's Scenarios and for a fix Task that adds a Scenario
     Then the options for the failed item are to fix the Change or to change the Spec, with none to leave it for later
     And the fix Task that adds a Scenario is listed first in its fix Ticket
   ```

   **Proof**: inspect

9. **LOOP-09**: The Pieces SHALL state again each rule whose sentence the loop removed to stay under the word limit.

   ```gherkin
   Scenario: LOOP-09.S1 the rules the loop cut are back
     Given the final Pieces and the list of removed sentences in design.md
     When a reader looks in the Pieces for each rule on that list
     Then each rule is stated in a Piece
   ```

   **Proof**: inspect

10. **LOOP-10**: The test loop SHALL have the agent write the test of one Scenario per step, and SHALL say what it does when a test passes before its code exists.

   ```gherkin
   Scenario: LOOP-10.S1 one Scenario per step
     Given the final tdd skill
     When a reader looks for the step that writes a test
     Then the tests of several Scenarios are never written in one step
     And a test that passes before its code exists is fixed, or said to be covered by an earlier cycle's code, or told to the user when the behaviour was there before the Task
   ```

   **Proof**: inspect

**Independent Test**: Run the script tests, and read the Pieces against the loop's iteration notes in `docs/research/small-model-loop/`.

---

### P1: The judgements that varied between runs are backed by a script ⭐ MVP

**User Story**: As the user, I want the judgements a smaller model made differently from run to run to rest on facts a script prints and on a stop for the wrong answer, so that the quality of the work does not depend on which run I get.

**Why P1**: D-fit-smaller-models.94, .95, .99 and .100.

**Acceptance Criteria**:

1. **CORE-01**: IF the plan's table of business rules names an Interface file as the module that holds a rule THEN the workflow SHALL refuse the plan, naming the file and the library that marks it.

   ```gherkin
   Scenario: CORE-01.S1 a rule in an Interface file is refused
     Given a repository whose src/app/api.py imports fastapi, and a feature demo whose design.md has a table of business rules that names src/app/api.py as the module of the rule "A cancelled Order is removed"
     When the plan's table of business rules is checked for demo
     Then the plan is refused
     And the refusal names design.md, the rule, and src/app/api.py as an Interface file that imports fastapi
   ```

   **Proof**: test

   ```gherkin
   Scenario: CORE-01.S2 the table of a feature without a design is checked too
     Given a repository whose src/app/api.py imports fastapi, and a feature demo with no design.md whose tasks.md opens with a Core section whose table names src/app/api.py as the module of that rule
     When the plan's table of business rules is checked for demo
     Then the plan is refused
     And the refusal names tasks.md and src/app/api.py as an Interface file
   ```

   **Proof**: test

   ```gherkin
   Scenario: CORE-01.S3 a rule in a module of its own is accepted
     Given a repository whose src/app/orders.py imports no library that marks an Interface file, and a feature demo whose table names src/app/orders.py as the rule's module and "orders.py" as what its Scenarios are tested by calling
     When the plan's table of business rules is checked for demo
     Then the plan is accepted
   ```

   **Proof**: test

2. **CORE-02**: IF the plan's table says that a rule's Scenarios are tested by calling something other than the rule's module THEN the workflow SHALL refuse the plan, naming that module.

   ```gherkin
   Scenario: CORE-02.S1 a rule proven outside its module is refused
     Given a repository whose tests are Python files, and a feature demo whose table holds a rule in src/app/orders.py and says its Scenarios are tested by calling "the route, through the test client"
     When the plan's table of business rules is checked for demo
     Then the plan is refused
     And the refusal says the rule is proven somewhere other than its module src/app/orders.py
   ```

   **Proof**: test

   ```gherkin
   Scenario: CORE-02.S2 a page script that only the browser can test is accepted
     Given a repository whose tests are Python files, and a feature demo whose table holds a rule in src/app/page.js, tested "through the browser tests"
     When the plan's table of business rules is checked for demo
     Then the plan is accepted
   ```

   **Proof**: test

3. **CORE-03**: WHEN a row of the plan's table of business rules names a Decision that its Grilling Record marks as decided by the user THEN the workflow SHALL accept that row.

   ```gherkin
   Scenario: CORE-03.S1 a Decision of the user lets a row through
     Given a repository whose src/app/api.py imports fastapi, and a feature demo whose table names src/app/api.py as a rule's module in a row that also names D-demo.3, which the record marks as decided by the user
     When the plan's table of business rules is checked for demo
     Then the plan is accepted
   ```

   **Proof**: test

   ```gherkin
   Scenario: CORE-03.S2 a Decision of the agent does not
     Given the same repository and table, where the record marks D-demo.3 as decided by the agent
     When the plan's table of business rules is checked for demo
     Then the plan is refused, and the refusal names src/app/api.py as an Interface file
   ```

   **Proof**: test

   ```gherkin
   Scenario: CORE-03.S3 a Decision that no record holds does not
     Given the same repository and table, where no record holds a Decision D-demo.3
     When the plan's table of business rules is checked for demo
     Then the plan is refused, and the refusal names src/app/api.py as an Interface file
   ```

   **Proof**: test

4. **CORE-04**: WHEN the phase-start command runs for `tasks` or `execute` on a plan the workflow refuses THEN it SHALL print a line that starts with `STOP:` and holds each refusal, and SHALL exit 1.

   ```gherkin
   Scenario: CORE-04.S1 the Tasks phase does not start on a refused plan
     Given a fixture repository whose src/app/api.py imports fastapi and whose feature demo has a design.md table that names src/app/api.py as a rule's module
     When the phase-start command runs for the phase tasks and the feature demo
     Then it exits 1
     And its output starts with "STOP: fix the design first" and names src/app/api.py
   ```

   **Proof**: test

   ```gherkin
   Scenario: CORE-04.S2 Execute does not start on a refused plan
     Given the same fixture repository
     When the phase-start command runs for the phase execute and the feature demo
     Then it exits 1 and its output starts with "STOP: fix the design first"
   ```

   **Proof**: test

   ```gherkin
   Scenario: CORE-04.S3 Design starts while the table is still being written
     Given the same fixture repository
     When the phase-start command runs for the phase design and the feature demo
     Then it exits 0 and its output holds no STOP line
   ```

   **Proof**: test

5. **CTX-09**: WHEN the phase-start command runs for `specify` or `design` with paths THEN the block SHALL hold one line for each Interface file under those paths, naming the file and the libraries that mark it.

   ```gherkin
   Scenario: CTX-09.S1 the design block lists the Interface files
     Given a fixture repository whose src/app/api.py imports fastapi
     When the phase-start command runs for the phase design and the path src/app/
     Then the block holds one Interface file line that names src/app/api.py and fastapi
   ```

   **Proof**: test

   ```gherkin
   Scenario: CTX-09.S2 no Interface file under the paths
     Given a fixture repository whose src/app/orders.py imports no library that marks an Interface file
     When the phase-start command runs for the phase design and the path src/app/
     Then the block holds one line that says no Interface file was found in the paths
   ```

   **Proof**: test

   ```gherkin
   Scenario: CTX-09.S3 a test file is not listed
     Given a fixture repository whose tests/test_api.py imports fastapi and whose src/app/orders.py imports no library that marks an Interface file
     When the phase-start command runs for the phase design and the paths src/app/ and tests/
     Then the block holds no Interface file line that names tests/test_api.py
   ```

   **Proof**: test

6. **CTX-10**: WHEN the phase-start command runs as `boundaries` with paths THEN it SHALL print one line for each Waiting point of the source files under those paths, with the file, the line number and the line's text.

   ```gherkin
   Scenario: CTX-10.S1 the boundaries command prints the Waiting points
     Given a fixture repository whose src/app/page.js awaits a fetch on its line 2
     When the phase-start command runs for boundaries and the path src/app/
     Then the output holds one Waiting point line that names src/app/page.js:2
   ```

   **Proof**: test

   ```gherkin
   Scenario: CTX-10.S2 no Waiting point under the paths
     Given a fixture repository whose src/app/orders.py waits for nothing
     When the phase-start command runs for boundaries and the path src/app/orders.py
     Then the output holds one line that says no Waiting point was found in the paths
   ```

   **Proof**: test

   ```gherkin
   Scenario: CTX-10.S3 more Waiting points than the list shows
     Given a fixture repository whose src/app/many.js holds 32 lines that each await a call
     When the phase-start command runs for boundaries and the path src/app/many.js
     Then the output holds 30 Waiting point lines and one line that says 2 more are not shown
   ```

   **Proof**: test

7. **CTX-11**: WHEN the `--paths` flag is given more than once THEN the phase-start command SHALL use the paths of every flag.

   ```gherkin
   Scenario: CTX-11.S1 a repeated paths flag keeps every path
     Given a fixture repository whose src/app/page.js awaits a fetch and whose src/app/api.py imports fastapi
     When the phase-start command runs for boundaries with "--paths src/app/page.js --paths src/app/api.py"
     Then the output holds the Waiting point line of src/app/page.js
     And it holds the Interface file line of src/app/api.py
   ```

   **Proof**: test

8. **PROOF-01**: IF a `**Proof**:` line names a Scenario ID THEN the spec gate SHALL fail with a message that says to give each Scenario's fence its own Proof line.

   ```gherkin
   Scenario: PROOF-01.S1 a Proof line that names Scenarios fails the spec gate
     Given a spec.md whose criterion has one Proof line that reads "test (DEMO-01.S1); inspect (DEMO-01.S2)"
     When validate_spec.py runs on it
     Then it exits 1
     And its output says to give each fence its own Proof line
   ```

   **Proof**: test

   ```gherkin
   Scenario: PROOF-01.S2 a Proof line with a note and no Scenario ID passes
     Given a spec.md whose Proof line reads "inspect (no test can exercise a prompt)"
     When validate_spec.py runs on it
     Then it exits 0 with no error
   ```

   **Proof**: test

**Independent Test**: Check a plan whose table of business rules names a route file, and see it refused; name a Decision of the user in the row, and see it accepted; run the phase-start command for Tasks on the refused plan, and see it stop.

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

3. **TRIAL-02**: WHEN the other Tasks are done THEN one run SHALL be made with GLM 5.3 Flash on opencode and the installed result, on a request that no earlier run has used, with a stand-in user who answers as the user's Decisions require and challenges the model, and a report SHALL judge the result by the five lenses and say which planted faults the model's tests caught.

   ```gherkin
   Scenario: TRIAL-02.S1 the run after the build is judged by the five lenses
     Given docs/research/small-model-quality-loop/after-the-build.md
     When a reader looks at how the run was made and what it found
     Then it says the run used GLM 5.3 Flash on opencode, a fresh clone, a throwaway home and the skills as installed from this branch
     And it names the request, says that no earlier run used it, and says why its feature can show all five lenses
     And it has one section for each of the five lenses, with a verdict and evidence from the run's own artifacts
     And it lists each answer where the stand-in departed from the model's recommendation, and each challenge with how the model took it
     And each lens's verdict is given for what the model produced before any challenge, and its section says what changed after one
     And it lists the faults the judge planted in what the model built, and for each whether the model's tests caught it
     And it names the folder where the run's sessions are saved
     And it lists what fell short as items for the user to decide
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
| DOM-01 | P1: A smaller model does quality work by the five lenses | T69, T72 | In Tasks |
| DOM-02 | P1: A smaller model does quality work by the five lenses | T70, T71 | In Tasks |
| ASK-01 | P1: A smaller model does quality work by the five lenses | T69 | In Tasks |
| EDGE-01 | P1: A smaller model does quality work by the five lenses | T74, T75 | In Tasks |
| EDGE-02 | P1: A smaller model does quality work by the five lenses | T75 | In Tasks |
| SEP-01 | P1: A smaller model does quality work by the five lenses | T76, T82 | In Tasks |
| DES-01 | P1: A smaller model does quality work by the five lenses | T76, T77 | In Tasks |
| TEST-01 | P1: A smaller model does quality work by the five lenses | T78 | In Tasks |
| CONV-01 | P1: A smaller model does quality work by the five lenses | T81 | In Tasks |
| LENS-01 | P1: A smaller model does quality work by the five lenses | T82, T83 | In Tasks |
| LOOP-01 | P1: What the loop tried is specified and tested | T64 | In Tasks |
| LOOP-02 | P1: What the loop tried is specified and tested | T65 | In Tasks |
| LOOP-03 | P1: What the loop tried is specified and tested | T66 | In Tasks |
| LOOP-04 | P1: What the loop tried is specified and tested | T67 | In Tasks |
| LOOP-05 | P1: What the loop tried is specified and tested | T67 | In Tasks |
| LOOP-06 | P1: What the loop tried is specified and tested | T67 | In Tasks |
| LOOP-07 | P1: What the loop tried is specified and tested | T67 | In Tasks |
| LOOP-08 | P1: What the loop tried is specified and tested | T67 | In Tasks |
| LOOP-09 | P1: What the loop tried is specified and tested | T69, T72, T78, T83 | In Tasks |
| TRIAL-02 | P1: The shrink is tried on the smaller model | T85 | In Tasks |
| CTX-07 | P1: The author gets each phase's facts from a script | T68 | In Tasks |
| CTX-08 | P1: The author gets each phase's facts from a script | T79, T80 | In Tasks |
| SEP-02 | P1: A smaller model does quality work by the five lenses | T86, T81 | In Tasks |
| EDGE-04 | P1: A smaller model does quality work by the five lenses | T75 | In Tasks |
| EDGE-05 | P1: A smaller model does quality work by the five lenses | T75 | In Tasks |
| LOOP-10 | P1: What the loop tried is specified and tested | T78 | In Tasks |
| RISK-01 | P1: A smaller model does quality work by the five lenses | T72 | In Tasks |
| EDGE-06 | P1: A smaller model does quality work by the five lenses | T75 | In Tasks |
| EDGE-07 | P1: A smaller model does quality work by the five lenses | T75 | In Tasks |
| OWN-01 | P1: A smaller model does quality work by the five lenses | T76 | In Tasks |
| SEP-03 | P1: A smaller model does quality work by the five lenses | T76 | In Tasks |
| TEST-02 | P1: A smaller model does quality work by the five lenses | T78 | In Tasks |
| STATE-01 | P1: A smaller model does quality work by the five lenses | T81 | In Tasks |
| MOVE-01 | P1: A smaller model does quality work by the five lenses | T86 | In Tasks |
| DOUBT-01 | P1: A smaller model does quality work by the five lenses | T81 | In Tasks |
| SCOPE-02 | P1: A smaller model does quality work by the five lenses | T72 | In Tasks |
| CORE-01 | P1: The judgements that varied between runs are backed by a script | T88 | In Tasks |
| CORE-02 | P1: The judgements that varied between runs are backed by a script | T89 | In Tasks |
| CORE-03 | P1: The judgements that varied between runs are backed by a script | T90 | In Tasks |
| CORE-04 | P1: The judgements that varied between runs are backed by a script | T91 | In Tasks |
| CTX-09 | P1: The judgements that varied between runs are backed by a script | T92 | In Tasks |
| CTX-10 | P1: The judgements that varied between runs are backed by a script | T93 | In Tasks |
| CTX-11 | P1: The judgements that varied between runs are backed by a script | T94 | In Tasks |
| PROOF-01 | P1: The judgements that varied between runs are backed by a script | T87 | In Tasks |

**ID format:** `[CATEGORY]-[NUMBER]` (`PIECE-NN`, `TRIG-NN`, `STOP-NN`, `SCOPE-NN`, `CTX-NN`, `DISC-NN`, `AGENT-NN`, `GATE-NN`, `FAIL-NN`, `REV-NN`, `SONAR-NN`, `GONE-NN`, `RETIRE-NN`, `RULE-NN`, `NEIGH-NN`, `ORDER-NN`, `TRIAL-NN`, `DOC-NN`, `KEEP-NN`, `DOM-NN`, `ASK-NN`, `EDGE-NN`, `SEP-NN`, `DES-NN`, `TEST-NN`, `CONV-NN`, `LENS-NN`, `LOOP-NN`, `RISK-NN`, `OWN-NN`, `STATE-NN`, `MOVE-NN`, `DOUBT-NN`, `CORE-NN`, `PROOF-NN`)

**Status values:** Pending → In Design → In Tasks → Implementing → Verified

**Coverage:** 92 total, 92 mapped to tasks, 0 unmapped
