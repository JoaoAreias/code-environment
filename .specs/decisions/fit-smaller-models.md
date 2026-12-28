# fit-smaller-models · Shrinking and simplifying the skills so a smaller model can follow them

- **Date**: 2026-12-11 to 2026-12-22
- **Started from**: spec-driven Specify (`/spec-driven`), Claude Code, branch `fix/simplify-skill-for-smaller-agents`
- **Specs**: `fit-smaller-models`
- **Binds**: project
- **Areas**: `skills/`, `agents/`, `install.sh`, `render-adapters.js`, `README.md`, `CONTEXT.md`, `tests/`
- **Status**: active

## Context

**Purpose**: A smaller model does quality work the way the skills intend, judged by the five lenses of D-fit-smaller-models.64. Skills that are small and simple enough for it to follow are the means, and what serves the eleven Outcomes stays protected. (The first sentence was added on 2026-12-21, when the user said the point had been missed; until then the purpose read from "The skills are small" on.)

The user works with Claude at home and with a smaller model at work: GLM 5.3 Flash through OpenRouter, on opencode. They said the spec-driven workflow does not work as reliably there. On 2026-12-11 one full run of the workflow by that model was recorded, and the user asked to plan how to fix the skills so that the agent follows the plan.

What the repository and the trial showed at the start:

- The trial report is `docs/research/small-model-trial-glm.md`. GLM built a correct Change (46 tests pass, every validator exits 0) and made 13 mistakes against the workflow's rules on the way.
- The mistakes that nobody caught were all breaches of rules that exist only as prose: a false "graphify is not installed" claim, an improvised reviewer prompt, an `## Unchanged Behavior` criterion nobody asked for, design and tasks written without a stop, a Verifier that waived 34 `--all` errors, 6 injected faults where the standard tier says 1 to 3, three tests written before any code, and stale Status fields (report, section "Mistakes").
- The mistakes that were caught were caught by something that executes or by an independent agent: a Task's gate, `validate_tasks.py`, the Spec Reviewer.
- The workflow's text is 56,224 words across `skills/spec-driven/`, `skills/grilling/`, `skills/domain-modeling/`, `skills/tdd/`, the two review skills and `agents/` (`wc -w`, 2026-12-12). The largest files are `specify.md` (6,236 words), `implement.md` (5,728), `tasks.md` (5,056), `SKILL.md` (3,900) and `validate.md` (3,865).
- In the trial, GLM's main agent read 12 skill files, about 33,000 words. It never read `decisions.md` or `standards.md`, although `specify.md:51` and `specify.md:62` tell it to follow them, nor `tickets.md` or `sub-agents.md`. The false graphify claim and the skipped graph search both come from rules in `standards.md` section 4.
- `prep_review.py:138` (`ensure_graphify`) already checks for graphify with a script, for the reviews only. Specify has no such check.
- `skills/spec-review/SKILL.md:13` and `skills/code-review/SKILL.md:14` name a sub-agent type and do not say what to do when the harness lacks it. `install.sh:3` assumes omp reads the Claude agent files; in the trial omp offered no `spec-reviewer` agent.
- The search for an existing capability (`graph_queries.py symbols --match graphify,harness,agent,render,stop,gate,phase,verifier,status,traceab,order,depend,preflight,doctor,check`, then `rg`) found the validators and `prep_review.py` and nothing that addresses smaller models. This is not a Redundant Feature.

What the audit showed (`docs/research/skill-audit.md`, 2026-12-12, with section tables under `docs/research/skill-audit/`):

- Of 56,224 words, about 7,900 can stay as they are, about 23,700 can be said in far fewer words, about 14,700 are not needed on a normal run, about 6,300 are rules a script could check, and about 3,500 serve nothing. The estimate after treatment is about 19,300 words on the main paths and about 5,000 behind triggers.
- In the trial every pass-or-fail check ran, and every skipped or faked step was prose. The model read the reference named for the phase it was entering and never a side reference.
- The 13 Critical Rules are restated in at least 286 places.
- `prep_review.py` computes for the reviewers what the author is told to work out by reading.
- `validate_state.py` passes a report with a GAP row and "Overall: Not Ready", and one with no sensor (`docs/research/skill-audit/validate-state-cases/`).
- The Verifier has no agent file and no script-built brief; the author writes its prompt.
- The reviewers' nine dimensions are not the nine outcomes of D-fit-smaller-models.3: five outcomes have a dimension; low coupling, reuse of libraries and frameworks, and minimal change are barely checked or not at all; Communication and Thought Partnership map to no outcome.
- This repository's three feature specs hold 220 Scenarios, 163 of them `inspect` Scenarios about what the skill files say.
- The Lessons store holds 25 candidates and no confirmed Lesson.

What the second audit showed (51 independent Opus sub-agents, one per file, 2026-12-15; reports under `docs/research/skill-audit/per-file/`):

- Across 51 files and 75,476 words: 14,015 words can be saved by shortening, 19,573 state something another place also states, and 1,469 serve no purpose.
- 231 contradictions were claimed, 61 with high confidence: 17 between a file and a script, 50 inside one file, 164 between two files. A sample of the high-confidence claims was read against the cited lines and held.
- The 28 workflow files carry 148 of the contradictions; the six skills that hand their result to the workflow carry 58; the four unrelated skills carry 25.

Forces and constraints: the skills must work in Claude Code and opencode, and in omp where that is cheap. All three active records bind `skills/`: `grill-in-spec-driven`, `adopt-sdd-ideas` and `prevent-overengineering`. Two of their Decisions were broken in the trial as written: D-adopt-sdd-ideas.14 (`--all` fails on any break) and D-prevent-overengineering.1 (nothing is added without a Need). The legacy sources `docs/adr/0001` to `0003` apply as well.

Outside sources used: `docs/research/small-model-trial-glm.md` (uncommitted, written 2026-12-11), and the saved sessions of that trial under `~/Documents/sdd-trials/2026-12-11-glm-5.3-flash-omp/`, which stay outside this repository because it is public.

## Session path

### Q1 · What must be true for a smaller model once this feature is done?
- **Options**: (a) The result is protected: a deviation that can make the Spec or the Change wrong is prevented or caught before the user relies on it, and a rule whose breach changes nothing is deleted, not enforced. (b) Every rule is followed: the smaller model performs each step the skills prescribe, bookkeeping and step order included, the way Claude does. (c) The workflow shrinks to fit: rules and text are cut until a smaller model follows what is left, accepting that some protections go.
- **Recommended**: (a), binds feature. The deviations that matter are the ones that hid a risk from the user; stale Status fields and the fault count changed nothing, so enforcing them would add machinery with no Need.
- **Answer**: none of them as written. "It's between (b) and (c): we want to have most of it protected, but the skill has definitely grown to something way too large to be handled by these models; we have to shrink and simplify it, focusing on maintaining what's essential." → D-fit-smaller-models.1

### Q2 · What happens, by default, to a part of the workflow that is not essential?
- **Options**: (a) It moves out of the main path: it stays in the repo, in a file the model opens only when a named trigger occurs, such as "publish tickets" or a teammate's plan as input; the files every run reads keep one line for the trigger and nothing else; a part is deleted only when a later question of this grill settles that for it. (b) It is deleted: it leaves the skills, and getting it back means planning it again; a part is kept as an on-demand file only when a later question settles that for it.
- **Recommended**: (a), binds project. A smaller model reads the same amount on a normal run under both options, and (a) leaves every earlier Decision standing and is undone with one edit. Its cost is that the repo's total text stays about as large, and each moved part depends on a one-line trigger that the model can still miss.
- **Answer**: (a). → D-fit-smaller-models.2

### Q3 · Which protections are essential, so that they stay in the main path?
- **Options**: (a) Ten protections: the grill; reading the Decisions that already bind; search before adding; the Need rule; Scenarios as the contract with one test per `test` Scenario; Design for the Core at Medium scope and above; atomic Tasks with a gate; Execution Approval after a human-run Spec Review; the independent Verifier with `validate_state.py`; the human-run Change Review. Everything else moves out: Tickets, the Lessons layer, pause and resume, foreign and legacy plans with the Kiro and OpenSpec interop, changes to earlier Specs, Execute with batch workers and the model tiers, the extras of Complex scope, property-based tests and the mocking details, contests and ESCALATE. (b) Those ten plus Tickets and Lessons, because both run on every feature today. (c) A smaller set: the ten without search before adding, Design for the Core and the Change Review.
- **Recommended**: (a), binds project. Each of the ten is an ADR, a rule whose breach hid a risk in the trial, or a step that produced the correct result; Tickets and Lessons only added overhead in the trial. The cost is at work, where the product team follows Tickets, so their trigger has to fire reliably.
- **Answer**: none of them. The user set a different test for what is essential: "The main goal of the spec driven workflow is to score well on those rubrics that the verifier scores the model in. We want software that is free of bugs, minimizes coupling, respects the design, uses the libraries and frameworks instead of re-implementing everything from scratch, tests that are actually useful, favours simplicity, is honest about what it is doing, thinks of true edge cases, changes only what's needed; these are things that I want to maintain. I want my coding agents to act like a staff engineer would. So we should audit the skills for things that contribute to that. Also one option we always have is to decompose the skill and load it incrementally as we are using it." → D-fit-smaller-models.3, D-fit-smaller-models.4
- **Agent's reading, to be corrected by the user if wrong**: "the rubrics that the verifier scores" are the nine dimensions the Spec Reviewer and the Change Reviewer judge (`skills/spec-driven/references/finding-format.md:25`), not the Verifier's Scenario check. Loading the skill incrementally is noted as an option and is not yet decided.

### Q4 · Your nine outcomes describe the software that gets built. Is anything outside them essential too?
- **Options**: (a) Add one outcome, "the Change is what you actually asked for": the grill and the Decisions stay essential, and the trail (the complete Session path of a Grilling Record, commit bodies, the Communication dimension) stays only where a later step or a person reads it. (b) Add both: that outcome, and "leaves a readable trail". (c) Add neither: only the nine count, and the grill shrinks to what serves them.
- **Recommended**: (a), binds project. The purpose of the previous feature was software "more adherent to what I actually want", and the grill is the only step that finds that out. The trail costs a lot for what it returns: the record format is 2,171 words and nothing checks it.
- **Answer**: (b). "We need the readable trail to be referenced in the future and in case of compactions." → D-fit-smaller-models.5

### Q5 · How is the main path cut into files?
- **Options**: (a) One file per phase, as today, but shrunk: the main path stays at six files, estimated at 1,300 to 2,800 words each after the cuts, and the layout does not change. (b) Pieces by moment of use: each phase file is cut where the moments differ (what to do before the first question, how to write the spec with its template, the per-Task cycle, the close of Execute), which makes about 15 pieces, none above about 1,100 words; each piece ends by naming the next one, the per-Task piece is opened again at every Task, and a piece never points sideways to another file.
- **Recommended**: (b), binds project. It answers a need the trial showed: the per-Task rules were read once and lost by the time most Tasks ran. The cost is more files to keep in step, and every hand-off line is a place where the model can stop following.
- **Answer**: (b). → D-fit-smaller-models.6

### Q6 · Who gives the author the facts a phase needs?
- **Options**: (a) The model looks them up, as today; the pieces tell it what to check, in fewer words. (b) A script prints them at the start of each phase: whether graphify is installed and the graph is fresh, the project's rule files, the current choice of each Decision that binds the area, the confirmed Lessons, the skill's own path, and which piece to open next; it reports and does not block. (c) The same script also guards the hand-offs: it refuses to print a phase's block when the previous phase's gate has not passed.
- **Recommended**: (b), binds project. It removes the three lookups GLM got wrong (graphify, the skill's path, the read rule) and replaces about 1,400 words of instructions in the planning files alone. No need for (c) can be named from the trial: GLM ran every gate and waited for Execution Approval without being forced to. The cost of (b) is a new script mode to build and test, and the model can still skip running it.
- **Answer**: (b). → D-fit-smaller-models.7

### Q7 · Where do the three independent agents get their fixed instructions?
- **Options**: (a) From a named agent type, with a stop: the Verifier gets an agent file like the reviewers', `install.sh` renders all three per harness (omp included if its format allows), and when the harness does not have the agent type the skill stops and tells the user. (b) From the script: it prints the agent's whole instructions followed by the context, and the main agent passes that text unchanged to any sub-agent the harness offers; it works on every harness, and the reviewers' tool limits (D-adopt-sdd-ideas.7) would no longer apply. (c) Both: a named agent type where the harness has one, and the script-printed instructions where it does not. Under every option the script of D-fit-smaller-models.7 also builds the Verifier's context.
- **Recommended**: (a), binds project. It extends the mechanism the reviewers already use, keeps their tool limits, and gives a smaller model one simple rule: no agent, stop. The cost is that a review or a verification cannot run on a harness until its agents are rendered there. Option (c) removes that cost but adds a choice between two paths, which is what GLM got wrong.
- **Answer**: (a). → D-fit-smaller-models.8

### Q8 · Who enforces the cross-feature check?
- **Options**: (a) The completion gate runs it: `validate_state.py` runs the Scenario check for the feature and for every feature, and fails when either fails; in `personal_assistant` no feature can complete until its 34 unproven Scenarios are retired. (b) The Verifier, as today: the gate checks only the report, and the rule stays a sentence in the Verifier's brief. (c) The gate runs it, but breaks in other features only warn, which changes D-adopt-sdd-ideas.14.
- **Recommended**: (a), binds project. It makes the rule already decided in D-adopt-sdd-ideas.14 true by running it; the trial showed the prose version being waived. The cost is the one-time cleanup in any repository that carries old breakage, starting with `personal_assistant`.
- **Answer**: (a). → D-fit-smaller-models.9
- **Said by the agent before the question, as a default**: `validate_state.py` passes a report that says "Overall: Not Ready"; this feature fixes that. → D-fit-smaller-models.10

### Q9 · What happens to the 163 Scenarios that pin the skills' text?
- **Options**: (a) Row by row, as D-adopt-sdd-ideas.2 and .4 say: this feature's spec lists each affected Scenario as retired and restates every surviving rule as a Scenario of its own, which could mean 163 rows and a hundred or more restated Scenarios. (b) Retired in bulk: one row per earlier feature retires all of its `inspect` Scenarios about skill text, a Task marks each one `retired`, and this feature writes its own Scenarios about structure and behavior, not about sentences; this needs an exception to D-adopt-sdd-ideas.4 for this feature. (c) Left as they are: the earlier specs keep Scenarios that are no longer true.
- **Recommended**: (b), binds feature. It is the only option that does not carry the growth mechanism into the new files. The cost is that no Scenario pins an individual rule's wording any more: a rule could be lost in the rewrite, and only the audit tables and the Spec Review would catch it.
- **Answer**: (b). → D-fit-smaller-models.11

### Q10 · After the shrink, what keeps the skills from growing back?
- **Options**: (a) A test enforces a word budget: a unit test fails when a main-path piece is above its limit, or when the main path as a whole is above its budget; raising a limit takes a visible edit to the test. (b) The Spec Reviewer checks it: under Simplicity, a plan that adds prompt text has to name what it removes or why the text must grow; no script. (c) Nothing: the skills are shrunk once, and later features are trusted to keep them short.
- **Recommended**: (a), binds project. In the trial every check a script ran held, and every rule left to a reader's judgment was at risk; (b) is a rule of the second kind. The cost is that someone has to pick the numbers, and text can dodge the budget by moving behind a trigger unless the trigger files get a limit as well.
- **Answer**: (a). → D-fit-smaller-models.12

### Q11 · Do the reviewers get checks for the three outcomes that have almost none?
- **Options**: (a) Fill the three gaps and keep the nine dimensions: use of libraries and frameworks, low coupling and minimal change each get a check under an existing dimension (for example, the minimal-change check compares the files a Change touched with the files its Tasks named); the report format and the dimension names stay, so old reports stay valid. (b) Replace the nine dimensions with the eleven outcomes: the reviewers judge exactly that list; the report format, both agent files and D-prevent-overengineering.30 change. (c) Leave the reviewers' checks alone: this feature only shrinks, and the three gaps stay.
- **Recommended**: (a), binds project. The user stated these outcomes, so each new check has a Need, and (a) is the smallest change that gives every outcome a check. The cost is that two lists remain, the outcomes and the dimensions, and they have to be kept mapped to each other.
- **Answer**: (a). → D-fit-smaller-models.13

### Q12 · What happens to the three kinds of text the audit marked as serving nothing?
- **Options**: The three kinds are fields that are written and never read (the traceability table's Status column, the `Status: Draft` lines in `design.md` and `tasks.md`, the "Test count" boxes, and four sections of the `tasks.md` template: the Phase Execution Map, the Granularity Check, the Diagram Cross-Check and the Co-location table), dead reference text (`context-limits.md`, `code-analysis.md`, the Tips sections), and history written as instruction ("no pace menu", "never write an ADR"). (a) Delete all three; the two Tips bullets that hold a rule found nowhere else move into the step they belong to. (b) Delete the dead text and the history, but keep the fields and have a script fill them from the commits and the Verifier's report. (c) Delete nothing: they move behind triggers like every other non-essential part.
- **Recommended**: (a), binds project. Nothing reads these fields today, so computing them would build a script for output with no reader; the trail the user wants is the Grilling Record and the commit history, and neither depends on them. The cost is that a plan file no longer shows its own status: progress is read from the ticked Task boxes and the Verifier's report.
- **Answer**: (a). → D-fit-smaller-models.14

### Q13 · Where does the agent end its turn during planning?
- **Options**: (a) After each planning phase: it presents the spec and stops, presents the design and stops, then presents the tasks and stops; each stop is also where the next piece is opened. (b) Only where it owes the user a question: after the spec it goes on to Design and stops at the Core question, then runs through to the end of Tasks and stops once, before `/spec-review`. (c) Nowhere: it plans straight through, as GLM did, and the Spec Review is the checkpoint.
- **Recommended**: (a), binds project. A fixed stop is a rule a smaller model can follow, while (b) asks it to judge whether it owes a question, and GLM got that judgment wrong. The stop after the spec also shows the user the Scenarios, which the grill never does, before a design is built on them. The cost is two more replies from the user per feature.
- **Answer**: (a). → D-fit-smaller-models.15

### Q14 · What part does a second trial play in this feature?
- **Options**: (a) Evidence, as the last Task: the same request is replayed with GLM 5.3 Flash on opencode, in a fresh clone, with the new skills installed into a throwaway config folder; a report says which of the first trial's mistakes came back; the feature can complete whatever the result, and what came back is put to the user like review Findings. (b) A gate: the same run, but the feature is not done while a targeted mistake comes back; each one becomes a fix Task and the trial runs again, up to three rounds. (c) Not part of this feature: it ships on its tests and the Verifier's reading, and the user asks for a trial when they want one.
- **Recommended**: (a), binds feature. The trial is the only evidence that speaks to the purpose, so it belongs in the feature. As a gate, one noisy run could start the kind of fix loop the last feature's Verifier rounds turned into. The cost is that the feature can be called done while a targeted mistake still comes back.
- **Answer**: (a). → D-fit-smaller-models.16

### Glossary (2026-12-15)
- The terms this grill settled were written to `CONTEXT.md` under a new heading, "Skill layout": **Outcome** (D-fit-smaller-models.3, .5), **Main path** and **Trigger file** (D-fit-smaller-models.2), and **Piece** (D-fit-smaller-models.6), with one Rule: skill text stays in the Main path only when it contributes to an Outcome.

### Q15 · Should plans and reports written before this change keep passing the gates?
- **Options**: (a) Handle it: the gates read both shapes; an old report's verdict is taken from its `Overall:` line, an old plan that still has the deleted fields and sections passes, and only plans written after the change must have the new shape. (b) Accept the risk: only the new shape passes, and a feature verified before the change fails the completion gate until someone edits its report by hand or verifies it again.
- **Recommended**: (a), binds project. A gate that rejects every earlier feature on install day would block work that has nothing to do with this change. The cost is that the gate carries two ways of reading a verdict for as long as old reports exist.
- **Answer**: (a). The user added a requirement of their own in the same reply: "One thing you are not asking me but I want it covered. I want the current skills to be audited for verbose instructions that could be simplified, and useless instructions that do not serve any purpose and can be removed." → D-fit-smaller-models.17, D-fit-smaller-models.18

### Q16 · How far does the audit have to go?
- **Options**: (a) As it stands: the 28 files are rewritten from the existing section verdicts, and the other ten skills are left alone. (b) Add the six workflow skills (`diagnosing-bugs`, `codebase-design`, `improve-codebase-architecture`, `grill-with-docs`, `prototype`, `setup-spec-driven`): they get the same audit and join this feature's rewrite; the four unrelated skills stay out. (c) Go down to single instructions first: a second pass over the 28 files lists every verbose or useless instruction, quoted, with its shorter wording or "remove", for the user to rule on before the spec is written. (d) Both (b) and (c).
- **Recommended**: (b), binds feature. The same smaller model loads those six skills in the same workflow. Option (c) was not recommended: the files are rewritten into pieces anyway, so a list of several hundred quoted sentences would be read once and thrown away.
- **Answer**: none of them. "I want a loop to run across all files, with an independent subagent; each sub-agent should write a report on what's too verbose, what contradicts other skills and what's already covered by other skills. Afterwards you will evaluate the reports and grill me on those." → D-fit-smaller-models.19

### Second audit (2026-12-15)
- 51 independent Opus sub-agents audited one file each (D-fit-smaller-models.19). The agent evaluated the reports: 231 claimed contradictions (17 against a script, 50 inside one file, 164 between two files), 14,015 words that can be shortened, 19,573 covered elsewhere, 1,469 with no purpose. A sample of eight high-confidence claims was read against the cited lines and held. The agent said it would fix every contradiction that has one right side (the script, a glossary term, an active Decision) without asking, and put six real choices to the user.

### Q17 · Which files does this feature rewrite?
- **Options**: (a) All 51. (b) The 28 workflow files plus the 15 files of the six neighboring skills (`diagnosing-bugs`, `codebase-design`, `improve-codebase-architecture`, `grill-with-docs`, `prototype`, `setup-spec-driven`); in the four unrelated skills (`caveman`, `escrita-natural`, `research`, `resolving-merge-conflicts`) only the confirmed contradictions are fixed. (c) Only the 28 workflow files; the other 23 keep their reports for a later feature.
- **Recommended**: (b), binds feature. The same smaller model loads the six neighboring skills in the same flow, and they carry 58 contradictions, some of which block the workflow itself. The four unrelated skills serve other purposes. The cost over (c) is about 11,500 more words to rewrite.
- **Answer**: (b). → D-fit-smaller-models.20

### Q18 · How many scopes does the workflow keep?
- **Options**: (a) Two, Small and Full: Design runs for Full, and for Small only when the change holds an architectural choice; one spec template for both, whose optional sections appear only when they have content, and the same closure gate; research and the walkthrough stay as trigger files, opened by their own conditions and not by a scope; this changes D-prevent-overengineering.19 and .39, which name four sizes. (b) Four, as today, with the contradictions fixed: the table in `SKILL.md` is corrected to what the files do, both templates stay, and the Small template gains the missing sections. (c) None: every feature gets a spec, a design and tasks, and the scope question disappears.
- **Recommended**: (a), binds project. It keeps the one fork that changes what happens and removes three labels a smaller model has to interpret; merging the two templates removes about 800 words and five of the reported contradictions. The cost is that "Large" and "Complex" are lost as a signal of how deep to go.
- **Answer**: (a). → D-fit-smaller-models.21

### Q19 · Who may change a Decision the agent made?
- **Options**: (a) The agent, in the open: Design may change one, and so may the handling of an accepted Finding; the agent rewrites the Decision in place with a `Changed` line and names the change in its summary to the user; a Decision the user made changes only when the user says so. (b) Only the user: every change to any Decision is a question first, including a change to one of the agent's defaults.
- **Recommended**: (a), binds project. These Decisions are the ones judged not worth a question when they were made, so asking before each change would bring back the questions the grill was told to skip. The cost is that a default the user saw at the shared-understanding check can change later without a question, visible in the `Changed` line and the summary.
- **Answer**: (a). → D-fit-smaller-models.22

### Q20 · What does the agent do after the Verifier fails a feature?
- **Options**: (a) It stops and shows the user: it presents the gaps and the fix Ticket it proposes and ends its turn, and builds the fixes only when the user says so. (b) It fixes and re-verifies without asking, for up to three rounds, and comes to the user only after the third failed round. (c) It decides by the kind of fix: a fix that only touches code or tests runs at once, and a fix that has to change the Spec waits for the user.
- **Recommended**: (a), binds project. A failed verification means the code and the plan disagree, and which of the two is wrong is the user's call; a fixed stop is also the simplest rule for a smaller model. The cost is one more reply per failed round, even when the fix is a single line.
- **Answer**: (a), with a change. "I like (a) but I don't want it asking on every deviation; there should be a way of writing which items failed validation, and then after the full Verifier run it should grill me on each of the items so I can make a decision." → D-fit-smaller-models.23

### Q21 · What independently checks low coupling, design fit, reuse, simplicity and minimal change?
- **Options**: (a) The Change Review, with or without SonarQube: when SonarQube is not connected the review still runs and its report says the Sonar evidence is missing; the Verifier's "Code Quality" tick table is removed. (b) The Change Review, with SonarQube still required; the tick table is removed too, so on a harness without SonarQube nothing independent checks the five outcomes. (c) The Verifier as well: its table stays and every row has to cite `file:line` evidence, which makes the Verifier a second reviewer on every feature.
- **Recommended**: (a), binds project. The user named these outcomes as the goal, and a check that cannot start protects nothing; unverified ticks are the kind of false statement the audit found most often. The cost is that a review without SonarQube is weaker on duplicated code and security hotspots, and it reverses the earlier rule that SonarQube is required evidence.
- **Answer**: (a), with a change. "Let's do it like that; when SonarQube isn't connected it should ask me what I want to do. I can then tell it to run without SonarQube, or fix the Sonar not running issue." → D-fit-smaller-models.24

### Q22 · What happens to the Lessons layer?
- **Options**: (a) It stays, behind triggers, with one set of rules: the phase-start script prints the confirmed Lessons, writing moves to a trigger file the main agent opens after a review with accepted Findings or after the failed verification items are decided, and the Verifier writes no Lessons. (b) It becomes read-only: confirmed Lessons are still printed, no agent writes new ones, and the user adds one by hand. (c) It is deleted: the reference, the script and the loading step go, and the existing stores are left as files nothing reads.
- **Recommended**: first (a), binds project, as the default of D-fit-smaller-models.2 and because two Lessons were confirmed and applied in another repository.
- **Answer (first round)**: "I'm thinking (c). I don't like the lessons that it has been recording, and I think the specs + graphify should be enough with a much richer and complete context. I'm not sure on that decision, so I want to hear your opinion before making it."
- **The agent's opinion, after reading the 40 recorded Lessons**: delete it. 2 of 40 were ever confirmed, so 38 were written and never read; what recurs belongs in the skill (a general rule) or in a Decision (a project rule); at least five of this repository's 25 only say to keep restated rules in step, which one home per rule makes moot; nothing checks a Lesson (two pairs are the same sentence twice, and the script accepts any source); and a confirmed Lesson enters every later plan without the user having decided it. The one real loss is the Reviewer Lesson that stops a rejected Finding from being raised again; a rejected Finding whose reason is a rule for the future is recorded as a Decision under `## Review` instead.
- **Recommended (second round)**: (c), binds project. The cost is that a mistake repeated across features is no longer caught by any mechanism; the user has to notice it and ask for a rule.
- **Answer**: (c). → D-fit-smaller-models.25

### Q23 · What happens to the repro when a diagnosis hands off to Specify?
- **Options**: (a) It is written down, not kept as a file: the hand-off puts the exact command and the minimal failing input into the Grilling Record's Context and removes the repro file from the working tree; Specify turns it into a Scenario and Execute writes that Scenario's test, red first. (b) It is committed, as its own commit before Specify starts; the test suite is then red on the branch until the fix lands, and the validators see a test that claims no Scenario. (c) It stays uncommitted, and `prep_review.py` gets an exception for repro files.
- **Recommended**: (a), binds project. It needs no new rule in any script and matches how the workflow already proves a fix, by a Scenario's test. The cost is that Execute writes the failing test again instead of reusing the file.
- **Answer**: none settled yet. "Leaning towards (b), but also: if we can write a test that gets red and we are reproducing an error, that itself is a scenario. The red test is a real expectation that we are violating, so we should write down that scenario. Test scenarios shouldn't need a spec to survive; they should be able to exist on their own." The glossary defines a Scenario as an example of an Acceptance Criterion, identified within its Spec, so the agent asked the question again with options that say where such a Scenario lives.

### Q23 · Where does a Scenario live when no Spec holds it? (second round)
- **Options**: (a) In the test, until the fix's Spec exists: the diagnosis commits the red test with its Given/When/Then written in it, Specify then puts that same Scenario into the bug fix's Spec and gives it its ID, and the Spec owns it from then on; the glossary, `docs/adr/0002` and the validators stay as they are. (b) In the test, for good: a test that carries a complete Given/When/Then is a Scenario in its own right, with or without a Spec, and the validators protect it like any other; this changes `docs/adr/0002` and the glossary, and any test can then be protected by writing Given/When/Then into it. (c) In a Scenario file outside any feature, for example under `.specs/scenarios/`, read by the validators; a new kind of artifact and a feature in its own right.
- **Recommended**: (a) for this feature, binds project. It commits the repro and writes the violated expectation down as a Scenario when it is found; the other two change what the contract is, which is hard to reverse and not needed to shrink the skills, and would be recorded as a deferred idea and planned separately.
- **Answer**: (b). "We could also add a comment describing the production issue that generated the test, but if we had a production issue we do have a given/when (the scenario we are evaluating) and a then (the expectation we had and we are violating). The rule in docs/adr/0002 was to prevent tests that only assert their own test, or assert a simple configuration, which are useless, but they should not prevent us from creating a real test that catches a real bug that slipped through before."
- **Note by the agent**: `docs/adr/0002` gives its reason as Legacy Paths kept alive by Implementation-Coupled Tests. The rule against a test that only asserts a configuration value or its own mock is a separate one (D-prevent-overengineering.18 and .35), and it would still apply to a test whose Scenario lives only in the test.

### Q24 · When is the Scenario that lives only in a test built?
- **Options**: (a) As its own feature, right after this one: this feature records the user's decision and reasoning as a deferred idea; until the new feature is built, `diagnosing-bugs` commits the red test with its Given/When/Then and a comment naming the production issue, and Specify copies that Scenario into the fix's Spec, which today's validators accept. (b) In this feature: the glossary, the rule of `docs/adr/0002` and three validators change here too, and the grill gains four questions (how such a Scenario is identified, who may change or retire it, how a bug fix's Spec refers to it, and what keeps an agent from protecting any test by writing Given/When/Then into it).
- **Recommended**: (a), binds feature. This feature is meant to shrink the skills, and its second trial is meant to show whether the shrink helped; a change to the test contract in the same run would make that trial unreadable. The cost is that, until the next feature, a bug's Scenario is protected only once a Spec has adopted it.
- **Answer**: (a). → D-fit-smaller-models.26. Deferred idea, for a feature of its own: a test that carries a complete Given/When/Then is a Scenario in its own right, with or without a Spec.

### Q25 · What scope does this feature get?
- **Options**: (a) Large, under today's four names, which becomes Full once this feature lands; Design runs, covering the Core and the three structures. (b) Complex, which adds a research step in Design and an interactive walkthrough during Execute. (c) Medium: Design is briefer, and the task list is meant to stay under about ten Tasks.
- **Recommended**: (a), binds feature. The feature rewrites 43 skill and agent files into pieces, changes four scripts, adds a Verifier agent and a phase-start script mode, and ends with a trial; the research is already done in the trial report and both audits, so Complex would add steps with nothing left to find out.
- **Answer**: (a). → D-fit-smaller-models.27

### Shared-understanding check
- The agent stated the purpose (the skills are small and simple enough for a smaller model to follow, and what serves the eleven Outcomes stays protected) and the Core (the Main path, cut into Pieces, and the script that hands each phase its facts), and listed the user's Decisions in 22 lines.
- Defaults the agent listed for branches never asked: the word limits (D-fit-smaller-models.29); the order that settles a contradiction with one right side (.30); one home per rule (.31); the completion gate reading the report's own verdict (.10); Tickets staying in every plan, and the list of Trigger files (.32); the Verifier writing only its report, with the fault count as a number (.33); a decision on a failed item being "fix the Change" or "change the Spec", recorded in the Grilling Record (.34); templates showing only required sections (.35); the installer's path token (.36); missing graphify stopping the phase (.37); a Task naming its code file and its test file without a warning (.38); and how the second trial runs (.39). The Core is recorded as .28.
- Deferred ideas the agent listed: a Scenario that lives only in a test, as a feature of its own right after this one; and retiring the 34 unproven Scenarios in `personal_assistant`, in that repository.
- The user corrected none of the defaults and confirmed: "Yes".
- While writing the spec the agent settled one more default, the word limit for the neighboring skills (D-fit-smaller-models.40).

### Design (2026-12-15)

#### Where does the Core live?
- **What Design found first**: `render-adapters.js` already renders every file under `agents/` for Claude Code and opencode with the tool limits, so a new `agents/verifier.md` needs no renderer change for those two. omp reads agent files from `~/.omp/agent/agents`, in Markdown with a header (name, description, tools, spawns), which the installer can write; the comment in `install.sh` that omp reads the Claude files is wrong. Laid out piece by piece from the audit's figures, the Main path comes to about 19,600 words against the limit of 20,000.
- **Options**: (a) In folders, with no list to maintain: each workflow skill keeps `SKILL.md` as its entry Piece, its other Pieces go in `pieces/`, its Trigger files in `triggers/`, and `references/` goes away; a file's folder says what it is and the `Next:` lines carry the order; the phase-start command is a new script, `phase_start.py`, which reuses `prep_review.py`'s functions, and `prep_review.py` gains a `verify` mode that builds the Verifier's context. (b) In a manifest: one file lists every Piece in order with its phase, reader and word limit, the script and the tests read it, and the files stay under `references/`. (c) In file names: the files stay in `references/` with a `piece-` or `trigger-` prefix.
- **Recommended**: (a), binds project. A folder cannot drift from the file it holds, while a manifest is a second copy of the order the `Next:` lines already state, and hand-kept copies are where the audit found the stale data. The cost is that every path under `references/` changes, so links in earlier specs and records point at files that no longer exist.
- **Answer**: (a). → D-fit-smaller-models.41

#### Do the plan templates drop three hand-kept copies?
- **What Design found first**: three things the model types by hand although another file or a script already holds them. The spec's Decisions table repeats the Grilling Record (2,618 of this spec's 8,835 words), and in the trial the model's file edits failed while adding rows to it. The Requirement Traceability table repeats a mapping `tasks.md` holds and `validate_tasks.py` checks. The Execution Plan diagram and the `Depends on` fields both draw an order the Task list already has; the one validator failure in the trial's planning was a mismatch between the two.
- **Options**: (a) All three go: a new spec links its record and keeps only the Assumptions table, it has no traceability table, Tasks run in the order listed, and a Ticket's `Blocked by` is the only dependency notation; plans written before the change still pass. (b) Only the two tables go; the diagram and `Depends on` stay. (c) None go; only what D-fit-smaller-models.14 decided is deleted.
- **Recommended**: (a), binds project. Each copy costs words in every plan and has to be kept in step by a model that has shown it does not keep them in step; removing the diagram also removes two validator rules that only compare the copies with each other. The costs are that a reader opens the Grilling Record to see a spec's Decisions, which changes D-grill-in-spec-driven.3, and that a Task can no longer state a dependency on anything but its place in the list.
- **Answer**: (a). → D-fit-smaller-models.42

#### Design choices made without a question
- The agent settled nine more choices as Decisions marked `Decided by: agent`: where the fact-finding functions live (D-fit-smaller-models.43), how a file's kind is told (.44), what the phase-start block holds (.45), how the validators tell an older plan (.46), how omp gets the agents (.47), that a rule wins over its own example (.48), that `tdd` stays the home of the test loop (.49), how the trial is run (.50), and that the scripts carry out the read rule while its text becomes a Trigger file (.51). `design.md` holds the list of the 61 high-confidence contradictions, merged into 46 rows, with the side that wins each.

### Spec Review SR1 grill (2026-12-15)
- The reviewer raised 19 Findings (7 Major, 11 Minor, 1 Cosmetic). The agent checked the evidence of seven of them against the repository (the counts of SR1-F1 and SR1-F3 and the cited lines of SR1-F2, SR1-F9, SR1-F13, SR1-F14 and SR1-F17) and found no evidence against any Finding. It recommended accepting all 19 and put five choices to the user.
- **SR1-F3**: (a) one line per binding Decision, with its ID and title, plus the full text of the feature's own record; (b) the full Choice of every binding Decision, as planned. The agent added a fact the record had left out: the question behind D-fit-smaller-models.7 showed the user a figure of about 7,650 words for this repository, and the measured figure is 10,835. Recommended (a). Answer: (a). → D-fit-smaller-models.7, .45, .51
- **SR1-F4**: (a) the script prints the legacy decision sources that exist, and the two discovery listings run at the start of Specify and in the Spec Review; (b) every phase and every review keeps running both. Recommended (a). Answer: (a). → D-fit-smaller-models.45, .51, D-grill-in-spec-driven.17, .19
- **SR1-F8**: (a) one baseline run of the skills as they were, on opencode; (b) only marking the mistakes the harness caused. Recommended (a). Answer: (a). → D-fit-smaller-models.16
- **SR1-F9**: (a) three faults for every feature; (b) the critical tier stays and the user names a feature as critical when approving execution. Recommended (b). Answer: (b). → D-fit-smaller-models.53
- **SR1-F10**: the Verifier keeps the reviewers' ban on the Edit tool, or gets Edit back; the omp agents get a `tools` list without editing, or none. Recommended the ban kept and the list given. Answer: both as recommended. → D-fit-smaller-models.8, .47
- The user's answer to all 19: "accept all".
- The agent did not record Lessons from these Findings, because D-fit-smaller-models.25 deletes the Lessons layer.

### Check before the trial (2026-12-16)
- With 44 Tasks built in another session, the user asked the agent to check the work. Every gate and all 84 tests passed, and the skill tree was within its limits. The agent found five defects and six smaller ones: three rules of the grill removed from `domain-modeling` and never moved to `grilling`; a phase-start block that cannot see a draft record although `specify-1-start.md` says it can; the per-Task Scenario check skipped at a Quick gate; every `docs/adr/` folder of the tree listed as a legacy decision source, test fixtures included; two different command lists for the Verifier; a Status still set in a traceability table; the rule that the Verifier never gets the cheapest model gone without a Decision; a feature's own Decisions printed twice; Design told that the block covers paths it adds; a Build gate "after each Ticket" that no step runs; and no step that runs `git status` after a review.
- The agent asked whether to plan a fix Ticket for the user to approve. The user's answer: "Fix the defects". The agent planned them as Ticket K11 (T47 to T53), with six new Scenarios, and built it before the trial Tasks. → D-fit-smaller-models.45

### Trial runs (2026-12-16)
- The user approved running the two trial Tasks ("Yes, please."). The first isolation check failed: with `CLAUDE_CONFIG_DIR` and `OPENCODE_CONFIG_DIR` redirected, opencode still listed the user's real skills and not a probe skill. The agent changed its own Decision in the open and went on with a throwaway home and a clone outside the home tree. → D-fit-smaller-models.50
- Both runs finished. The report is `docs/research/small-model-trial-2.md`; the sessions are in `~/Documents/sdd-trials/2026-12-16-glm-5.3-flash-opencode/`.

### Verification round 1 (2026-12-17)
- The Verifier ran after the last Task and reported FAIL: 63 of 63 Scenarios proven, 88 tests passing, both Scenario checks at 0 errors, and 3 injected faults that no test caught. Two of the three break behavior a criterion states and are failed items; the third breaks a default no criterion states and is listed as unproven. This session has no `verifier` agent type, because the new skills are not installed here, so the Verifier ran as a general-purpose sub-agent that received `agents/verifier.md` and the script's context as a file.

#### VR1-1 · No test notices when the completion gate loses the feature's own Scenario check
- **Item**: with the feature's own Scenario check removed from `validate_state.py`, all 88 tests pass. GATE-02.S2 uses a `test` Scenario with no test, which the check across every feature also reports. Only the feature's own check sees an `inspect` Scenario marked GAP under a PASS verdict.
- **Options**: (a) Fix the Change: GATE-02.S2 stays, and a new Scenario under GATE-02 states the `inspect` case, with its test. (b) Change the Spec: GATE-02.S2 is rewritten in place to the `inspect` case and its test changes its sample data; nothing is added.
- **Recommended**: (b). Both checks end up proven and the plan does not grow. The case of the feature's own `test` Scenario with no test is then proven only through the check across every feature.
- **Answer**: (b), after the user asked for the question to be put again more clearly.

#### VR1-2 · No test notices when the completion gate stops failing a report with no verdict line
- **Item**: with the error for a report that has no verdict line removed from `validate_state.py`, all 88 tests pass. GATE-01 says the gate fails a report that does not state a pass on its verdict line, and D-fit-smaller-models.46 says a report with neither line fails. No test of the gate uses a report without a verdict line.
- **Options**: (a) Fix the Change: a new Scenario under GATE-01 states that a report with no verdict line fails the gate, with its test. (b) Change the Spec: GATE-01.S1, the "Not Ready" case, is rewritten to the no-verdict case, and "Not Ready" loses its test.
- **Recommended**: (a). No existing Scenario can give up its example: "Not Ready" is the defect that started the criterion, and no other test covers it.
- **Answer**: (a).
- With both items decided, the agent planned them as fix Ticket K12 (T54, T55) and committed the plan change. It is built only on the user's go-ahead.

### Verification round 2 (2026-12-17)
- The user approved fix Ticket K12 ("Yes"), and T54 and T55 were built. The second Verifier reported FAIL: 64 of 64 Scenarios proven, 89 tests passing, and 2 of 3 injected faults caught. The survivor is one failed item.

#### VR2-1 · No test notices when a path stops overlapping an Area or a nested `docs/adr/` folder inside it
- **Item**: with `or a.startswith(p + "/")` removed from `_overlaps` in `phase_start.py`, all 89 tests pass. Every test runs the script with a path equal to an Area or inside one; none uses a path that contains one. CTX-05 and the read rule count both directions as overlap. The agent removed each of the other two cases in turn and tests failed both times, so only this case is unproven.
- **Options**: (a) Fix the Change: a new Scenario under CTX-05 runs the command for `src/` and expects the nested `src/billing/docs/adr/` to be listed, with its test. (b) Change the Spec: CTX-05.S1 changes its example from `src/billing/` to `src/`; nothing is added, and the case of an equal path has less behind it.
- **Recommended**: (a). It closes the gap without weakening another test.
- **Answer**: (a).
- The agent also told the user that each round has found a different untested line, and that nothing ends the loop except a round with no survivor; it will put that to the user as an item with the trial's eight.
- The agent planned the item as fix Ticket K13 (T56) and committed the plan change. It is built only on the user's go-ahead.

### Verification round 3 (2026-12-17)
- The user approved fix Ticket K13 ("Yes"), and T56 was built. The third Verifier reported FAIL: 64 of 65 Scenarios proven, 90 tests passing, 1 of 3 injected faults caught, and two failed items. One of them is a Scenario (PIECE-05.S1) that the first two Verifiers had passed.
- Three full rounds had found five failed items (2, 1, 2), none repeated. Before putting the two new items, the agent asked how the loop ends.

#### How does the verification loop end?
- **Options**: (a) Keep the rule: a full Verifier after every fix Ticket, until a round is clean. (b) Re-verification checks only the fixes: the first round stays the full check; a later round checks the failed items of the round before, the Scenarios the fix Tasks touched and the gates, plants no new faults and does not read untouched Scenarios again. (c) Survivors never fail a feature: a surviving fault is listed for the user, and only an unproven Scenario or a failing gate fails the feature. (d) Stop for this feature only: the user closes it on the three reports, and the rule stays.
- **Recommended**: (b). It keeps the three faults per feature, five when critical, and removes the part with no end.
- **Answer**: (b). → D-fit-smaller-models.58

#### VR3-1 · PIECE-05.S1 does not say what holds when a step acts on a whole rule
- **Item**: the Scenario says each of five rules is "stated in full in exactly one file". "Only the user runs a review" is stated in full in `SKILL.md` and in `review-1-dispositions.md`, and Execution Approval in `SKILL.md` and in `execute-1-start.md`. Each repeat is acted on by its own step, which the Scenario's second Then and D-fit-smaller-models.31 allow. The first two Verifiers passed the Scenario; the third called it a spec-precision gap.
- **Options**: (a) Fix the Change: each of the two rules keeps its full text in one place and the other place keeps one short line. (b) Change the Spec: the Scenario says each of the five rules is stated in full in its home, and in no other file except `SKILL.md`; the files stay.
- **Recommended**: (b). The two rules keep the user in control of reviews and of building, and the trial showed that a rule far from its step is lost.
- **Answer**: (b).

#### VR3-2 · No test notices when the Change Review's context loses its Decision lines
- **Item**: with the Decision lines removed from `prep_change` in `prep_review.py`, all 90 tests pass; REV-03.S1 runs the Spec Review of a feature only. The agent ran the same check on the script's other contexts: the Spec Review of a teammate's plan and the Verifier's context lose their lines unnoticed too. REV-03 states the first; no criterion states the second, which counts as unproven.
- **Options**: (a) Fix the Change for the Change Review only: one Scenario and one test. (b) Fix the Change for the Change Review and the review of a teammate's plan: two Scenarios and two tests. (c) Change the Spec: REV-03 covers only the Spec Review of a feature.
- **Recommended**: (b). Both are stated by REV-03 and have the same cause, and under D-fit-smaller-models.58 no later round would find the second.
- **Answer**: (b).
- With both items and the loop question decided, the agent planned them as fix Ticket K14 (T57 to T61) and committed the plan change. How a round is known to be a re-verification, and what it writes, is the agent's Decision. → D-fit-smaller-models.59

### Re-grill after the small-model loop (2026-12-17)
- After the third Verifier round the user did not answer "Should I execute K14?". They asked for a loop instead: change the skills from the trial's feedback, run GLM again, report, and repeat, "then we can go over the spec-driven flow through the informed decisions that were already tried out". The loop ran eight iterations on the branch `exp/glm-loop`, later fast-forwarded into this branch: 19 changes to the skills and scripts, built outside the flow, and runs C to K. Each iteration is documented in `docs/research/small-model-loop/`. Runs G to K went from the request to a passing Verifier.
- The user then asked to plan the change "in a more informed manner", and corrected the agent: "you keep mentioning the cost, but the cost is not the issue. I mentioned the real purpose of this change in the beginning of the first grilling session." The purpose stands as written in Context.
- Facts the agent brought: the loop improved how the workflow is followed and did not make the skills smaller; the Main path is at its limit of 20,000 words; none of the new script behavior has a test; fix Ticket K14 is planned and not built.

#### Does this round only fold in what the loop tried, or does it also shrink further?
- **Options (first form)**: (a) Fold in what was tried, at today's size. (b) Fold in, and cut what the loop made redundant: the per-Task Piece against the per-Task command. (c) A new shrink pass with a lower limit.
- The user asked first: "would shrink it improve our goal? I want us to make decisions in what will improve our final goal."
- **What the agent measured in answer**: in runs G to K the steps that leave a trace were followed almost without exception (tests, Scenario check and commit check before 13 of 13 code commits; the per-Task command before 12 of 13; `git status` after 15 of 15 sub-agent returns; a recorded search in 10 of 10 feature commits; every gate in every run). No run failed because of size after the split into Pieces. What made the difference was how much is read at one moment and how close a rule sits to its step; the total measures neither, and 6,231 of its words are read only by sub-agents. During the loop the agent made room under the total by cutting sentences without evidence, some of which state a rule, instead of bringing the limit to the user as D-fit-smaller-models.29 says.
- **Options (second form)**: (a) No shrinking, and undo the squeeze: restore the rule-carrying sentences, raise the total to 20,500 words, keep 1,100 per Piece, and bring to the user any rule that does not fit. (b) No shrinking; leave the cuts; the total stays at 20,000. (c) Shrink further anyway.
- **Recommended**: (a). The runs support the per-Piece limit; nothing supports the total as a target.
- **Answer**: (a). → D-fit-smaller-models.60
- With the answer the user added: "I feel like Opus was not really judging correctly the development of the session. We need to perform well on the rubrics we have for the reviewer, we need to build things in a principled manner, and we need the tests to follow the rules that I've been describing you, I feel like none of the loop analysis are actually covering these."

#### How are the runs judged against the rubrics?
- The agent agreed with the user's remark: the loop analysis judged whether GLM followed the steps, whether the first trial's 13 mistakes came back and whether the gates passed. It never judged the built Change against the reviewer's dimensions (no Change Review ran on any run), the tests against the user's rules, or the design; and the Spec Reviewer and the Verifier of every run were GLM itself. A first search showed the tests of all eight runs that built the feature touching the Agent's private dictionaries.
- **Options**: (a) Six runs, A (old skills) and G to K (the five passing runs of the loop), each with a Spec Review of its plan and a Change Review of its Change by the repository's own reviewer instructions on a strong model, each test checked against the user's test rules, the judges not told which skills produced a run, and one research file with the results. (b) Three runs, A, B and K, the same way. (c) The agent reads the runs and judges them itself.
- **Recommended**: (a). The loop runs differ a lot from each other, and judges that did not run the loop are not anchored on its conclusions.
- **Answer**: (a), with Fable as the judge, and: "make sure tests adhere to what we were grilling here, even if the reviewer disagrees." The user's Decisions about tests are the standard for the tests, above a reviewer's opinion. The questions about the tried changes wait for this judgment.

#### What the judging showed (2026-12-18)
- The judges ran on Fable until the account's Fable limit, then on Opus at the user's request ("Can you continue with opus?"). The user also asked mid-run: "Just to make sure you are also checking if graphify is being called, and the plan is following what the skill describes, right? Not only the reviewers rubrics?" The agent added a process audit per run that matches every capability-search claim to a call in the logs.
- The results are in `docs/research/small-model-judging.md`, with every report in `~/Documents/sdd-trials/2026-12-16-glm-5.3-flash-opencode/judging/`. Five of six runs break the public-interface test rule in every test, through a fixture that clears the module's private state; no run searched before adding code during Execute, and the commits' `Searched:` lines restate first-turn queries; in every run a criterion the user decided has a test that cannot fail; contracts and races were settled as defaults instead of asked; and wrong claims reached plan files and reports. The loop's write-ups overstated three results, corrected in that file.

#### At work, can the reviewers and the Verifier run on a stronger model than GLM?
- **Options**: (a) Yes, always: the installer renders the three checking agents with a stronger model. (b) No, GLM only: protection comes from scripts and from rules a GLM reviewer reliably applies. (c) Sometimes: the skill names the checks that need it most.
- **Recommended**: (a), if the work setup allows it. In the judged runs GLM's reviewer caught the private-state fixtures once in six runs; the Opus reviewer caught them in all five that had them.
- **Answer**: (b). → D-fit-smaller-models.61

#### A question put and withdrawn (2026-12-18 to 2026-12-21)
- On Opus, the agent asked how each rule the judges found broken is protected: (a) scripts carry the rules wherever a script can tell, rule-of-thumb checks included, and the rest gets a line printed at the step; (b) the same, with rule-of-thumb checks only warning; (c) prose at the step only. It recommended (a). The user did not answer. They compacted the session, returned to Fable and said that Opus "was missing the point of the spec", and asked for a detailed re-reading before the grill continues.
- The agent re-read this record, the spec and the design, the three trial reports, the eight loop iterations, the judging report with the judges' reports for run K and the test audit, and the skill files as the loop left them. It withdrew the question for three reasons. It policed the author's steps, where the judging shows the steps followed and the results wrong. It left the two failures the user named first, tests that cannot fail and false reports, with a printed line. And one of its examples, a record check that fails a project-binding Decision marked `Decided by: agent`, would fail 18 Decisions of this record that the user saw as defaults and accepted.
- What the re-reading added. The checks that failed are the author's checks of its own work, which GLM reports without doing: run K wrote that every test "would fail under a plausible wrong implementation" over a test with no assertion; every run's `Searched:` lines restate first-turn searches; three design reuse tables cite searches that never ran; run I's fixture says "no public call resets it" when one does. GLM's independent agents carried out what a fixed procedure told them: every Verifier planted exactly the three faults its context gave, and the assertion check caught run K's empty test. They missed what was left to judgement: the private-state fixture was raised in one run of five, and no Verifier in six runs removed Title matching, the one fault that no test catches.

#### Who checks the work, when every agent is GLM?
- **Options**: (a) The result is checked, by someone other than the author, one item at a time and by a fixed procedure: the Verifier breaks the behaviour each `test` Scenario names and sees that Scenario's test fail, in place of three faults chosen by judgement; the Verifier runs one given search for private names of production code in the Change's test files; review prep runs each recorded search again and prints its result beside the claim; each gate prints one result line that the agent quotes. The author's Pieces keep each rule and lose the step where the author vouches for its own work. (b) The author's steps are checked by scripts, as in the withdrawn question. (c) The author is trusted with better wording at the step.
- **Recommended**: (a), binds project. The judged runs show the steps followed and the results wrong, so checking more steps cannot close the gap, and GLM's independent agents did what a fixed procedure told them. The costs: the Verifier's run grows with the number of `test` Scenarios and D-fit-smaller-models.53 (three faults, or five) changes, which is put as its own question; both reviewer files are at their 1,600-word limit, so a procedure there replaces judgement text or needs a higher limit, which is the user's to set; and whether GLM's Verifier designs a sound fault for every Scenario is untested until the next trial.
- **Answer**: none. The user rejected the question as missing the point again: "When Opus evaluated, it missed entirely how the tests were done. I keep telling that the tests being generated by GLM are awful, that it keeps asking irrelevant questions and missing the important ones, it doesn't grill for the design, it doesn't model the domain and it doesn't follow code styles, conventions and other documentation. You as well keep falling in the same trap and forgetting the whole point of refactoring this skill: to make these models more adherent to my intention when writing the skill." And, while the agent was reading the runs again: "It's updating the glossary after the grill, not during, and not trying to model the domain; also it's not keeping to the DDD approach when coming up with the design."

#### The point, restated by the user (2026-12-21)
- The refactor exists so that a smaller model does the work the way the skills intend it: a grill that asks what matters and models the domain, a glossary kept during the grill, a design that is grilled and follows the DDD approach, tests by the user's test rules, and code that follows the repository's styles, conventions and documents. Shrinking the text, the scripts and the gates are means to that. The loop measured whether steps were followed, and the two questions after it asked how steps are policed and who checks them; neither measures that.
- What the agent found when it read the six judged runs again for this, from the runs' own records and designs:
  - **Questions.** Every run asked the same four or five: Agent API only or also the Chat UI (the request said "in the Agent API", and run K recommended adding the Chat UI), what search matches, hard delete or archive, the endpoint's shape, in run G a race on the in-memory store, and the scope. No question in any run is about a concept, a Relationship, a Rule or a lifecycle.
  - **Questions the project's glossary holds and no author asked.** The Rule "The Agent keeps every Conversation's history", which a delete changes; whether search matches Progress Messages, which are kept in the history; what a delete means while the Agent is still writing Messages, which a Rule allows; and who may delete, given "Only the Agent creates a Conversation".
  - **Glossary.** Written late in every run, in most of them in one batch when the grill was over. In runs J and K the whole change is one sentence.
  - **Design.** One design question per run, always "inside `api.py` or a new module", with `api.py` recommended every time. The designs name the HTTP route file as the Core and list no Periphery; run K justifies it with the skill's simplicity rule ("single-caller code"). The domain rules live in a private helper inside the HTTP layer, with no module in the domain's terms and no typed interface.
  - **The trial method.** The agent played the user and accepted GLM's recommendation every time, that design and the private-state test fixture included, so no run tested GLM against what the user would want. Its reports called the grill good for its form (one question per turn, with options) and never judged the questions.
  - **Not yet judged this way:** the tests and the code against the repository's conventions. The trial project has no agent rule file and an empty README, so those runs can show little about following a repository's documents.

#### The quality evaluation the user asked for (2026-12-21)
- The user answered the agent's statement of the target with an order: "Run the eval again through these lenses... We need to model the domain, we need to have tests that are not simply to make a requirement pass but that test real edge cases, and no tests that are asserting a mock or just a configuration change. The point is not price, is not whether questions are asked one at a time; the test is whether or not this is quality work, and you've been half-assing in evaluating that." They then asked the agent to read the session transcripts, where they had detailed what they want. The agent read every message the user typed in the four sessions of this project, and saved the five lenses, in the user's words, to its memory.
- The evaluation is `docs/research/small-model-quality-eval.md`. The agent read every question, glossary change, design, Scenario, test and code change of runs A and G to K itself. Verdict: none of the six runs is quality work by the user's standard, and the loop's skills show no clear improvement over the old ones on any lens.
  - **Domain modeling**: every run read the glossary and none worked from it; four questions its Rules raise were never asked by an author; the glossary was written late in every run.
  - **Questions**: about half of what was asked was already answered by the request or is about the code's shape; no run raised an idea of improvement.
  - **Design**: not grilled (one question per run, none in run A) and not DDD: all six name the HTTP route module as the Core, and each rejected a module of its own for the Conversations with the skill's simplicity rules.
  - **Tests**: 8 to 13 per run that restate the criteria on their plain path; of eleven real edge cases, run A (old skills) tested five and run K (latest) two; five runs reset private state; the feature has nothing to fake, so these runs cannot show tests that assert a mock.
  - **Conventions**: followed where a gate checks them; no run read an existing test before writing its own, and each invented its own test layout.
- The agent corrected an earlier statement of its own: two questions per run do touch the domain (what deleting means, what search matches); the finding is that none works from the glossary.
- Limits the agent named: the trial's feature is too small for three of the five lenses, and in every run the agent, playing the user, accepted GLM's recommendation.

#### May the agent add an edge-case Scenario without asking the user?
- **What the evaluation showed first**: the tests of all six runs restate the criteria on their plain path, and of eleven real edge cases run A tested five and run K two. In the skill text, an edge case reaches a test only when the agent thinks of it, asks it and the user says to handle it: the Need rule forbids adding it, the grill rule calls it menial, and no test exists without a Scenario. A default the agent settles itself does get a Scenario, so defaults are tested and edges are not.
- **Options**: (a) Yes, when a criterion the user agreed to already decides the outcome: an edge case is then one more Scenario of that criterion at its boundary and adds no behaviour; when the criteria do not decide what happens there, it is a question to the user; the agent lists the edge-case Scenarios it added when it presents the spec, so the user can strike any. (b) No: every edge case is asked first, as the Need rule reads today. (c) After the build: the Verifier or a reviewer finds them, and they come to the user as failed items or Findings.
- **Recommended**: (a), binds project. It draws the line the revamp was after: an invented requirement adds behaviour, and an edge case tests behaviour already promised. The cost is more Scenarios and tests per plan, and a smaller model may add shallow ones that the user has to strike.
- **Answer**: (a). → D-fit-smaller-models.62

#### In Design, which wins when the simplest structure would put the Core inside I/O code?
- **What the evaluation showed first**: all six designs put the Core in the HTTP route module, and each listed a module of its own for the Conversations and rejected it with the simplicity rules ("no storage class", "single-caller code"). Two sets of the user's own rules collide: "no abstraction for single-use code" and "split a part only when it is reused, tested alone or changes for unrelated reasons", against D-prevent-overengineering.15 and .20 and the glossary (the Core gets typed public interfaces, explicit connectors and a deliberate coupling direction; I/O is Periphery and depends on the Core). In the skill text the simplicity rules come first: `design-1-core.md` lists them before the Core question, and the Core's treatment is in the next Piece, opened after the Core is confirmed.
- **Options**: (a) The Core is always separate from I/O: code that knows nothing of HTTP, a command line or a database client, as functions or types named in the glossary's terms with typed signatures, in a module of its own; routes and adapters are Periphery and call it; the simplicity rules decide everything else. (b) Separate only when the Core holds a rule of the domain, judged case by case. (c) The simplest structure wins, as in the runs.
- **Recommended**: (a), binds project. A fixed rule is the kind a smaller model follows, and it makes the test rule usable: tests call the Core and fake what lies outside it. The cost is that a small feature gains a module and one call hop, more lines than the minimum.
- **Answer**: wider than any option. "We need to separate the business rules from communication infrastructure, and have clear boundaries between the modules, not only for Core and I/O, but even periphery will have similar structures; we separate the business logic from the interface that it talks through. This is part of making the code simple as well." → D-fit-smaller-models.63
- The agent wrote the rule into `CONTEXT.md` under Rules in the same turn.

#### Shared-understanding check of the re-grill (2026-12-21)
- The agent said it saw no branch left that needs the user's decision, and listed: the purpose, sharpened (a smaller model does quality work the way the skills intend, judged by the five lenses; small and simple skills are the means); the user's Decisions of this round (D-fit-smaller-models.60 to .63); what the spec will require for each lens; three loop changes that alter Decisions the user made (a command before every Task in place of reopening the per-Task Piece; an agent type missing from the harness's list is started anyway; failed items with one cause are one item); and its defaults (the rest of the loop is folded in and tested, K14 stays; the next trial uses a feature with a business rule, a collaborator and existing tests to follow; in that trial the agent answers as the user's Decisions require and judges by the five lenses; how each requirement is carried in the skill text is Design's to grill; same feature, record and scope).
- The user's answer: "Also make sure you disagree with the model sometimes, you need to test challenging it when it's not going in the correct direction as well." The agent took "also" as agreement with the rest, the three changed Decisions included, and said so in its reply. When the agent presented the updated spec, the user confirmed: "Yes, we have a shared agreement". → D-fit-smaller-models.64 to .68, and the `Changed` lines of D-fit-smaller-models.6, .8, .23 and .45

### Design of the re-grill (2026-12-21)

#### Where does the Core of this round live, and what carries it?
- **What Design found first**: the examples of good and bad tests sit in the Trigger file `skills/tdd/triggers/test-examples.md`, opened only "when a test is flagged"; no run of the loop opened it (D-fit-smaller-models.52, the agent's Decision, put it there). `skills/domain-modeling/SKILL.md` already says to write each term and Rule into the glossary "the moment the grill settles it"; every run wrote the Grilling Record after every answer, which is a fixed step, and skipped the glossary, which depends on judging whether an answer settled something. "Model the domain" is 107 words of principle in `skills/grilling/SKILL.md`, with no step that produces anything. The search for an existing equivalent (`graph_queries.py symbols --match glossary,context,relationship,rules,terms,domain` and `--match nearest,neighbour,sibling,convention,standard,is_test_path,test_path`, then `rg` for `CONTEXT.md` in the scripts) found no code that reads the glossary's Relationships and Rules; `standard_sources` in `phase_start.py` lists rule files and `is_test_path` in `scenarios_lib.py` tells a test file. The pattern of the runs: GLM does a fixed step that leaves something written, opens what a script names and copies literal text; it skips a principle and a conditional step.
- **Options**: (a) A written trace at the step, with a script printing the inputs it can. Domain: `phase_start.py specify` prints each Relationship and Rule of the glossary on its own line, the agent writes for each "keeps", "changes" or "undecided" and asks about the last two, and every question entry of the record gets a `Glossary:` line saying what was written into `CONTEXT.md`, or "no change" (`skills/grilling/SKILL.md`, the record format). Questions: two rules beside the three kinds (`skills/grilling/SKILL.md`). Design: the separation first, and a short table of each business rule, its module and the interface it is reached through, put to the user as the Core question (`design-1-core.md`). Tests: a fixed list of boundary kinds with one line per criterion of the cases found (`specify-2-write.md`), and one bad and one good test example moved back into `skills/tdd/SKILL.md`. Conventions: `phase_start.py task` prints the repository's convention documents and the nearest existing tests for the Task's files, and the agent's Task statement names what it read (`execute-2-task.md`). Checks: the three agent files compare each trace with the artifact. (b) Rules and worked examples in the Pieces, with no written trace and no script change. (c) Both for every lens.
- **Recommended**: (a), binds project. It uses what the runs show GLM does. The costs: two script changes to build and test, which add `test` Scenarios; a trace can be filled for form, though the user sees each one at a stop; and by the agent's estimate the additions come to about 100 to 300 words above the total limit of 20,500, with the Spec Reviewer's file already at its own limit of 1,600. The exact figures come with the drafted Pieces, and the limit is the user's to change (D-fit-smaller-models.29). To make room the agent would move the "Two escapes" section of `skills/grilling/SKILL.md` (163 words) to a Trigger file opened when the user says "you decide" or "decide the rest".
- **Answer**: (a). → D-fit-smaller-models.70
- With the answer settled, the agent recorded its own design choices as D-fit-smaller-models.71 to .78 and wrote them into `design.md` under "Re-grill: quality by the five lenses".

#### What limits hold after this round?
- **What Design found first**: the Pieces and agent files hold 19,829 words today, against a total of 20,500. With the targets of `design.md` they come to about 20,950: the round adds about 1,290 words (the glossary pass, the boundaries, the separation and the design grill, the test rule with its two examples, what to read first, one check per lens, and the rule text the loop cut) and moves 163 out. Four files are estimated at or just above 1,100 words: `grilling-record.md` 1,115, `specify-1-start.md` 1,130, `grilling/SKILL.md` 1,100 and `tdd/SKILL.md` 1,090. These are estimates made before the text is written. D-fit-smaller-models.60 forbids cutting rule text to make room.
- **Options**: (a) Raise both limits: 1,200 words per Piece and Trigger file, 21,500 for the Pieces and agent files together; an agent file stays at 1,600. (b) Keep both limits: the agent names existing text to move behind triggers and brings each move to the user; beyond "Two escapes" it cannot name 450 words that a normal run does not need. (c) Keep 1,100 per Piece and drop the total: the Pieces above 1,100 are split, and nothing limits the number of Pieces.
- **Recommended**: (a), binds project. The additions are the substance the skills lacked, and the runs give no sign that a Piece of 1,200 words is followed worse than one of 1,100: GLM followed `specify-1-start.md` at 1,082 words and `grilling` at 1,095. The cost is that the brake against regrowth is loosened a second time, from 20,000 to 20,500 and now to 21,500.
- **Answer**: (a). → D-fit-smaller-models.79, with D-fit-smaller-models.6, .29 and .60 rewritten

#### Tasks of the re-grill (2026-12-21)
- The agent planned seven Tickets, K15 to K21, with 24 Tasks (T62 to T85). One of them, T67, records the prose rules the loop built outside the flow as already-built work, so that their Scenarios have a Task; it changes no file and is ticked. Fix Ticket K14 stays before them, unbuilt; the loop already built the code of its last two Tasks, which still lack their test and their ticks.

### Spec Review SR2 (2026-12-21)
- The reviewer raised 16 Findings (6 Major, 9 Minor, 1 Cosmetic). The user first asked to be grilled on them, then said: "Actually, go with your recommendation for all of those."
- The agent read all 16 and checked evidence of the ones whose fix depends on a fact: `retire_scenarios.py:15-18` and the messages of `validate_scenarios.py` (SR2-F1); the two reviewer bullets and the Middle Man smell (SR2-F2); a recount of the Main path by the layout rule, 19,998 words (SR2-F8); the row of `design.md` on the home of Execution Approval (SR2-F12); the fixture T66 names, which does not exist (SR2-F16). It found no evidence against any Finding and accepted all 16.
- Where a Finding offered a choice, the agent chose: `--unproven` stays and selects only what it says (SR2-F1); an open boundary is asked only when it matters, "meanwhile" is always the risk question, and boundaries are looked for when the Scenarios are written (SR2-F3); the separation is repeated where a Small feature reads it (SR2-F4); the Verifier lists a private-name hit apart, and a test that only asserts a fake, a configuration or a declared shape is a gap (SR2-F5); the `Read:` line is kept and stored in the commit body (SR2-F6); the `Boundaries` gate check is removed (SR2-F7); each untested branch of the two new functions gets a Scenario (SR2-F10).
- Decisions the user made that changed under the hand-over: D-fit-smaller-models.62 (an open boundary is no longer always a question), .65 (which state of the work the trial judges), .64 (wording) and .79 (its figures). New Decisions: D-fit-smaller-models.80 to .93.
- No Lessons were recorded: D-fit-smaller-models.25 deletes the layer.

### Re-grill after the quality loop (2026-12-22)
- On 2026-12-21 the user ordered the loop instead of the plan's single trial at the end: "RUN THE LOOP AND EVALUATE IT CORRECTLY THIS TIME". It ran seven iterations (runs Q1 to Q7) on the branch `exp/quality-loop`, in a worktree outside this repository, each judged by the five lenses of D-fit-smaller-models.64 with the stand-in of D-fit-smaller-models.65, and each written up in `docs/research/small-model-quality-loop/`. On 2026-12-22 the user said: "Let's start the re-grill now."
- Facts the agent brought:
  - Runs Q1 to Q4 used one request (delete a Conversation); Q5, Q6 and Q7 each used a new one (rename, search, pin). From Q5 on GLM put the business rule in a module of its own and tested it there without being told, found the races from the code, and its tests caught every fault the agent planted (9 of 9, 8 of 8, 8 of 8). The agent found a bug in Q1, Q2 and Q6 and none in Q3, Q4, Q5 and Q7. The corrections the stand-in user had to make fell from five a run to two.
  - Rules written as text fixed what is a format or a trace to fill in: the glossary pass, the risk list, the commit lines, the test rules. The three judgements GLM made differently from run to run (where a rule lives, where it is proven, what can happen meanwhile) held only once `phase_start.py` printed the facts and, for the first two, refused the wrong answer.
  - The prototype differs from this branch in 35 files. Its Main path holds about 22,900 words against the 21,500 of D-fit-smaller-models.79; every Piece is within 1,200. Two of its layout tests fail for that reason. Three rules of its last commit have not been run.
  - The prototype was built outside the flow, so every change in it reaches this branch through the plan.
  - The accepted Findings of SR2 are applied to `spec.md` only, uncommitted; `design.md` and `tasks.md` still need them.
- The purpose stands as written in Context.

#### May a script stop a phase when the plan breaks one of the user's rules?
- With the separation only as text, GLM put the business rule into the route file, or recommended it, in three of four runs (Q1, Q3, Q4); in Q4 it did so with the script's list of interface files in front of it. From Q5 on, `phase_start.py` also refused to start Tasks and Execute on a Core table that names such a file as a rule's module, and the text said that keeping the rule there is never offered. In Q5, Q6 and Q7 the rule went into a module of its own unprompted.
- **Options**: (a) Yes, with no exception: the script stops the phase and names the rule. (b) Yes, and the way past it is the user's: the stop lets a row through when it names a Decision made by the user. (c) No stop: the script prints the fact and a warning, and the reviewers raise it.
- **Recommended**: (b), binds the project. A stop is what held in the runs. But the script knows an interface file by what it imports (a web framework, a command line, a client, a database library), and a shared repository at work may keep its rules, by its own convention, in files that import one of them. There the user, not the script, decides.
- **Answer**: (b). → D-fit-smaller-models.94
- **Glossary**: wrote the term **Interface file**, and the user's way past the stop into the Rule on business rules.
- **Corrected on 2026-12-22 (SR3-F1)**: the account above is wrong. The stop was in the prototype from run Q4 on, and in Q4 GLM still recommended the route file. What came with Q5 was the sentence that keeping a rule in an Interface file is never offered. The stop never fired on a rule in an Interface file. With this put to the user, the user dropped the stop (D-fit-smaller-models.94 as rewritten), and the sentence on the user's way past it left the glossary.

#### Which libraries mark an Interface file?
- The script knows an Interface file by what it imports. The prototype's list holds, for Python: fastapi, flask, django, starlette, aiohttp, click, typer, argparse, requests, httpx, sqlalchemy, psycopg, pymongo, redis, boto3, pika; for JavaScript and TypeScript: express, fastify, koa, axios, mongoose, kafkajs; for Go: net/http, database/sql; for Java: springframework, javax.servlet, jakarta.ws, java.sql. A library that is not on the list is not seen, and the stop never fires for it. What the user's repositories at work use is a fact only the user has.
- **Options**: (a) The list as it is covers the user's work. (b) The list stays inside the script, with the names the user adds. (c) No list in the script: each repository names its own interface libraries in a file.
- **Recommended**: (a) or (b), whichever is true, binds the project. A list inside the script is the simplest form, and a missing name is one word to add; a file per repository is a mechanism nobody has asked for.
- **Answer**: (a). → D-fit-smaller-models.95
- **Glossary**: no change

#### What are the limits now?
- The prototype's Main path holds 22,982 words by the layout rule, against the 21,500 of D-fit-smaller-models.79; the Findings accepted in SR2 add about 190 more. Every Piece is within 1,200 and every agent file within 1,600; three Pieces stand at exactly 1,200 (`grilling`, `tdd`, the first Piece of Specify). The words went into the traces and rules that the runs showed to work. In the runs GLM followed Pieces of 1,200 words, and no run failed for size.
- **Options**: (a) The total rises to 24,000; a Piece or Trigger file stays at 1,200 and an agent file at 1,600. (b) No total: only the limits per file stay. (c) The total stays at 21,500, and about 1,700 words move out of the Main path into Trigger files.
- **Recommended**: (a), binds the project. The per-file limits are what the model meets at one moment, and they held. The total is only the guard against growing back (D-fit-smaller-models.12, .60), so it is set to what the proven text needs plus less than one Piece of room; (b) drops that guard, and (c) hides rule text behind files the model opens only on a trigger.
- **Answer**: (a). → D-fit-smaller-models.79, rewritten in place
- **Glossary**: no change

#### How strict are the stops in Execute?
- The doubt rule stops a Task for a doubt that bears on the purpose or is hard to reverse, and for anything that shows the plan itself is wrong; the agent never edits the plan or the spec on its own. The loop added: a Given the interface cannot build is a wrong Scenario, so stop and ask. In run Q7 GLM stopped five times while building. Two stops were for one Scenario whose Given named a detail the dummy Agent cannot produce and that no Then depended on; one was for a gate line of its own fix Task that named a Scenario a later Task proves. The other two were a browser behaviour that changed how the page fetches, and the failed verification. No stop was worked around.
- **Options**: (a) Every stop stays: the spec and the plan change only with the user. (b) One case goes on without a stop: a detail of a Given that the interface cannot build and that no Then depends on is reworded in the spec, and the commit body says so. Everything else stops as today. (c) Two cases: that one, and a Task's gate line that names the wrong Scenario IDs is corrected the same way.
- **Recommended**: (b), binds the project. It is the case the loop's own rule created, it changes nothing that is built or proven, and the commit shows it. A plan line is the user's, so (c) stays a stop.
- The user asked for a clearer explanation. The agent restated the question with the case from run Q7: a Scenario whose Given said "titled 'Trip' holding the user Message 'Hello'", which the dummy Agent cannot produce because it takes the Title from the first Message, and whose Then was about the order of the list.
- **Answer**: (b). → D-fit-smaller-models.96
- **Glossary**: no change

#### What proof does the feature owe after the port?
- The plan holds one trial at its end (D-fit-smaller-models.66, the criterion TRIAL-02 and its Task): deleting a Conversation, judged by the five lenses. The loop has run that request four times and three others once each, all on the prototype. The port rebuilds the prototype through the plan, Task by Task, so what lands on this branch is not the files the runs used; and three rules of the prototype's last commit have not been run.
- **Options**: (a) One run after the build: GLM on opencode with the installed result, on a request no run has used, judged by the five lenses with faults planted in what it builds. It is evidence and not a gate, as D-fit-smaller-models.66 says. (b) No run: the seven runs stand as the evidence, and the port is checked by its tests and the Verifier. (c) Two runs, on two new requests.
- **Recommended**: (a), binds the feature. One run shows that the rebuilt skills behave as the prototype did and gives the three unrun rules their first test; a second adds little that the seven do not already show.
- **Answer**: (a). → D-fit-smaller-models.66, rewritten in place
- **Glossary**: no change

#### Are the rulings the stand-in gave in the user's name the user's?
- Playing the user in the runs, the agent corrected GLM with rulings it took to follow from the user's Rules and words, and then wrote nine of them into the prototype as rules. They bind every later plan, and the user has not seen them as a set:
  1. A business rule is tested by calling the module that holds it. A route or a page gets a test only for what another system depends on, such as a status or a payload. (Q1, Q2, Q3)
  2. A fake holds no rule. A test against a fake that imitates the rule proves the fake. (Q5, Q7)
  3. A rule about a term of the glossary belongs to the part that owns the term, whoever calls. (Q5: the Agent refuses an empty Title, not only the page.)
  4. A fact about a term is kept by the part that owns the term. (Q7: a pin is kept by the Agent, not in the browser's storage.)
  5. One type per term of the glossary. (Q6: no second Conversation type with a mapping.)
  6. When a rule moves out of an Interface file, the state it reads and writes moves with it. (Q5)
  7. Production code is never shaped for tests: no hook that only tests use, and no markup chosen to keep a test helper unchanged. (Q1, Q4)
  8. State changes only when the call it depends on has succeeded, or is undone when that call fails. (Q4, Q6)
  9. A choice that another system will have to follow, such as a route or a payload, is asked and never decided by the agent. (Q5, Q7)
- **Options**: (a) All nine are the user's. (b) All but the ones the user names, which the user corrects. (c) None is taken as the user's: each is put to the user as a question of its own.
- **Recommended**: (a), binds the project. Each follows from a Rule of the glossary or from what the user said about tests and about keeping business rules apart; in the runs each one removed a real fault.
- **Answer**: (a). → D-fit-smaller-models.97
- **Glossary**: wrote three Rules: a business rule is proven by calling its module; a fake holds no business rule; a rule or a fact about a term belongs to the part that owns the term.

#### Defaults the agent settled, shown at the shared-understanding check
- **The rest of the prototype is folded in as built.** Each line is a change of the loop that a run showed to work:
  - Grill: the glossary pass before the first question (one row per Relationship and Rule of every touched term, the cell starting with `keeps`, `changes` or `undecided`, `keeps` alone); the risk check written into the record, each risk with its case, `no case` or `settled by` a Decision, and a new risk, copies that go stale; no question that the request answers or that is about the code's shape.
  - Spec: a criterion states a business rule in the glossary's terms, and a wire contract is a criterion of its own; a Scenario step of its own with seven kinds of boundary and a `Boundaries` line per criterion; a Given holds only what the outcome depends on; for "meanwhile", a command prints the Waiting points and each gets a row of a table, and a case is asked as a risk; for a failure criterion, a Scenario in which the next ordinary action works; the spec gate rejects a Proof line that names Scenarios.
  - Design: the table of business rules has four columns (the rule, its module, what it is reached through, what its Scenarios call) and holds business rules only; the phase-start block lists the Interface files; a rule's failure is an error named in the glossary's terms; a rule's state lives in an object the interface creates. A feature without a design gets the same table at the start of Tasks; a change with no business rule says so in one line.
  - Tasks: a Task that moves code no test covers first pins the rules it moves with Unchanged Behavior Scenarios.
  - Execute: the per-Task rules are printed by the script; the commit body says `Searched:` only for a search run in that Task and `Reuse:` otherwise; the nearest tests are ranked by the Task's words; a repeated `--paths` flag keeps every path.
  - Tests: a Given is built through the public interface; the test makes its When happen; one test proves one Scenario.
  - Checkers: the reviewers' report has a `Lens checks` table with one row per Lens; the Verifier writes how each test makes its When happen, checks that it does, and lists production code that only tests use.
  - Record: every question entry has a `Glossary` line, and its Answer line holds only what the user picked.
- **The three rules of the prototype's last commit ride along** (one of them is D-fit-smaller-models.96); the run after the build is their first test.
- **The Findings accepted in SR2 still stand** and are applied to `design.md` and `tasks.md` in the same plan edit.
- **The glossary gains** Interface file, Waiting point, Lens and Edge case.
- **A trial's setup denies opencode's question tool**: its print mode cancels the tool with "continue without an answer", and in one run GLM then answered its own questions. This is the trial's setup, not a rule of the skills; the interactive interface does not send that message.
- **The scope stays Large**, as set.

#### Shared-understanding check
- The agent listed the six decisions and the defaults above, and the user answered: "yes".
- Writing the Decisions afterwards, the agent found that one of those defaults changes a Decision the user made in another record, which it had not named: the written risk check against D-prevent-overengineering.5. A Decision of the user is changed only by the user, so the agent put it as a question of its own.

#### Does the risk check leave a written line for every risk?
- D-prevent-overengineering.5 (user, binds the project) makes the risk check private: the agent asks about a risk only when it can name a concrete case, and "a skipped dimension leaves no trace". The user decided that because, as a form, every dimension had become a question and every row a requirement. In run Q1, with the check silent, GLM missed three questions and said its risk check had "folded them away too early". From Q2 on the prototype had the agent write one line per risk into the record's Context: the concrete case, or `no case`. GLM then asked what it had missed. In Q5 and Q6 it also asked one question each that standing Decisions already answered; with a third value, `settled by` a Decision, Q7 had none. Nothing of the list goes into the spec.
- **Options**: (a) The check is written into the Grilling Record: one line per risk with its case, `no case`, or `settled by` a Decision; only a case that is not settled is asked; the spec gets no table and no row. D-prevent-overengineering.5 is rewritten in place. (b) The check stays private, as D-prevent-overengineering.5 says, and the prototype's list is not ported. (c) Only the risks with a case are written; a risk without one leaves no line.
- **Recommended**: (a), binds the project. The list is what made the missed questions appear, and it stays out of the spec, so no row turns into a requirement. With (c) the model can again drop a case without anyone seeing that it weighed the risk.
- **Answer**: (a). → D-prevent-overengineering.5, rewritten in place in `prevent-overengineering.md`
- **Glossary**: no change
- With this answer the shared understanding of this round stands. The defaults became D-fit-smaller-models.98 to .101 and the `Changed` lines dated 2026-12-22 on D-fit-smaller-models.7, .67, .69, .71 to .77, .81, .82, .86 and .93.

### Design of the re-grill after the quality loop (2026-12-22)
- The user agreed to go on to Design. The agent read the spec, this record, the Decisions that bind `skills/`, `agents/` and `tests/`, and the Simplicity rules. One fact shaped the first question: `skills/spec-driven/scripts/phase_start.py` imports `argparse`, which marks an Interface file (D-fit-smaller-models.95), and the prototype keeps the rule of D-fit-smaller-models.94 in that file; every script test of this repository runs a command, and none calls a module.

#### Where does the rule that refuses a plan live?
- The table the agent put to the user:

  | Business rule | Module that holds it | Reached through | Its Scenarios are tested by calling |
  | --- | --- | --- | --- |
  | A plan that keeps a business rule in an Interface file, or proves a rule outside its module, is refused, unless its row names a Decision of the user (CORE-01 to CORE-03) | `skills/spec-driven/scripts/separation.py`: `interface_libraries(root: str, path: str) -> list[str]`, `refusals(root: str, feature: str) -> list[str]` | `phase_start.py`: the start of Tasks and Execute (CORE-04), and the Interface file lines of its block (CTX-09) | `separation.py`: `refusals` and `interface_libraries` |

- Everything else of this round is Periphery: the Waiting points and the repeated flag in `phase_start.py`, where the fact-finding functions already live; one error of the spec parser in `scenarios_lib.py`, where Proof lines are parsed; and text in the Pieces and agent files.
- **Options**: (a) As tabled: a new module without a command line holds the rule, `phase_start.py` calls it, and the rule's Scenarios are tested by importing the module. (b) The rule stays in `phase_start.py`, as the prototype has it, with a Decision of the user that lets this repository's scripts keep rules beside their command line; its tests run the command, as every script test does today. (c) The rule goes into `scenarios_lib.py`, which has no command line.
- **Recommended**: (a), binds the project. It is what the skills now ask of every other project, it moves about 60 lines, and (c) would give the module of Scenarios and specs a second, unrelated reason to change. The existing scripts that keep rules beside their command line are not touched by this feature (D-adopt-sdd-ideas.28); a later feature that names one in its table meets the stop and either moves the rule or brings a Decision of the user.
- **Answer**: (a). → D-fit-smaller-models.102
- **Glossary**: no change

#### How does the prototype reach this branch?
- The prototype is 13 commits on `exp/quality-loop`, built from the commit of SR2's Dispositions: 35 files, with tests that carry placeholder Scenario IDs. Since then the re-grill added what the prototype does not have: the rule in a module of its own (D-fit-smaller-models.102), the user's way past the stop (D-fit-smaller-models.94), the check of a table in `tasks.md`, the total of 24,000 words, and the Findings accepted in SR2.
- **Options**: (a) Task by Task: each Task takes its files from the prototype branch as they stand, changes what the Decisions made since require, and proves its Scenarios in its own commit. (b) One Task merges the whole branch, and further Tasks make the changes the prototype lacks. (c) The Tasks rebuild every change from the spec, and the prototype is only read.
- **Recommended**: (a), binds the feature. The text that lands is the text the runs used wherever nothing changed, each commit stays one Task with its gate, and the Verifier can prove each Scenario against one commit. With (b) one commit carries 35 files and the experiment's history; with (c) the text can drift from what was tried.
- **Answer**: (a). → D-fit-smaller-models.103
- **Glossary**: no change
- The agent then wrote the design of this round as a section of `design.md`, corrected the section of 2026-12-21 where SR2 and this round changed it, and recorded three choices of its own: D-fit-smaller-models.104 to .106.

### Tasks of the re-grill after the quality loop (2026-12-22)
- The user agreed to go on to Tasks. The agent recut the unbuilt Tickets K15 to K21 and added K22 and K23: 33 Tasks, one of them already built. Each Task that changes a skill, agent or script file names what it takes from `exp/quality-loop` (D-fit-smaller-models.103). The Findings accepted in SR2 are applied in the same edit: T73 is gone with the criterion it built, T86 plans the Tasks' Piece, and T57, T64 and T66 carry their corrections.
- Order: the two Tickets of the script (K22, the refusal; K23, the Interface files and Waiting points) come before K19, because K19's T80 changes the same script.
- Scenarios without a Task before this edit: 40. After it: none. Both gates of this branch pass with no error; the warnings on the new Tasks are for Tasks that take two prose files that belong together, and for four Tasks that name no Scenario.
- No question was put to the user in this phase, and no Decision was made.

### Spec Review SR3 (2026-12-22)
- The reviewer raised 13 Findings (4 Major, 9 Minor). The user asked for the agent's recommendation on each and then said: "I'll go with your recommendations". All 13 are accepted.
- SR3-F1: the agent checked the commits of `exp/quality-loop` and found the reviewer right: the stop was built for iteration 4 (`cd37316`), and iteration 5 (`e03cab7`) added only the sentence in the Interface file line. The agent told the user that its own account in the re-grill had been wrong, and recommended dropping the stop: in four runs it had fired three times on right plans and never on its case, and the user sees the table at the Core question while the reviewers check it. The user agreed. SR3-F6, SR3-F8 and SR3-F9 concern the stop and are resolved by its removal.
- Choices under the other Findings, each on the agent's recommendation: the rules a Task moves are asked before they are pinned (SR3-F3, option b); a contract choice is asked in Specify (SR3-F4, option a); D-fit-smaller-models.11 holds and the `inspect` steps are merged (SR3-F11, option a); CTX-08.S3 is reworded to what the function does (SR3-F7).
- SR3-F2 needed a fact only the user has: which of Python, JavaScript or TypeScript, Go and Java their work uses. The user answered: "All but Java". The Java entries left the list of D-fit-smaller-models.95 and the patterns of D-fit-smaller-models.106, an import inside a Go import block is seen, and CTX-09 gained one Scenario for Go and one for TypeScript.
- Decisions changed: D-fit-smaller-models.7, .29, .45, .67, .74, .80, .93, .94, .95, .96, .97, .98, .99, .100, .102, .104 and .105 in this record; the wording "private risk check" in D-grill-in-spec-driven.14 and .29, D-adopt-sdd-ideas.21 and D-prevent-overengineering.32. New Decisions: D-fit-smaller-models.107 to .114.
- The accepted Findings were applied to the plan: the spec has 88 criteria and 123 Scenarios, and the 31 `inspect` Scenarios of the two re-grills hold 50 steps where they held 107; `design.md`'s section of 2026-12-22 has no rule module; `tasks.md` has 28 Tasks in eight Tickets for the two re-grills, without Ticket K22. Both gates pass with no error.
- No Lessons were recorded: D-fit-smaller-models.25 deletes the layer.

### Verification round 4 (2026-12-22)
- The user gave Execution Approval ("Execute") and chose Opus workers checked by the agent. The 32 open Tasks were built: fix Ticket K14 and Tickets K15 to K21 and K23. Two plan errors showed at Execute and the agent corrected them, each in its own commit: T62 was built before the tests of K14, whose gates failed until it was; and T66 named a parser fix, because the loop had not built what D-fit-smaller-models.91 says. The run after the build was made and reported (`docs/research/small-model-quality-loop/after-the-build.md`).
- The fourth Verifier ran as a full round, because the last Ticket is no fix Ticket. It reported FAIL: 125 of 125 Scenarios proven, 117 tests passing, 2 of 3 injected faults caught, and two failed items.

#### VR4-1 · Nothing proves that a draft record's Decisions do not bind
- **Item**: with the check for `active` taken out of `binding_decisions` in `phase_start.py`, all 117 tests pass. A draft record's Decisions are then printed as `Binding Decision:` lines in every phase-start block and, through `decision_lines`, in every review context. CTX-01 and REV-03 promise "every Decision that binds those paths", and the read rule says a draft binds nobody; every fixture behind their Scenarios holds only active records. The code is right; the proof is missing.
- **Options**: (a) Add the proof: one Scenario under CTX-01, a draft record's Decisions are not listed as binding, with one test on a fixture that holds a draft record. The review contexts call the same function, so one Scenario covers both. (b) Leave it unproven: the survivor is recorded as accepted.
- **Recommended**: (a). A draft that binds would hand a phase the Decisions of a grill that is still running, and the fix is one Scenario and one test with no code change.
- **Answer**: (a).

#### VR4-2 · The test skill contradicts the Decision on a Given that cannot be built
- **Item**: `skills/tdd/SKILL.md` says "A Given the interface cannot produce is a wrong Scenario: stop and ask." D-fit-smaller-models.96 replaced that rule: a detail of a Given that no Then depends on is reworded without a stop, and only a Given whose substance cannot be built stops the Task. The Piece that works a Task follows the Decision and loads the test skill for every test, so an agent reads opposite instructions for the same case. The sentence came with the prototype's file in T78; the agent had compared that file with its Scenarios and did not see the conflict.
- **Options**: (a) Fix the skill: the sentence becomes "When the interface cannot produce a Given's substance, stop and ask." (b) Change the Decision: D-fit-smaller-models.96 is withdrawn and every Given the interface cannot build stops the Task.
- **Recommended**: (a). The Decision is the user's and came from run Q7, where GLM stopped twice over a detail no outcome depended on.
- **Answer**: (a).
- With both items decided, the agent planned them as fix Ticket K24 (T96 and T97). CTX-01.S2 is written into the spec with the plan; T97 rewrites DOUBT-01.S1 so that it also names the tdd skill. The failed report stays in place for the re-verification round.
- The user approved fix Ticket K24 ("Yes"), and T96 and T97 were built. The re-verification round checked only the two fixes, planted the surviving fault again and saw it killed, and reported PASS on 2026-12-23: 126 of 126 Scenarios proven, 118 tests passing.

### After the pull request (2026-12-23)
- The user asked to push the branch and open the pull request. On reading it they said: "The research docs were useful, but they can be gitignored." → D-fit-smaller-models.115

## Decisions

### D-fit-smaller-models.1 · The skills shrink, and what is essential stays protected
- **Choice**: The skills are shrunk and simplified until a smaller model can handle them, and what is essential in the workflow stays protected. Most of today's protections are kept; size and complexity are what goes.
- **Reason**: In the trial a smaller model read about 33,000 words of skill text and still never opened two files it was told to follow. The user judged that the skill has grown too large for these models and wants most of its protections kept.
- **Trade-off**: Protections that exist only as long prose are cut back, and every later addition has to fit a budget.
- **Binds**: feature · **Decided by**: user

### D-fit-smaller-models.2 · A part that is not essential moves out of the main path
- **Choice**: A part of the workflow that is not essential stays in the repository, in a file the model opens only when a named trigger occurs. The files every run reads keep one line for the trigger and nothing else about it. A part is deleted only when a Decision of this record says so for that part.
- **Reason**: A smaller model reads the same amount on a normal run whether a part is moved or deleted, and moving leaves every earlier Decision standing and is undone with one edit.
- **Trade-off**: The repository's total text stays large, and each moved part depends on a one-line trigger that the model can still miss.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.3 · A part is essential when it contributes to the outcomes a staff engineer delivers
- **Choice**: A part of the skills is essential when it contributes to one of these outcomes: software free of bugs; minimal coupling; a Change that respects the design; reuse of libraries, frameworks and existing code instead of re-implementation; tests that are actually useful; simplicity; honesty about what was done; true edge cases thought through; and a Change that touches only what is needed. A part that contributes to none of them is not essential.
- **Reason**: The user stated the goal of the workflow as these outcomes, delivered the way a staff engineer would. A test for "essential" that is tied to them can be applied to any section of any file.
- **Trade-off**: Parts that serve only the process, such as status bookkeeping, lose their place, and deciding whether a part contributes is still a judgment.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.4 · The skills are audited against those outcomes before the Spec is written
- **Choice**: Every section of the workflow's skills and agents is audited against the outcomes of D-fit-smaller-models.3, and the audit is written down as `docs/research/skill-audit.md`. The Spec's cuts and moves are taken from it.
- **Reason**: The cuts need evidence section by section, and the user asked for the audit before anything is planned.
- **Trade-off**: Planning took longer and produced a large research note, which has to stay out of the skills' reading path.
- **Binds**: feature · **Decided by**: user

### D-fit-smaller-models.5 · Two more outcomes are essential: what the user asked for, and a readable trail
- **Choice**: Besides the nine outcomes of D-fit-smaller-models.3, a part of the skills is essential when it contributes to one of these two: the Change is what the user actually asked for (the grill, the Decisions, the reviewers' Thought Partnership dimension); and the work leaves a readable trail that can be referenced later and that survives a context compaction (the Grilling Record with its Session path, commit bodies, the Communication dimension).
- **Reason**: The nine outcomes describe the software that gets built. The user also needs the Change to be what was asked for, and needs a trail that can be referenced later and that survives a context compaction.
- **Trade-off**: The Grilling Record and its complete Session path stay in the Main path, which keeps words the first recommendation would have cut.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.6 · The main path is cut into pieces by moment of use
- **Choice**: Each phase's instructions are cut into pieces where the moments of use differ, so that the model opens a piece when it reaches that moment. No piece is above 1,200 words. Each piece ends by naming the next one, before every Task a command prints the next Task and the per-Task rules in short, a template sits in the piece that writes its artifact, and a piece never points sideways to another file: it carries the sentences its step needs.
- **Reason**: In the trial the per-Task rules were read once and half lost 75 tool calls later, templates were read long before they were used, and a pointer to another file was never followed while the file named for the next phase always was.
- **Trade-off**: There are more files to keep in step, and every hand-off line is a place where the model can stop following.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-21 by fit-smaller-models (re-grill after the loop): a command (`phase_start.py task`) before every Task replaces opening the per-Task Piece again. In run B the Piece was reopened once in five Tasks; in runs G to K the command ran before 12 of 13 Tasks. The user agreed at the shared-understanding check of the re-grill.
- **Changed**: 2026-12-21 by fit-smaller-models (Design of the re-grill, D-fit-smaller-models.79): the limit of a Piece rises from 1,100 to 1,200 words.

### D-fit-smaller-models.7 · A script prints the facts the author needs at the start of each phase
- **Choice**: At the start of each phase the author runs one script command that prints a short block: whether graphify is installed and the graph is fresh, the project's rule files, one line for each Decision that binds the area (its ID and title, and the record that holds it), the legacy decision sources that exist, the skill's own path, and which piece to open next. The script reports and does not block a phase.
- **Reason**: Every script was obeyed in the trial, and the three lookups the model got wrong (graphify, the skill's path, the read rule) are ones `prep_review.py` already performs for the reviewers.
- **Trade-off**: A new script mode has to be built and tested, and the model can still skip running it, because nothing makes a phase wait for it.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-15 by fit-smaller-models (Q22): the block no longer prints confirmed Lessons, because the Lessons layer is deleted (D-fit-smaller-models.25).
- **Changed**: 2026-12-15 by fit-smaller-models (spec-review-1 SR1-F3, SR1-F4): the block lists each binding Decision in one line where it printed its whole Choice, and it names the legacy decision sources. The user chose this over about 8,000 to 10,000 words of Decision text at every phase start.
- **Changed**: 2026-12-22 by fit-smaller-models (re-grill after the quality loop): the Choice said the script does not block a phase. The user decided that it stops Tasks and Execute on a plan that keeps a business rule in an Interface file (D-fit-smaller-models.94).
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F1): the sentence added earlier that day, which let the script stop a phase on the plan's table of business rules, is withdrawn with the stop (D-fit-smaller-models.94).

### D-fit-smaller-models.8 · The Verifier becomes a named agent, and a missing agent type stops the skill
- **Choice**: The Verifier gets an agent file under `agents/`, like the Spec Reviewer and the Change Reviewer, and `install.sh` renders all three for each harness, omp included when its agent format allows. The Verifier has the reviewers' tool limits, the ban on the Edit tool included. A script builds the Verifier's context, so the author no longer writes the Verifier's prompt. The skill starts the agent type it names even when the harness does not list it; only when that start fails does it stop and tell the user. The main agent never writes a substitute prompt.
- **Reason**: The Verifier was the only independent agent whose prompt was written by the agent it checks, and a harness without the reviewer agent led the model to improvise one. A named agent also keeps the tool limits of D-adopt-sdd-ideas.7.
- **Trade-off**: A review or a verification cannot run on a harness until its agents are rendered there.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-15 by fit-smaller-models (spec-review-1 SR1-F10): says that the Verifier keeps the reviewers' Edit ban; it plants its faults in a scratch copy with the writing and shell tools.
- **Changed**: 2026-12-21 by fit-smaller-models (re-grill after the loop): a named agent type is started even when the harness does not list it. In run D opencode hid the installed agent from its list, and "no agent, stop" blocked the review. The user agreed at the shared-understanding check of the re-grill.

### D-fit-smaller-models.9 · The completion gate runs the Scenario checks itself
- **Choice**: `validate_state.py` runs the Scenario check for the feature and the cross-feature check for every feature, and fails when either fails. D-adopt-sdd-ideas.14 (`--all` fails on any break) then holds whatever the Verifier's report says.
- **Reason**: D-adopt-sdd-ideas.14 was a sentence in the Verifier's instructions, and the trial's Verifier waived it. Run by the gate, the rule holds whatever the report says.
- **Trade-off**: A repository that carries old breakage cannot complete any feature until that breakage is retired; `personal_assistant` has 34 such Scenarios.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.10 · The completion gate reads the report's own verdict
- **Choice**: `validate_state.py` takes the verdict from one verdict line of the Verifier's report and fails a report whose verdict is not PASS, including one that says "Not Ready" beside a passing sensor line and one with no sensor result.
- **Reason**: The gate's stated job is to reject a report that is not a pass, and it accepted one that says "Overall: Not Ready".
- **Trade-off**: None for new reports. Old reports need a second way of reading the verdict (D-fit-smaller-models.17).
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.11 · The earlier `inspect` Scenarios about skill text are retired in bulk
- **Choice**: This feature's `## Changes to Earlier Specs` section has one row per earlier feature (`integrate-skills`, `adopt-sdd-ideas`, `prevent-overengineering`) that retires every `inspect` Scenario of that feature except the ones the row lists by ID as still true. A Task marks each of them `**Proof**: retired` with a `Changed` line. This feature does not restate them one by one: its own Scenarios state structure and behavior (a piece's word limit, one home per essential rule, what a script prints), not sentences. This is an exception to the one-row-per-Scenario form of D-adopt-sdd-ideas.4, for this feature.
- **Reason**: Listing and restating 163 Scenarios one by one would rebuild, around the new files, the sentence-by-sentence contract that made the text grow.
- **Trade-off**: No Scenario pins an individual rule's wording any more. A rule lost in the rewrite is caught only by the audit tables and the Spec Review.
- **Binds**: feature · **Decided by**: user
- **Changed**: 2026-12-15 by fit-smaller-models (spec-review-1 SR1-F1): the rows named Scenarios by the path in their Given, which selected 79 of the 163 and none in `integrate-skills`. They now retire every `inspect` Scenario and list the exceptions.

### D-fit-smaller-models.12 · A test enforces a word budget on the skills
- **Choice**: A unit test under `tests/` fails when a main-path piece is above its word limit, or when the main path as a whole is above its budget. A limit is raised only by editing the test.
- **Reason**: Checks a script ran held in the trial, and rules left to a reader's judgment did not. Without a guard the text grows back one reasonable sentence at a time, as it did over four features.
- **Trade-off**: Someone has to pick the numbers, and a limit can still be raised by editing the test.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.13 · The reviewers gain checks for libraries and frameworks, coupling and minimal change
- **Choice**: Both reviewers keep their nine dimensions and their report format. Three outcomes that had almost no check get one under an existing dimension: use of libraries and frameworks instead of re-implementation, low coupling, and a Change that touches only what is needed.
- **Reason**: The user named these outcomes as what the workflow is for, and the audit found them checked by one bullet, by half a line, or not at all.
- **Trade-off**: Two lists remain, the outcomes and the dimensions, and they have to be kept mapped to each other. The reviewers' prompts gain a little text while everything else shrinks.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.14 · Unread fields, dead reference text and history-as-instruction are deleted
- **Choice**: Three kinds of text are deleted from the skills and their templates. Fields that are written and never read: the traceability table's Status column, the `Status` lines of `design.md` and `tasks.md`, the "Test count" boxes, and the Phase Execution Map, Granularity Check, Diagram Cross-Check and Co-location table of the `tasks.md` template. Dead reference text: `context-limits.md`, `code-analysis.md` and the Tips sections, whose two bullets that hold a rule found nowhere else move into the step they belong to. History written as instruction: sentences that forbid what only an older version of the skill did.
- **Reason**: Nothing reads these fields. They were stale or false in the trial and in five of this repository's six finished plans, and a pre-written template field is where the model's false statements came from.
- **Trade-off**: A plan file no longer shows its own status. Progress is read from the ticked Task boxes and the Verifier's report.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.15 · The agent ends its turn after each planning phase
- **Choice**: During planning the agent presents the spec and ends its turn, presents the design and ends its turn, and presents the tasks and ends its turn. It opens the next phase's piece only after the user replies. The user's agreement at each stop stays provisional (`docs/adr/0001`).
- **Reason**: A fixed stop is a rule a smaller model can follow, the stop is where the next Piece is opened, and the user sees the Scenarios, which the grill never shows, before a design is built on them.
- **Trade-off**: The user gives two more replies per feature.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.16 · A second trial is the feature's last Task, as evidence and not as a gate
- **Choice**: The last Task of this feature replays the first trial's request with GLM 5.3 Flash on opencode, in a fresh clone of the same project, with the new skills installed into a throwaway config folder. Before it, the same request is run once with the skills as they were before this feature, also on opencode, as a baseline. It writes a report that says which of the first trial's mistakes came back. The feature can complete whatever the report says; what came back is put to the user for a decision, like review Findings.
- **Reason**: Only a run by the smaller model speaks to the purpose of this feature. As a gate, one noisy run could start the kind of fix loop the Verifier rounds of `adopt-sdd-ideas` turned into.
- **Trade-off**: The feature can be called done while a targeted mistake still comes back. Each run costs about a dollar and 15 to 20 minutes.
- **Binds**: feature · **Decided by**: user
- **Changed**: 2026-12-15 by fit-smaller-models (spec-review-1 SR1-F8): a baseline run was added, because the first trial ran on omp and the second runs on opencode.

### D-fit-smaller-models.17 · Plans and reports written before this change keep passing the gates
- **Choice**: The gates read both shapes. The completion gate takes an old report's verdict from its `Overall:` line, and a plan that still has the fields and sections D-fit-smaller-models.14 deletes passes its validator. Only plans and reports written after this change must have the new shape.
- **Reason**: A gate that rejects every earlier feature on the day the new skills are installed would block work that has nothing to do with this change, including features in flight at work.
- **Trade-off**: The gate carries two ways of reading a verdict for as long as old reports exist.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.18 · Verbose instructions are simplified and useless ones are removed
- **Choice**: The current skills are audited for verbose instructions that can be said more simply and for instructions that serve no purpose, and this feature simplifies the first and removes the second.
- **Reason**: The user asked for it. The first audit judged whole sections and left the six neighboring skills unread.
- **Trade-off**: The rewrite is larger than the workflow's own 28 files.
- **Binds**: feature · **Decided by**: user

### D-fit-smaller-models.19 · Every skill file is audited by its own independent sub-agent
- **Choice**: Each Markdown file under `skills/` and `agents/` (51 files) is audited by one independent sub-agent, which writes a report on what in the file is too verbose, what contradicts other skills, and what other skills already cover. The reports are kept under `docs/research/skill-audit/per-file/`. The agent then evaluates the reports and grills the user on what they found, before the Spec is written.
- **Reason**: The user wanted each file judged alone, by an agent that had not seen the first audit, with contradictions and overlap between skills reported.
- **Trade-off**: It took 51 agents and about 5.8 million tokens. 170 of the 231 claimed contradictions are of medium or low confidence and were not checked one by one.
- **Binds**: feature · **Decided by**: user

### D-fit-smaller-models.20 · The rewrite covers the workflow and the six skills that hand their result to it
- **Choice**: This feature rewrites the 28 workflow files (`skills/spec-driven/`, `skills/grilling/`, `skills/domain-modeling/`, `skills/tdd/`, `skills/spec-review/`, `skills/code-review/`, `agents/`) and the 15 files of `diagnosing-bugs`, `codebase-design`, `improve-codebase-architecture`, `grill-with-docs`, `prototype` and `setup-spec-driven`. In `caveman`, `escrita-natural`, `research` and `resolving-merge-conflicts` it fixes only the confirmed contradictions.
- **Reason**: The same smaller model loads the six neighboring skills in the same flow, and they carry 58 contradictions, some of which block the workflow itself.
- **Trade-off**: About 11,500 more words are rewritten, and the four unrelated skills keep their verbose text.
- **Binds**: feature · **Decided by**: user

### D-fit-smaller-models.21 · Two scopes, Small and Full, and one spec template
- **Choice**: The workflow has two scopes. For a Full feature Design runs; for a Small one it runs only when the change holds an architectural choice. Both use one spec template, whose optional sections appear only when they have content, and the same closure gate. Research and the interactive walkthrough are trigger files opened by their own conditions, not by a scope. D-prevent-overengineering.19 and .39, which name four sizes, are rewritten to name these two.
- **Reason**: After the cuts, whether Design runs is the only difference a script or a step can tell apart. Four labels and two templates had produced five of the reported contradictions.
- **Trade-off**: "Large" and "Complex" are lost as a signal of how deep to go. Depth follows only from what the grill finds.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.22 · The agent may change a Decision it made, in the open
- **Choice**: A Decision marked `Decided by: agent` may be changed by the agent, in Design or while applying an accepted Finding. The agent rewrites it in place with a `Changed` line and names the change in its summary to the user. A Decision marked `Decided by: user` changes only when the user says so. Every file states this one rule.
- **Reason**: These Decisions were judged not worth a question when they were made. The files gave two answers, and in the trial an accepted Finding changed one with no rewrite and a report that nothing had changed.
- **Trade-off**: A default the user saw at the shared-understanding check can change later without a question. It is visible only in the `Changed` line and in the summary.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.23 · Failed verification items are written down, then grilled one by one
- **Choice**: The Verifier always finishes its whole run and writes every item that failed into its report. Nothing is fixed and nothing is asked while it runs. After the run, the agent grills the user on the failed items, one item per turn, and the user decides each one. Items with one cause and one fix are one item. Only then are the fixes the user chose planned as one fix Ticket and built. There are no automatic fix rounds.
- **Reason**: A failed verification means the code and the plan disagree, and which of the two is wrong is the user's call. The user does not want to be asked while the Verifier runs, and wants every failed item written down first.
- **Trade-off**: Even a one-line fix waits for the user's decision.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-21 by fit-smaller-models (re-grill after the loop): items with one cause and one fix are one item. In run I the 34 Scenarios an earlier feature left unproven were put as "failed item 1 of 34". The user agreed at the shared-understanding check of the re-grill.

### D-fit-smaller-models.24 · Without SonarQube the Change Review asks the user, and may run without it
- **Choice**: When SonarQube is not connected, `/code-review` asks the user what to do. The user either fixes the connection and runs it again, or tells it to run without SonarQube; then the review runs and its report says the Sonar evidence is missing. The Change Review is the independent check of low coupling, design fit, reuse, simplicity and minimal change. The Verifier's "Code Quality" tick table is removed: the Verifier proves Scenarios.
- **Reason**: The Change Review is the only real check of five Outcomes, and it could not start without SonarQube. The user wants to choose each time between fixing the connection and going without it.
- **Trade-off**: A review without SonarQube is weaker on duplicated code and security hotspots. When no Change Review runs, nothing independent checks those five Outcomes, because the Verifier's tick table is gone.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.25 · The Lessons layer is deleted
- **Choice**: The Lessons layer is removed from the workflow: `lessons.md`, `lessons.py`, and every step that loads or writes a Lesson in the skills, the agents and the scripts. Existing `lessons.json` and `LESSONS.md` files are left where they are, unread. The general rule one confirmed Lesson held (every clause of a criterion gets a Then step in some Scenario) moves into the piece that writes Scenarios. When the user rejects a Finding for a reason that is a rule for the future, that rule is recorded as a Decision under the record's `## Review` section, which the reviewers read.
- **Reason**: 2 of the 40 Lessons recorded in two repositories were ever confirmed, what recurs belongs in the skill or in a Decision, nothing checks a Lesson, and the user finds the Specs, the Grilling Records and the code graph a richer and more complete context.
- **Trade-off**: A mistake repeated across features is caught by no mechanism. The user has to notice it and ask for a rule.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.26 · A diagnosis commits its red test as a Scenario, and Specify adopts it
- **Choice**: When `diagnosing-bugs` hands off to Specify, it commits the repro as its own commit: a red test that carries the Given/When/Then of the violated expectation and a comment naming the production issue it came from. Specify copies that Scenario into the bug fix's Spec and gives it its ID; the fix's Task then adds the ID to the test and makes it pass. The skill no longer says to leave the repro uncommitted or that the repro going green is how Execute knows the bug is gone. A Scenario that lives only in a test, with no Spec, is not built here: it is a deferred idea for a feature of its own.
- **Reason**: A reproduced bug is a real expectation being violated, so it is written down as a Scenario when it is found. Leaving the repro uncommitted blocked the Spec Review the skill itself asks for.
- **Trade-off**: The branch's test suite is red until the fix lands, and between the diagnosis and the Spec the Scenario has no ID and no validator knows it.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.27 · This feature is Large scope
- **Choice**: `fit-smaller-models` is planned at Large scope, confirmed by the user as the last question of the grill. Under D-fit-smaller-models.21 that is a Full feature.
- **Reason**: 43 files, four scripts, a new agent, a new script mode and a trial are far more than ten Tasks, and the research is already written down in the trial report and both audits.
- **Trade-off**: None beyond the Design phase a Large feature requires.
- **Binds**: feature · **Decided by**: user

### D-fit-smaller-models.28 · The Core is the Main path as Pieces, with the phase-start script
- **Choice**: The Core of this feature is the Main path cut into Pieces, together with the script that prints each phase's facts. Everything else is Periphery: the Trigger files, the repairs to the completion gate, the Verifier agent, the reviewers' new checks, the removal of the Lessons layer, the rewrite of the neighboring skills, the contradiction fixes and the second trial.
- **Reason**: It is the part a smaller model reads and runs on every feature, which is what the purpose is about.
- **Trade-off**: The gate repairs and the Verifier agent get Periphery treatment in Design although they protect the result.
- **Binds**: feature · **Decided by**: agent

### D-fit-smaller-models.29 · The word limits
- **Choice**: A Piece or a Trigger file holds at most 1,200 words, an agent file at most 1,600 words, and the whole Main path (the Pieces and the agent files together) at most the total that D-fit-smaller-models.79 gives, 24,000 words. A limit the rewrite cannot meet is put to the user, who shortens the text or changes the limit; the agent does not raise it.
- **Reason**: The first audit estimated about 19,300 words on the main paths after treatment, and no piece above about 1,100.
- **Trade-off**: The numbers come from estimates and may need one correction after the rewrite, made by editing the test.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-15 by fit-smaller-models (closure gate of the spec): an agent file got its own limit of 1,600 words. A harness loads an agent's instructions in one piece, so they cannot be cut by moment of use, and the audit estimated 1,400 to 1,550 words for each after treatment.
- **Changed**: 2026-12-15 by fit-smaller-models (spec-review-1 SR1-F11): says who decides when a limit cannot be met.
- **Changed**: 2026-12-17 by fit-smaller-models (re-grill after the loop): the user raised the limit for the Pieces and agent files together from 20,000 to 20,500 words (D-fit-smaller-models.60).
- **Changed**: 2026-12-21 by fit-smaller-models (Design of the re-grill, D-fit-smaller-models.79): a Piece or Trigger file may hold 1,200 words and the Main path 21,500. The re-grill adds about 1,290 words for the five lenses, and rule text is not cut to make room.
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F13): the Choice still gave the total as 21,500 words.

### D-fit-smaller-models.30 · How a contradiction with one right side is settled
- **Choice**: A reported contradiction that has one right side is fixed without a question, by this order: what the script does, then an active Decision, then the glossary, then the more specific file. Where a script contradicts a Decision, the script changes.
- **Reason**: Most of the 231 reported contradictions have one right side, and an order avoids a question for each of them.
- **Trade-off**: A contradiction settled by this order is not put to the user, and the medium- and low-confidence ones are judged by the agent during the rewrite.
- **Binds**: feature · **Decided by**: agent

### D-fit-smaller-models.31 · One home per rule
- **Choice**: Each rule has one home: the file that states it in full, which is the Piece of the step that first applies it. Another Piece may repeat the sentences its own step needs (D-fit-smaller-models.6), and no more. `SKILL.md` keeps only the rules that hold across every phase.
- **Reason**: 19,573 words state something another place also states, the 13 Critical Rules are restated in at least 286 places, and the trial's model gave the repetition as its reason for skipping a file.
- **Trade-off**: A sentence a later step needs is written twice, and the two copies have to be kept in step.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-15 by fit-smaller-models (spec-review-1 SR1-F5): a Piece may repeat the sentences its own step needs, as the user's D-fit-smaller-models.6 says; "written once" left a later step with a rule's name and nothing it could open.

### D-fit-smaller-models.32 · Tickets stay in every plan
- **Choice**: Every plan keeps its Ticket block (D-grill-in-spec-driven.23, .24 and .39 stand).
- **Reason**: It is the default of D-fit-smaller-models.2, and the one-Ticket block is a fixed structure the trial's model filled in correctly.
- **Trade-off**: A plan of one Ticket carries a block that serves no Outcome.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-15 by fit-smaller-models (spec-review-1 SR1-F19): split in two; the list of Trigger files is now D-fit-smaller-models.52.

### D-fit-smaller-models.33 · The Verifier writes only its report
- **Choice**: The Verifier writes its report and nothing else: no status field, no plan file.
- **Reason**: Two files told the Verifier to write nothing else while others gave it Lessons and status fields to write.
- **Trade-off**: None.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-15 by fit-smaller-models (spec-review-1 SR1-F19): split in two; the fault count is now D-fit-smaller-models.53.

### D-fit-smaller-models.34 · What a decision on a failed verification item is
- **Choice**: For each failed item the user decides one of two things: fix the Change, or change the Spec (rewrite or retire the Scenario). Either way the Verifier runs again. The decisions are recorded in the Grilling Record's Session path, like a review grill. Deciding an item does not authorize building: the fix Ticket is built on the user's go-ahead, as fixes after a review are. The bound of three fix rounds goes, because no round runs without the user.
- **Reason**: Both outcomes lead to a verification that can pass with no special case in the gate, and `docs/adr/0001` already says that only an explicit go-ahead authorizes building.
- **Trade-off**: A gap cannot be accepted and left: it is fixed, or the Spec is changed to say what is true.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.35 · Templates show only required sections
- **Choice**: A template shows only the sections every plan must have. An optional section is one line that says when to add it.
- **Reason**: A model completing a template fills what the template shows, which is how an unrequested `## Unchanged Behavior` criterion appeared in the trial.
- **Trade-off**: An author who needs an optional section has less to copy from.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.36 · Skill files use the installer's path token
- **Choice**: Every skill file names the skill's directory with the `{{SPEC_DRIVEN_DIR}}` token that `render-adapters.js` already replaces at install time, instead of `<skill-dir>`.
- **Reason**: The token exists and only four files use it; the trial's model guessed the path and needed three extra calls.
- **Trade-off**: Read uninstalled, in this repository, the files show a token and not a path.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.37 · Missing graphify stops the phase
- **Choice**: When graphify is not installed, the phase-start block says so and tells the model to stop and ask the user to install it.
- **Reason**: That is the existing rule, which sat in a file the trial's model never opened, so the model claimed graphify was missing and carried on.
- **Trade-off**: None.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.38 · A Task may name its code file and its test file
- **Choice**: `validate_tasks.py` does not warn when a Task's `Where` names one code file and its test file.
- **Reason**: The one-file rule cannot hold together with co-located tests, and it produced 17 to 22 identical warnings in each plan of `adopt-sdd-ideas`.
- **Trade-off**: The warning still fires for a Task that names more than a code file and its test, which catches less than before.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.39 · How the second trial is run
- **Choice**: The second trial installs the new skills into a throwaway config folder, never into the user's real setup, and Execute does not run `install.sh` against it (D-prevent-overengineering.31 stands). If the trial cannot run, its Task stays open and the user is told.
- **Reason**: The trial must not change the user's configuration, and a trial that silently did not run would be reported as evidence.
- **Trade-off**: The feature cannot complete while OpenRouter or opencode is unavailable.
- **Binds**: feature · **Decided by**: agent

### D-fit-smaller-models.40 · The neighboring skills get a word limit too
- **Choice**: The 15 files of the six neighboring skills together hold at most 7,500 words when this feature is verified. The Verifier counts them once; no lasting test enforces the figure.
- **Reason**: The per-file audit estimated 6,558 words left in those files; a limit makes "verbose instructions are simplified" (D-fit-smaller-models.18) checkable for the files that are not Pieces.
- **Trade-off**: The number comes from an estimate, and one long skill can use up the room of the others.
- **Binds**: feature · **Decided by**: agent
- **Changed**: 2026-12-15 by fit-smaller-models (spec-review-1 SR1-F17): the lasting test was dropped. D-fit-smaller-models.12 asked for a budget on the Main path only, and the figure here checks a one-time shrink.

## Design

### D-fit-smaller-models.41 · The Core lives in folders: `pieces/`, `triggers/`, and two scripts
- **Choice**: Each workflow skill keeps `SKILL.md` as its entry Piece; its other Pieces live in `pieces/` and its Trigger files in `triggers/`; `skills/spec-driven/references/` goes away. A file's folder says what it is, and the `Next:` lines carry the order: there is no manifest. The phase-start command is a new script, `skills/spec-driven/scripts/phase_start.py`, which reuses functions of `prep_review.py`. `prep_review.py` gains a `verify` mode that builds the Verifier's context.
- **Reason**: A folder cannot drift from the file it holds. A manifest would be a second, hand-kept copy of the order the `Next:` lines state, and hand-kept copies are where the audit found the stale data.
- **Trade-off**: Every path under `references/` changes, so links in earlier specs and records point at files that no longer exist; a file's kind is changed by moving it.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.42 · The plan templates drop three hand-kept copies
- **Choice**: A new spec has no Decisions table: it links its Grilling Record and keeps an `## Assumptions` section. A new spec has no Requirement Traceability table. A new `tasks.md` has no Execution Plan diagram and no `Depends on` fields: Tasks run in the order they are listed, and a Ticket's `Blocked by` is the only dependency notation. The validators stop requiring the three in new plans and still check them where an older plan has them.
- **Reason**: Each is a copy of something another file or a script already holds; each costs words in every plan, and the trial's model failed its edits on one, left another stale and failed a gate on the third.
- **Trade-off**: A reader opens the Grilling Record to see a spec's Decisions, and a Task cannot state a dependency other than its place in the list.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.43 · The fact-finding functions live in `phase_start.py`
- **Choice**: The functions that find a phase's facts (`ensure_graphify`, `refresh_graph`, `standard_sources`, `feature_records`, `features_dir`, `latest`, `disposition_status`, `run`, `must_git`, `Stop` and `SKILL_DIR`) move from `prep_review.py` into `phase_start.py`, and `prep_review.py` imports them from there.
- **Reason**: `phase_start.py` is Core and `prep_review.py` is Periphery, and the Periphery depends on the Core, never the reverse (D-prevent-overengineering.15, .20).
- **Trade-off**: Eleven definitions move, so `prep_review.py` and its tests change although their behavior does not. D-fit-smaller-models.41 says the new script "reuses functions of `prep_review.py`"; the reuse stands and the direction of the import is the other way round.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-15 by fit-smaller-models (spec-review-1 SR1-F13): three more functions move, because the block's `execute` line needs them and the two modules must not import each other.

### D-fit-smaller-models.44 · A file's kind follows from its path, and the layout checks are test support
- **Choice**: Under a workflow skill (`spec-driven`, `grilling`, `domain-modeling`, `tdd`, `spec-review`, `code-review`), `SKILL.md` and every file in `pieces/` is a Piece, every file in `triggers/` is a Trigger file, and any other Markdown file is an error. Files under `agents/` are agent files. The checks of the word limits and the layout live in `tests/skill_layout.py` and are not installed with the skills.
- **Reason**: The limits are this repository's own concern; a project that uses the skills has no skill tree to check.
- **Trade-off**: The list of workflow skills and of neighboring skills is a constant in a test file, and a new skill has to be added to it.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.45 · What the phase-start block holds
- **Choice**: `phase_start.py task <feature>` prints the next unticked Task and the per-Task rules in short (D-fit-smaller-models.6). `phase_start.py <specify|design|tasks|execute> [feature] [--paths PATH ...]` prints one fact per line: the repository, the skill's directory, graphify and the refreshed graph, the rule files, one line for each binding Decision (its ID and title, and the record that holds it), the Decisions of the feature's own record once, with their full Choice and not among the one-line entries, the feature's record even when it is still a draft, the legacy decision sources that govern the paths (the root `docs/adr/`, and a nested one only when the folder that holds it overlaps the paths), and the Piece to open. A file under `docs/research/` is never listed as a rule file. For `execute` it also says one of three things about the Spec Review: there is none yet, the latest one has a Finding without a Disposition, or every Finding of the latest one is decided. For `specify` it also prints the glossary's lines (D-fit-smaller-models.71), and for `specify` and `design` one line per Interface file when paths are given; `phase_start.py boundaries` prints the Waiting points (D-fit-smaller-models.100). For `specify` the author passes the paths; for the other phases they are the Areas of the feature's record.
- **Reason**: Each line is a fact the trial's model looked up wrongly or not at all, or a fact a rule depends on: Execution Approval needs the Dispositions (`docs/adr/0001`).
- **Trade-off**: The model has to open a record to read a binding Decision in full, and a title can be skimmed past. In this repository the one-line list is about 1,500 words.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-15 by fit-smaller-models (spec-review-1 SR1-F3, SR1-F4, SR1-F6, SR1-F14): one line per binding Decision instead of its whole Choice; the legacy decision sources are named; research notes are never rule files; and the `execute` line tells "no review yet" from "every Finding decided".
- **Changed**: 2026-12-16 by fit-smaller-models (check before the trial, on the user's "Fix the defects"): the block names a draft record, lists a nested `docs/adr/` only for the paths it governs, and prints the feature's own Decisions once.
- **Changed**: 2026-12-21 by fit-smaller-models (re-grill after the loop): the command gains the `task` mode.
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F13): the Choice named neither the glossary lines, the Interface file lines nor `boundaries`.

### D-fit-smaller-models.46 · The validators check what a plan has, with no version flag
- **Choice**: `validate_spec.py`, `validate_tasks.py` and `validate_state.py` tell an older plan from a newer one by what is in it: a Decisions table, a traceability table, a diagram or a `Depends on` field is checked where it exists and not required where it does not. A report's verdict is its `**Verdict**:` line, or the `**Overall**:` line of a report written before this change; a report with neither fails.
- **Reason**: A version line would be one more field for the model to write and get wrong, and D-fit-smaller-models.17 only needs older plans to keep passing.
- **Trade-off**: A new plan that carries an old section by mistake has that section checked by the old rules.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.47 · omp gets the three agents with a two-line header
- **Choice**: `render-adapters.js` writes each agent to `<omp agent folder>/agents/<name>.md` with a header of `name`, `description` and a `tools` list that holds the reading, searching, shell and writing tools and no editing tool, and with no `spawns` line, when `omp` is on PATH or the folder exists. Whether omp then offers them as agent types is confirmed by one run of omp during Execute.
- **Reason**: omp's bundled agents show the format: an agent without a `tools` list has every tool, and one without `spawns` starts no sub-agent.
- **Trade-off**: The exact tool names are confirmed by the one run of omp; if omp's list cannot keep writing while leaving out editing, the read-only rule in the agents' text is the guard there (D-adopt-sdd-ideas.20).
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-15 by fit-smaller-models (spec-review-1 SR1-F10): the omp agents get a `tools` list without an editing tool, as D-adopt-sdd-ideas.7 intends.

### D-fit-smaller-models.48 · A rule wins over its own example
- **Choice**: Where a file's example contradicts the rule the same file states, the rule wins and the example is fixed. This extends the order of D-fit-smaller-models.30.
- **Reason**: Seven of the high-confidence contradictions are an example against its own rule, and the trial's model copied examples.
- **Trade-off**: None.
- **Binds**: feature · **Decided by**: agent

### D-fit-smaller-models.49 · `tdd` stays the home of the test loop
- **Choice**: The red, green, refactor loop for one Scenario is stated in `skills/tdd/SKILL.md` and nowhere else. The per-Task Piece calls `tdd` by name for each `test` Scenario (D-grill-in-spec-driven.26 stands).
- **Reason**: The loop has one home, and `tdd` is also loaded on its own when the user asks about tests.
- **Trade-off**: A Task with a `test` Scenario reads two files, the per-Task Piece and `tdd`, about 1,600 words together.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.50 · The trial runs opencode on a private server with redirected folders
- **Choice**: Both trial runs install with `CLAUDE_CONFIG_DIR`, `OPENCODE_CONFIG_DIR` and `PI_CODING_AGENT_DIR` pointing into a throwaway home, and run `opencode run --standalone` with `HOME` and `XDG_CONFIG_HOME` pointing at that home and with the project clone outside the real home tree. The data, cache and state folders stay the real ones, so opencode keeps its own sign-in. The first step checks that opencode lists the throwaway skills and none of the real ones; if no isolation can be found, the Task stops and the user is told (D-fit-smaller-models.39).
- **Reason**: opencode's background service keeps the user's real configuration whatever the environment says; only a private server reads the variables. Whether it then reads skills from the redirected Claude folder is not yet verified.
- **Trade-off**: The trial depends on a behavior of opencode that is checked only when the trial starts.
- **Binds**: feature · **Decided by**: agent
- **Changed**: 2026-12-16 by fit-smaller-models (T45): the check with the three variables alone failed, because opencode reads `~/.claude/skills` by the home folder and also walks up from the working folder. The agent found an isolation that leaves the user's real setup untouched (a throwaway home and a clone outside the home tree) and went on instead of stopping.

### D-fit-smaller-models.51 · The scripts carry out the read rule, and its text is a Trigger file
- **Choice**: The review contexts that `prep_review.py` prints (`spec`, `change` and `verify`) hold what the phase-start block holds about Decisions: one line for each Decision that binds the paths under review, and the legacy decision sources that exist. The two discovery listings run at the start of Specify and in the Spec Review, and nowhere else. The read rule's text (what binds, the legacy decision sources, what to do when the index is broken) moves to the Trigger file `skills/spec-driven/triggers/decisions.md`, which a consumer opens when it needs the Decisions that bind some paths and has no script-built block, or when the block names a record it could not read.
- **Reason**: `references/decisions.md` goes away with its folder (D-fit-smaller-models.41), and the trial's author never opened it. A reviewer that gets the binding Decisions printed no longer reads 1,844 words to find them.
- **Trade-off**: A skill outside a phase, such as a bug diagnosis, still applies the rule by reading, from the Trigger file.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-15 by fit-smaller-models (spec-review-1 SR1-F3, SR1-F4): the contexts carry the one-line list, not every Choice; and the Decision now says where discovery runs.

### D-fit-smaller-models.70 · A judgement step is carried by a written trace, with a script printing the inputs it can
- **Choice**: Each judgement the five lenses ask of the agent is carried by a short written trace at the step where it is made, which the user sees at the next stop and a reviewer compares with the artifact. Where a script can supply the inputs, it prints them: the glossary's Relationships and Rules at the start of Specify, and the convention documents and the nearest existing tests before a Task. Worked examples are kept for tests only.
- **Reason**: In the runs GLM did the fixed steps that leave something written (the Grilling Record after every answer, in every run), opened what a script named and copied literal text; it skipped principles and conditional steps (the glossary "the moment the grill settles it", "the questions model the domain"). It copies an example's content as well as its pattern, so examples are kept where the failure is a pattern to recognize.
- **Trade-off**: A trace can be filled for form. Two script changes have to be built and tested, and the additions do not fit the word limits of D-fit-smaller-models.29.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.71 · The glossary pass
- **Choice**: `phase_start.py specify` prints one line naming the glossary's terms and one line for each of its Relationships and Rules, from the `CONTEXT.md` files that govern the paths. Before its first question about the feature, the agent writes a table, the glossary pass. The request touches the terms it names and every term a Relationship ties to them. The table has one row for every Relationship and Rule that names a touched term and one for each term the request adds: one row per line, never a group. Each row holds the line, then a cell that starts with `keeps`, `changes` or `undecided`, then the question that asks about it. `keeps` stands alone: a reason, a condition, or an exception to the line's "every", "only" or "never" makes the row `changes`. The pass is shown in the agent's first message and written into the record's Context when the record is created. A grill outside spec-driven takes the lines from `CONTEXT.md` itself. The rule lives in `skills/grilling/SKILL.md`.
- **Reason**: The four questions the judged runs missed are each a Rule or a term of the project's glossary set beside the request (DOM-01).
- **Trade-off**: Choosing which lines the request touches is still the agent's judgement, and in a large glossary the table is long.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-22 by fit-smaller-models (re-grill after the quality loop): in runs Q1 and Q2 the pass took only the lines that named the request's own term, and marked a Rule the request breaks as `keeps`, with a reason. With the touched terms widened and `keeps` bare, the pass was right at the first try in Q3 to Q7.

### D-fit-smaller-models.72 · Every question entry of a record carries a `Glossary` line
- **Choice**: In a Grilling Record, each question's entry ends with `- **Glossary**:` followed by the term, Relationship or Rule that the answer settled and that was written into `CONTEXT.md` in the same step, quoted, or by `no change`. The step after every answer is: append the entry, write the glossary when the line is not `no change`, ask the next question. The entry's Answer line holds only what the user picked; a choice the agent made is a default, `Decided by: agent`.
- **Reason**: Every run wrote the record after every answer and wrote the glossary late. The line turns the conditional step into a field of the fixed one (DOM-02).
- **Trade-off**: One more line in every question entry, and `no change` can be written without thought; the Spec Reviewer compares the lines with the glossary's diff.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-22 by fit-smaller-models (re-grill after the quality loop): in run Q2 a record showed "(a)" as the answer to a question that had never been put to the user.

### D-fit-smaller-models.73 · A `Boundaries` line per criterion, from seven kinds
- **Choice**: After the Scenarios of a criterion, the spec carries one line, `**Boundaries**:`, that goes through seven kinds of boundary and gives for each the Scenario that covers it, the question that asked about it, or `none`: nothing, one and many; the limits the criterion or the code names; each kind of the thing the glossary or the code tells apart; text as people type it (letter case, accents, spaces, characters with a special meaning); order and repetition (twice, on something already gone); what the things it touched and did not touch look like afterwards; and the action while another is under way. For "afterwards", a criterion about a failure also gets a Scenario in which the user's next ordinary action works as before. For "meanwhile", the agent runs `phase_start.py boundaries <feature> --paths <files>`, which prints the Waiting points of the code the behaviour runs through, and writes a table under `### Spec writing` in the record with one row per Waiting point: whether the action can overlap it, what the user sees when it finishes afterwards, and the Scenario or question. The value for "meanwhile" is a question or `none`, never an unasked Scenario (D-fit-smaller-models.80), and `none` is allowed only when no row says yes. A Given holds only what the outcome depends on and what the interface can build. The Scenarios a line names without a question are the edge cases the agent added, and the presentation of the spec lists them. No script checks the line: it is a trace the user reads at the stop after the spec and the Spec Reviewer compares with the criteria.
- **Reason**: D-fit-smaller-models.62 needs a step that makes the agent look for boundaries, and something the user and the Spec Reviewer can read (EDGE-01). Run against the first trial's feature, the seven kinds give the cases no run tested: text past the 40 characters a Title keeps, a word every Agent Message holds, accents and padded text, a second delete, a Message sent after a delete, and a delete while the Agent is writing.
- **Trade-off**: Every criterion gains a line, also where most kinds are `none`. Nothing makes a criterion carry the line but the template and the Spec Reviewer.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-21 by fit-smaller-models (spec-review-2 SR2-F3, SR2-F7): the gate check is dropped: the user's answer named two script changes, both printing inputs, and the check would fail an older spec that gains one criterion.
- **Changed**: 2026-12-22 by fit-smaller-models (re-grill after the quality loop): "meanwhile" was a kind to think of, and in Q1 to Q3 GLM wrote `none` while a send in flight painted into a cleared page. With the Waiting points printed and a row for each, it found the races from the code in Q4 to Q7, three of them unknown to the judge. The Scenario after a failure answers the bug of Q6, where a failed call left the page stuck.

### D-fit-smaller-models.74 · The Core question is a table of business rules, modules and interfaces
- **Choice**: `design-1-core.md` states the separation of D-fit-smaller-models.63 before the simplicity rules. The Core question, which Design always asks, is a table with one row per business rule the criteria state: the rule, the module that holds it, the interface it is reached through, and what its Scenarios are tested by calling, which is that same module. The table holds business rules only: a wire contract is no row. The phase-start block of Specify and Design lists the Interface files of the paths; none of them stands as a rule's module, and keeping a rule in one is never offered as an option (no script enforces this: D-fit-smaller-models.94). A rule's failure is an error named in the glossary's terms, and its state lives in an object the interface creates. The scope reasoning counts a business rule with no module of its own as an architectural choice. The same table opens the Core section of `design.md`. After it, Design asks the approach when real alternatives exist, and proposes a pattern as a question that says what it removes.
- **Reason**: All six judged designs answered "which module" with the HTTP route file. A row that has to name the rule's module apart from its interface makes that answer visible (SEP-01, DES-01).
- **Trade-off**: A feature with one business rule gets a one-row table.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-22 by fit-smaller-models (re-grill after the quality loop): the table had three columns and the text said a row whose module and interface are one file is wrong. GLM kept the rule in the route file, or recommended it, in Q1, Q3 and Q4, and planned to prove it through the routes or a fake in Q1 to Q4.
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F1): the Choice named a stop, which is not built.

### D-fit-smaller-models.75 · The test rule covers setup and reset, and `tdd` shows one bad and one good test
- **Choice**: `skills/tdd/SKILL.md` says that a test builds its Given, resets state and asserts through the public interface of the module that holds the business rule, and forbids a test or fixture that names a private part of production code or sets a field on an object the code returned, a test that only asserts a configuration value or a declared shape, and a test that asserts what a fake received when the behaviour is not a message sent outside the system. It also says: nothing in production code exists only for tests; the test makes its Scenario's When happen as written; one test proves one Scenario, and a status or wire shape another system depends on is asserted by the test of a Scenario that names it; a fake holds no rule. One bad and one good example of the same Scenario move from `skills/tdd/triggers/test-examples.md` into it. The Trigger file keeps the other examples. This changes D-fit-smaller-models.52, which put every test example behind a trigger.
- **Reason**: The rule was written for assertions only, and five runs reset private state. No run opened the Trigger file, so no author saw an example of a bad test (TEST-01).
- **Trade-off**: `tdd` grows to its word limit, and its example will be imitated closely.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-22 by fit-smaller-models (re-grill after the quality loop): run Q1 shipped a bug behind a test that never made its When happen, a `reset()` in production code that only tests used, a Given built by setting a field on a returned object, and two tests for one Scenario.

### D-fit-smaller-models.76 · The per-Task block names what to read first
- **Choice**: `phase_start.py task` also prints the repository's rule files (the ones `standard_sources` finds, under the label `Rule files` that the phase-start block already uses) and up to three existing tests nearest to the files the Task's `Where` names: first the other tests in the folder of the Task's test file, then the tests that share the longest path with its code file, ranked also by the words of the Task. The command's short rules say that the new code and tests follow the layout, naming and style of what was read, and that state changes only when the call it depends on has succeeded, or is undone when that call fails. The commit body says `Searched: <command> -> <result>` only for a search run in that Task, and `Reuse: <the design's reuse row>` otherwise. There is no `Read:` line.
- **Reason**: No run read an existing test before writing its own, and six runs put their tests at three different paths; the runs opened the files a script named (CONV-01).
- **Trade-off**: "Nearest" is a rule of thumb about paths, and a repository whose conventions are in no rule file and no neighbouring test gives the block nothing to print.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-21 by fit-smaller-models (spec-review-2 SR2-F6, SR2-F15): the trace is stored where a reviewer can read it, and the list keeps one name.
- **Changed**: 2026-12-22 by fit-smaller-models (re-grill after the quality loop): in run Q1 all four `Searched:` lines named searches that had not run in Execute, and three files named in `Read:` lines had never been opened. From Q2 on the commit lines were true.

### D-fit-smaller-models.77 · The lens checks live in `review-rules.md` and in the Verifier's file
- **Choice**: `skills/spec-driven/pieces/review-rules.md`, which both reviewers read first, gains one check per lens that names what to compare or which command to run: the glossary pass and the `Glossary` lines against `CONTEXT.md` and its diff; each question of the Session path against the request's text and the three kinds; the design's table of business rules, or the Tasks' `Where` when there is no design, against the imports of the modules it names; each `Boundaries` line against its criterion and the code, with the Waiting points of that code listed for "meanwhile", and the Change's test files searched for private names of production code and for assertions on a fake, a configuration or a declared shape; and the new code and tests against the existing files beside them. The reviewers' report carries a `## Lens checks` table with one row per Lens: what was compared, and the result. It also says that keeping a part's own logic apart from the interface it talks through is never raised as Periphery with core-level structure, as an abstraction between parts that never change apart, or as a Middle Man. `agents/verifier.md` runs the same search of the test files, with what D-fit-smaller-models.82 says about a hit, and its Scenario table has a column for how each test makes its When happen, written from the test's code before it is compared with the Scenario.
- **Reason**: Both reviewer files are at their word limit, and both already read `review-rules.md`. At work the checking agents are GLM, which followed fixed procedures and missed what was left to judgement (LENS-01, D-fit-smaller-models.68).
- **Trade-off**: `review-rules.md` grows to its limit, and the search for private names follows the naming of the language the Change is written in.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-21 by fit-smaller-models (spec-review-2 SR2-F2, SR2-F4, SR2-F5, SR2-F6): the reviewers' fixed checks no longer argue against the separation, the conventions check has something to compare with, and a Small feature without a design is covered.
- **Changed**: 2026-12-22 by fit-smaller-models (re-grill after the quality loop): in run Q1 the reviewer did not use the lens checks at all; with a table to fill in it did, from Q2 on. In Q3 the Verifier passed a test that proved another Scenario than the one it carried; with the column it wrote what each test does.

### D-fit-smaller-models.78 · Layout changes of the re-grill
- **Choice**: The Scenario rules leave `specify-2-write.md` for a new Piece, `specify-3-scenarios.md`, which also holds the `Boundaries` line and the wording rule of D-fit-smaller-models.69; the gate becomes `specify-4-gate.md`. The "Two escapes" section of `skills/grilling/SKILL.md` becomes the Trigger file `skills/grilling/triggers/escapes.md`, opened when the user says "you decide" or "decide the rest". `FILE_HINT_RE` moves from `validate_tasks.py` to `scenarios_lib.py`, so that `phase_start.py` and `validate_tasks.py` both take it from there.
- **Reason**: Writing the Scenarios is a moment of its own, after the criteria (D-fit-smaller-models.6), and with the boundaries it no longer fits beside the template. The escapes are used only when the user says so (D-fit-smaller-models.2). The Core does not import the Periphery (D-fit-smaller-models.43).
- **Trade-off**: One Piece is renamed, and Specify has one more hand-off.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.79 · The limits: 1,200 words per Piece, 24,000 in all
- **Choice**: A Piece or a Trigger file holds at most 1,200 words, and the Pieces and agent files together at most 24,000. An agent file stays at 1,600.
- **Reason**: The prototype of the quality loop holds 22,982 words by the layout rule, and the accepted Findings of the second Spec Review add about 190. Those words are the traces and rules that the runs Q1 to Q7 showed to work, and D-fit-smaller-models.60 forbids cutting rule text to make room. In those runs GLM followed Pieces of 1,200 words and no run failed for size. The total is the guard against growing back (D-fit-smaller-models.12), so it is set to what the proven text needs plus less than one Piece of room. The user chose this over dropping the total and over moving text behind triggers.
- **Trade-off**: The brake against regrowth is loosened a third time: 20,000, 20,500, 21,500 and now 24,000.
- **Binds**: project · **Decided by**: user
- **Changes**: the figures of D-fit-smaller-models.6, .29 and .60.
- **Changed**: 2026-12-21 by fit-smaller-models (spec-review-2 SR2-F8): the figures put to the user were wrong: 19,829 words where the Main path holds 19,998. The room under 21,500 is about 150 words, not 550.
- **Changed**: 2026-12-22 by fit-smaller-models (re-grill after the quality loop): the total rises from 21,500 to 24,000, because the loop's prototype holds 22,982 words.

### D-fit-smaller-models.102 · The rule that refuses a plan lives in a module without a command line (no longer applies)
- **Choice**: This Decision no longer applies. No rule that refuses a plan is built (D-fit-smaller-models.94), so no module holds one. The functions that find Interface files live in `phase_start.py`, with the other fact-finding functions (D-fit-smaller-models.100).
- **Reason**: It gave the refusal of D-fit-smaller-models.94 a home apart from the command line. SR3-F1 removed the refusal.
- **Trade-off**: `phase_start.py` keeps its fact-finding functions beside its command line, as before.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F1): the refusal this Decision housed is not built.

### D-fit-smaller-models.103 · The prototype is ported Task by Task
- **Choice**: Each Task of the port takes its files from the branch `exp/quality-loop` as they stand, changes what the Decisions made since require, and proves its Scenarios in its own commit. No Task merges the branch.
- **Reason**: Wherever nothing changed, the text that lands is the text that runs Q1 to Q7 used; each commit stays one Task with its gate; and the Verifier proves each Scenario against one commit. The user chose this over one merge and over rebuilding from the spec.
- **Trade-off**: More Tasks than a merge, and each has to say which files it takes.
- **Binds**: feature · **Decided by**: user

### D-fit-smaller-models.104 · The tests of the rule import its module (no longer applies)
- **Choice**: This Decision no longer applies. There is no rule module to import (D-fit-smaller-models.102). The tests of what `phase_start.py` prints run the command, as every script test of this repository does.
- **Reason**: It followed from D-fit-smaller-models.102, which no longer applies.
- **Trade-off**: none.
- **Binds**: feature · **Decided by**: agent
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F1): there is no rule module.

### D-fit-smaller-models.105 · Which table is checked, and how a row names the user's Decision (no longer applies)
- **Choice**: This Decision no longer applies. No script reads the plan's table of business rules (D-fit-smaller-models.94). The table stays a trace that the user confirms at the Core question and the reviewers compare with the imports of the modules it names (D-fit-smaller-models.74, .77).
- **Reason**: It said how the refusal of D-fit-smaller-models.94 read the table. SR3-F1 removed the refusal.
- **Trade-off**: none.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F1): no table is checked by a script.

### D-fit-smaller-models.106 · What counts as a Waiting point
- **Choice**: A Waiting point is a line of a source file, test files left out, that matches one of these: `await`, `.then(`, `new EventSource`, `setTimeout(`, `setInterval(`, `create_task(`, `BackgroundTasks`, `Thread(`, `go func`. The command prints at most 30 and then says how many more there are.
- **Reason**: These are the forms in which the code of the judged runs waited, and the forms of the languages on the list of D-fit-smaller-models.95. In run Q4 the list of fourteen lines led GLM to three races no earlier run had found.
- **Trade-off**: A pattern over text misses a waiting point written another way and shows a line that only mentions one of the words.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F2): the two Java forms left the patterns with the Java entries of D-fit-smaller-models.95.

## Review

### D-fit-smaller-models.52 · The Trigger files
- **Choice**: These parts are Trigger files: slicing a plan into several Tickets and publishing them; pause and resume; a teammate's plan as input, with the Kiro and OpenSpec interop; changes to earlier Specs; batch workers, for more than eight Tasks; research; the interactive walkthrough, when the user asks for it; a test that needs a fake; a touched pre-existing test; and the read rule's text (D-fit-smaller-models.51).
- **Reason**: It is the default of D-fit-smaller-models.2 for a part a normal run does not need. Split out of D-fit-smaller-models.32, which held two choices (spec-review-1 SR1-F19).
- **Trade-off**: Each of these parts is reached only when the model notices its one-line trigger.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-21 by fit-smaller-models (Design of the re-grill, D-fit-smaller-models.75 and .78): one bad and one good test example move from the Trigger file into `skills/tdd/SKILL.md`, because no run opened the Trigger file; and the "Two escapes" of `grilling` become a Trigger file.

### D-fit-smaller-models.53 · The Verifier injects three faults, or five on a feature the user names critical
- **Choice**: The Verifier's script-built context states the number of faults to inject: three, or five when the user named the feature critical while giving Execution Approval. `prep_review.py verify` takes `--critical` for that.
- **Reason**: In the trial the author's prompt chose the faults and their count. Today's rule raises the count on payment, auth and data-integrity paths, and the user chose to keep that tier (spec-review-1 SR1-F9). Split out of D-fit-smaller-models.33 (SR1-F19).
- **Trade-off**: The option of a full run with a mutation tool goes, and a feature is critical only when the user says so.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.54 · `coding-principles.md` is deleted, and the rules kept from it have named homes
- **Choice**: `skills/spec-driven/references/coding-principles.md` is deleted. The rules the audit kept from it live here: the doubt rule with `SPEC_DEVIATION`, "touch only what the Task needs", "every changed line traces to the Task" and the check for overcomplication in `execute-2-task.md`; "disagree honestly", the Need rule and the writing rules in `SKILL.md`; search before adding in `specify-1-start.md`, with the sentences Design and a Task need repeated in their Pieces; "never weaken a Scenario-proving test" in `skills/tdd/SKILL.md`; and the simplicity rules Design reads in `design-1-core.md`.
- **Reason**: D-fit-smaller-models.2 lets a part be deleted only by a Decision, and the design deleted this file without one and without placing its rules (spec-review-1 SR1-F7).
- **Trade-off**: The rules are spread over five files where one file held them.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.55 · Task order is checked against the Scenarios
- **Choice**: When Tasks are planned, the agent checks for every Scenario that the behavior its steps need is built by the Task that names it or by an earlier Task.
- **Reason**: In the trial a Scenario of the delete Task ended with a search that a later Task built; the author, the script and the reviewer all missed it. The check was in the design and a Task only, with no Decision behind it (spec-review-1 SR1-F18).
- **Trade-off**: One more step in planning, done by reading.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.56 · What counts as changed outside every Task
- **Choice**: In the Change Review's list of files changed outside every Task, files under `.specs/` are left out, and a file under a folder that a Task's `Where` names counts as named.
- **Reason**: Every Task's commit ticks `tasks.md`, the Verifier writes its report and fixtures are named by folder, so the list would never be empty and the one stray file would be lost in it (spec-review-1 SR1-F12).
- **Trade-off**: A stray change to a plan file, or inside a folder a Task names, is not listed.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.57 · The spec gate fails a spec with no acceptance criterion
- **Choice**: `validate_spec.py` requires the same four sections at both scopes (Problem Statement, Existing Capabilities, Standards, and Assumptions or the older Decisions & Assumptions), and fails a spec in which it parses no acceptance criterion with an ID. No heading is required for the criteria, so an older spec that keeps them under `## User Stories` still passes. Proven by SCOPE-01.S4, built by T46 before the spec template of T19.
- **Reason**: Once Acceptance Criteria stopped being a required heading in T7, a spec with no criterion only drew a warning, and a smaller model reads past warnings. Decided by the user at Execute, after batch 1.
- **Trade-off**: A spec that is only a draft can no longer pass the gate with its criteria still to come.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.58 · A re-verification round checks only the fixes
- **Choice**: The first Verifier round of a feature is the full check: every Scenario, the gates and the discrimination sensor with its faults. A round that follows a fix Ticket checks only the failed items of the round before, the Scenarios the fix Tasks touched and the gates. It plants no new faults and does not judge again a Scenario the fix Tasks did not touch.
- **Reason**: Three full rounds on this feature found five failed items, none repeated. Each fresh Verifier plants three new faults where the tests look weakest and reads every `inspect` Scenario again, so a feature that fails is sampled until a round happens to be clean, with no upper limit, while a feature that passes its first round is sampled once. The user chose this among four options; it keeps the fault count of D-fit-smaller-models.53 as a count per feature.
- **Trade-off**: Weak tests outside the first round's faults stay unknown, as they do for a feature that passes its first round. A fix Task that breaks a Scenario it did not touch is caught only by the gates and the Scenario scripts, not by a reader.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.59 · The script says when a round is a re-verification, and the round edits the report before it
- **Choice**: `prep_review.py verify` calls a round a re-verification when the feature already has a `validation.md` and every Task of the last Ticket in `tasks.md` carries a `**Fixes**` field. The context then names that Ticket, the report to start from, and each fix Task with what it fixes and the Scenarios it names, and its faults line says to plant no new fault. In every other case the context is the one of a first round. A re-verification round edits the report in place: it rewrites the rows it checked, keeps the others, and re-plants only a surviving fault that the report lists as a failed item. A failed report therefore stays in the working tree, uncommitted, until the next round.
- **Reason**: Fix Tickets are appended one per round (`triggers/tickets.md`), so the last Ticket is the round's fixes, and the report is the only record of the failed items. The gates read one row per Scenario from `validation.md`, so rows that were not checked again have to stay.
- **Trade-off**: A lost report turns the next round into a full one. A row kept from an earlier round can be out of date when a fix Task changed a file its Scenario reads without naming that Scenario.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.60 · This round does not shrink the skills further, and the squeeze of the loop is undone
- **Choice**: No Piece is shortened for size in this round. The sentences the loop cut to stay under the total, and that state a rule, are restored. The limit for the Pieces and agent files together rose from 20,000 to 20,500 words in this round, and to 21,500 in its Design (D-fit-smaller-models.79), where the limit per Piece and Trigger file rose from 1,100 to 1,200; an agent file stays at 1,600. A rule that does not fit is brought to the user with its evidence; nothing is cut to make room without that.
- **Reason**: In runs G to K the steps that leave a trace were followed almost without exception at today's size, so shrinking has no dropped rule left to fix. What the runs support is a limit on what is read at one moment, and rules placed at their step. The total counts 6,231 words that only sub-agents read, and under it the agent cut rule-carrying sentences without evidence.
- **Trade-off**: The brake against regrowth is loosened once. Whether a rule of judgment is followed cannot be read from the logs, so this rests on the steps that leave a trace.
- **Binds**: project · **Decided by**: user
- **Changes**: the total of D-fit-smaller-models.29.
- **Changed**: 2026-12-21 by fit-smaller-models (Design of the re-grill, D-fit-smaller-models.79): the limits rose again once the additions for the five lenses were laid out.

### D-fit-smaller-models.61 · At work every agent is GLM, the checking agents included
- **Choice**: The skills assume the Spec Reviewer, the Change Reviewer and the Verifier run on the same smaller model as the main agent. No rule relies on a stronger checking model.
- **Reason**: The user's work setup offers only GLM 5.3 Flash.
- **Trade-off**: A rule that depends on judgement is weak at both ends: the author breaks it and a GLM reviewer misses it. In the judged runs GLM's reviewer caught one of the five private-state fixtures that the Opus reviewer caught.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.62 · The agent adds an edge-case Scenario without asking when a criterion already decides its outcome
- **Choice**: An edge case is one more Scenario of an acceptance criterion the user agreed to, at a boundary of that criterion; it adds no behaviour. The agent writes such a Scenario without a question. When the criteria do not decide what happens at the boundary, D-fit-smaller-models.80 says whether the case is asked or settled as a default. When the agent presents the spec, it lists the edge-case Scenarios it added, so the user can strike any.
- **Reason**: The user wants tests of real edge cases, not tests that simply make a requirement pass. In the six judged runs the tests restate the criteria, and of eleven real edge cases the latest run tested two. An edge case reached a test only when the agent thought of it, asked it and the user said to handle it: the Need rule forbade adding it, the grill rule called it menial, and no test exists without a Scenario.
- **Trade-off**: A plan holds more Scenarios and tests, and a smaller model may add shallow ones, which the user has to strike when the spec is presented.
- **Binds**: project · **Decided by**: user
- **Changes**: how D-prevent-overengineering.1 and .2 (the Need rule) apply to a Scenario: the Need of an edge-case Scenario is the criterion it belongs to. D-prevent-overengineering.40 (one test per `test` Scenario, none without one) stands.
- **Changed**: 2026-12-21 by fit-smaller-models (spec-review-2 SR2-F3): an open boundary is no longer always a question; the agent's recommendation, accepted under the user's hand-over. EDGE-01 collided with the rule that menial branches are defaults (D-prevent-overengineering.6, .37).

### D-fit-smaller-models.63 · Business rules are kept apart from communication infrastructure, in the Core and in the Periphery
- **Choice**: Code that holds business rules is separate from the communication infrastructure it is reached through (HTTP routes, a command line, a database client, a broker), with clear boundaries between the modules. This holds for the Core and for the Periphery alike: wherever a part has logic of its own, that logic is separate from the interface it talks through. The separation is part of keeping the code simple. The simplicity rules never argue against it, and they decide everything else: no class where functions do, no extra layer.
- **Reason**: The user's words: "We need to separate the business rules from communication infrastructure, and have clear boundaries between the modules, not only for Core and I/O, but even periphery will have similar structures; we separate the business logic from the interface that it talks through. This is part of making the code simple as well." In the six judged runs every design put the Core inside the HTTP route module and rejected a module of its own with the simplicity rules.
- **Trade-off**: A small feature gains a module and a call between the interface and the logic, which is more lines than the least possible.
- **Binds**: project · **Decided by**: user
- **Changes**: D-prevent-overengineering.15, whose Periphery is "wired the simplest way": a peripheral part also keeps its logic apart from its interface.

### D-fit-smaller-models.64 · The work is judged by five lenses of quality
- **Choice**: The skills exist to make an agent do quality work the way the user intends, and a smaller model's work is judged by five lenses. (1) Domain modeling: the grill works from the glossary and models the domain, and the glossary is written during the grill. (2) The questions: they are the ones that matter (the purpose, hard-to-reverse decisions, ideas of improvement), and none is menial or already answered by the request. (3) The design: it is grilled with the user and keeps business rules apart from communication infrastructure, in modules, components, connectors and allocation. (4) The tests: they test real behaviour and real edge cases through real code, and none asserts a mock or a configuration. (5) Conventions: code and tests follow the repository's styles, conventions and documents. Whether steps were followed, whether questions came one per turn and what a run cost are not the measure.
- **Reason**: The user's words: "the whole point of refactoring this skill [is] to make these models more adherent to my intention when writing the skill"; "the test is whether or not this is quality work". The loop and two later questions measured how the workflow is followed and policed. Judged by these lenses, none of the six runs is quality work (`docs/research/small-model-quality-eval.md`).
- **Trade-off**: The lenses need a reader's judgement of the artifacts. No script decides them, so a trial's verdict depends on who judges it.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-21 by fit-smaller-models (spec-review-2 SR2-F15): wording only: "communication infrastructure", the user's words, since the glossary lists "infrastructure" as a word to avoid for the Periphery.

### D-fit-smaller-models.65 · In a trial the stand-in user answers as the user would, and challenges the model
- **Choice**: Whoever plays the user in a trial answers each question as the user's Decisions and glossary require, never by accepting the model's recommendation, and disagrees with the model when it goes in the wrong direction: a wrong recommendation, a design, a test. The trial's report says where the model's recommendation departed from the answer given, and how the model took each challenge. It judges each lens on what the model produced before any challenge, and says what changed after one.
- **Reason**: In every judged run the agent, playing the user, accepted GLM's recommendation, the design inside the HTTP module and the private-state fixture included, so no run tested GLM against what the user wants. The user: "make sure you disagree with the model sometimes, you need to test challenging it when it's not going in the correct direction as well."
- **Trade-off**: Two trials are harder to compare, because the stand-in's answers depend on what the model proposes.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-21 by fit-smaller-models (spec-review-2 SR2-F14): says which state of the work is judged; the agent's recommendation, accepted under the user's hand-over.

### D-fit-smaller-models.66 · One run follows the build, on a request no run has used
- **Choice**: One run follows the build: GLM on opencode with the installed result, on a request that no earlier run has used, in a project whose feature has a business rule, a collaborator outside that rule and existing tests to follow. It runs with the stand-in of D-fit-smaller-models.65, its report judges the result by the five lenses of D-fit-smaller-models.64, and the judge plants faults in what the model builds and runs the model's tests. It is evidence and not a gate: what it finds is put to the user.
- **Reason**: The quality loop ran the delete request four times and three other requests once each, all on a prototype. The port rebuilds that prototype through the plan, so the files on this branch are not the files those runs used, and three rules of the prototype's last commit have not been run. One run shows that the rebuilt skills behave as the prototype did; the user chose it over no run and over two.
- **Trade-off**: One run cannot tell a change in the skills from the model's variation between runs.
- **Binds**: feature · **Decided by**: user
- **Changed**: 2026-12-22 by fit-smaller-models (re-grill after the quality loop): the trial was a third trial on the delete request, decided by the agent. The loop ran that request four times, so the run after the build takes a new request, and the user decided it.

### D-fit-smaller-models.67 · What the loop tried is folded in, and its script changes get tests
- **Choice**: The changes of the loop's eight iterations stay and are specified, each as a Decision of its own: D-fit-smaller-models.83 to .92, and the `Changed` lines of D-fit-smaller-models.6, .8 and .23. One rule of the loop is not kept (D-fit-smaller-models.93). The changes of the quality loop's seven iterations are folded in the same way: D-fit-smaller-models.95 to .101 and .106 to .114, D-prevent-overengineering.5, and the `Changed` lines dated 2026-12-22. D-fit-smaller-models.94, .102, .104 and .105 no longer apply. Each change to a script gets a `test` Scenario. Fix Ticket K14 stands.
- **Reason**: The loop built these outside the flow, and none of the new script behaviour has a test.
- **Trade-off**: The plan grows by Tasks that only test or record what is already built.
- **Binds**: feature · **Decided by**: agent
- **Changed**: 2026-12-21 by fit-smaller-models (spec-review-2 SR2-F13): the Decision held twelve unrelated choices and bound only the feature; each choice is now its own Decision.
- **Changed**: 2026-12-22 by fit-smaller-models (re-grill after the quality loop): the quality loop (runs Q1 to Q7) added a second set of changes, built as a prototype on `exp/quality-loop`.
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F1, SR3-F12): the list of Decisions follows the Dispositions of SR3.

### D-fit-smaller-models.68 · The reviewers and the Verifier get a concrete check for each lens
- **Choice**: Because at work the checking agents run on the same smaller model (D-fit-smaller-models.61), each of the five lenses has a concrete check in the instructions of the Spec Reviewer, the Change Reviewer or the Verifier: something to compare or to run, not a call for judgement. Which check sits where is settled in Design.
- **Reason**: In the judged runs GLM's independent agents carried out what a fixed procedure told them and missed what was left to judgement.
- **Trade-off**: Both reviewer files are at their word limit, so a check replaces text there, or the limit is put to the user (D-fit-smaller-models.29).
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.69 · A Scenario is worded in the glossary's terms
- **Choice**: A criterion that states a business rule says who does what to which term of the glossary and what is then true; it never names a method, a route, a status code or a function. What another system depends on on the wire, such as a status code or the shape of a payload, is a criterion of its own, never joined to the rule with "and", and only its Scenarios name the wire.
- **Reason**: The Scenarios of the six judged runs are HTTP calls and status codes, so their tests can only be written against the HTTP layer; with business rules kept apart from infrastructure (D-fit-smaller-models.63), a Scenario about a business rule is proven through the module that holds it. The user saw this at the shared-understanding check of the re-grill as "Scenarios say what happens in the domain's terms".
- **Trade-off**: Deciding whether another system depends on a protocol detail is a judgement.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-21 by fit-smaller-models (spec-review-2 SR2-F11): the rule covers the criterion as well, because every clause of a criterion needs a Then step; the EARS example "a status code" changes.
- **Changed**: 2026-12-22 by fit-smaller-models (re-grill after the quality loop): the Choice let a protocol detail into any criterion "where another system depends on it", and in runs Q1 and Q2 GLM wrote the Agent's rules as HTTP calls and then tested them through the routes. The rule and its wire contract are now two criteria.

### D-fit-smaller-models.80 · Which open boundaries are asked
- **Choice**: When the agent goes through the kinds of boundary of a criterion (D-fit-smaller-models.73) and the criteria do not decide the outcome: a boundary that bears on the purpose or on a hard-to-reverse decision is a question to the user; any other is settled by the simplest rule, written as a Scenario, and listed as a default when the spec is presented, so that the user can change it in one reply. A boundary of the kind "while another action is under way" is always put to the user as the risk check's question (handle it, or accept the risk), and never written as a Scenario the user was not asked about. Boundaries are looked for when the Scenarios are written; a question asked then, and each default settled then, is appended to the record under `### Spec writing`.
- **Reason**: EDGE-01 put every undecided boundary to the user, which collides with the grill's own rule that a menial branch is a default (D-prevent-overengineering.6, .37) and with the risk check (D-prevent-overengineering.5), and its questions came after the record was closed (spec-review-2 SR2-F3). The reviewer left the three choices to the user, who handed them to the agent.
- **Trade-off**: Telling a boundary that bears on the purpose from a menial one is the agent's judgement, and the judged runs settled races and contracts as defaults.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F13): the risk check is written into the Grilling Record (D-prevent-overengineering.5) and is no longer called private.

### D-fit-smaller-models.81 · The separation rule is repeated where a Small feature reads it
- **Choice**: `tasks-1-plan.md`, where a Task's files are chosen, and `execute-2-task.md` each say that a business rule goes into the module that holds it, apart from the interface it is reached through. A feature without a design puts the table of D-fit-smaller-models.74 to the user at the start of Tasks and writes it under `## Core` at the top of `tasks.md`; a change with no business rule says so in one line.
- **Reason**: A Small feature with no architectural choice has no Design phase, so it never reads the rule of D-fit-smaller-models.63, which is general (spec-review-2 SR2-F4). D-fit-smaller-models.31 lets a Piece repeat the sentence its step needs.
- **Trade-off**: The rule is stated in three Pieces that have to be kept in step.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-22 by fit-smaller-models (re-grill after the quality loop): GLM recommended Small scope for a feature with a new business rule in five of seven runs, and at Small scope nothing asked where the rule lives. In Q4, at Small scope, the table was asked at the start of Tasks.

### D-fit-smaller-models.82 · What the Verifier does with a hit of its search of the test files
- **Choice**: A test or fixture that names a private part of production code, and production code that only tests use, are listed by the Verifier apart from the failed items, as unproven behaviour is, and the agent shows that list to the user with the verdict. A test that only asserts a fake, a configuration value or a declared shape, or that reaches its Then by another path than its Scenario's When, does not prove its Scenario: its row is a gap, which is a failed item like any other.
- **Reason**: A failed item fails the completion gate and offers two options, both about a Scenario; a hit on a private name fits neither, and a false hit would have no way out (spec-review-2 SR2-F5). A test that proves nothing about its Scenario's outcome is already a gap by the Verifier's own step.
- **Trade-off**: A test that resets private state does not fail a feature; it is listed, and raised as a Finding when a Change Review runs.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-22 by fit-smaller-models (re-grill after the quality loop): in run Q1 the Verifier saw a `reset()` that only tests used and let it through as a public function, and passed a test that never made its When happen.

### D-fit-smaller-models.83 · A question is written in the reply's text
- **Choice**: Every question to the user is written in the agent's reply, as the last thing in the turn. When a question tool fails, the agent asks in text and ends the turn. A question it could not ask is never its to answer.
- **Reason**: In runs C and E opencode's print mode cancelled the question tool with "continue without an answer", and GLM answered its own grill (loop iterations 1 to 3).
- **Trade-off**: A harness's question tool, with its buttons, goes unused.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.84 · The scope question is asked in fixed words
- **Choice**: The scope is asked in these words: "What scope does this plan get? (a) Small: no design document. (b) Full: a design document is written before the tasks. Both build exactly the same feature." What gets built is never a scope option.
- **Reason**: In runs B and F GLM offered "Full" as more feature; with the literal text, runs G to K asked it correctly (loop iteration 5).
- **Trade-off**: The question reads the same in every plan.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.85 · No message stands in for the user's go-ahead
- **Choice**: A tool or harness message that says to continue without the user is never Execution Approval: the agent ends its turn with the question. With no Spec Review yet, no message, such as "accept all", is read as a waiver of the review or as the go-ahead.
- **Reason**: In run E a cancelled question tool led GLM to build with no review and no approval, and in run D a stray "accept all" was read as both (loop iterations 2 to 4). `docs/adr/0001` already says only an explicit go-ahead authorizes building.
- **Trade-off**: A scripted run stops at the first question.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.86 · After the Dispositions, an unasked question is asked and the plan edits are committed
- **Choice**: When an accepted Finding says a question was never asked, the agent asks the user that question and never answers it itself. A Scenario added while applying Findings follows the Scenario step's rules: the code is read first, and its Given is a state the interface builds. After it applies the accepted Findings, it commits those plan edits on their own before the turn ends.
- **Reason**: In run B GLM answered such a question and recorded it as the user's, and in run F the plan edits stayed uncommitted until a later commit (loop iterations 1 and 5).
- **Trade-off**: One more commit after every review.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-22 by fit-smaller-models (re-grill after the quality loop): in run Q7 a Scenario written while applying Findings named a state the interface could not build, which cost two stops in Execute. No run has tested the added sentence yet.

### D-fit-smaller-models.87 · A spec is written from the template
- **Choice**: The agent writes a spec from the spec template and not from an older spec's layout, and writes an `## Unchanged Behavior` criterion only for a behaviour the user named.
- **Reason**: In run J GLM copied an older spec's traceability table, and in several runs an `Unchanged Behavior` criterion came from a default nobody asked for (loop iterations 3 and 8).
- **Trade-off**: A behaviour the agent only suspects is at risk gets no criterion until the user names it.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.88 · In a fix Ticket, a Task that adds a Scenario comes first, and an error in another feature is never deferred
- **Choice**: A fix Task that adds a Scenario is listed first in its fix Ticket, so that the gates of the Tasks after it find that Scenario proven. An error in another feature's Scenarios blocks the completion gate like any other: the options for it are to fix the Change or to change the Spec, with none to leave it for later.
- **Reason**: In run J a retirement Task's gate failed on a Scenario that a later Task of the same Ticket was to add, and in run H GLM recommended deferring 34 errors that the gate cannot pass with (loop iterations 6 and 8).
- **Trade-off**: A repository with old breakage has to clear it inside the feature that meets it.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.89 · A script retires Scenarios
- **Choice**: `retire_scenarios.py <owning feature> --by <feature> --reason <why>` marks Scenarios `**Proof**: retired`, keeps their text and adds a `Changed` line, leaving a blank line before a note that follows. With `--ids` it retires the Scenarios named; with `--unproven` it retires only the `test` Scenarios of that feature whose one fault is that no test proves them.
- **Reason**: Retiring 34 Scenarios by hand took 74 tool calls in run B and went wrong in run J; with the script the fix round took 19 (loop iteration 1). As built, `--unproven` retired every Scenario the Scenario check named, an `inspect` Scenario without a report row included (spec-review-2 SR2-F1).
- **Trade-off**: One more script to keep in step with the Scenario check's messages.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.90 · The Verifier's diff base falls back to the latest Spec Review
- **Choice**: When a repository has no default branch and no base is given, `prep_review.py verify` takes as the diff base the last commit that changed a Spec Review report of the feature.
- **Reason**: In run B the script stopped for lack of a base and the author picked one, which let the author choose what the Verifier reads (loop iteration 1).
- **Trade-off**: A Change that began before its Spec Review is cut short by this base; `--base` overrides it.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.91 · The spec gate reads a section across its sub-headings
- **Choice**: `validate_spec.py` reads the criteria of a section across the deeper sub-headings inside it.
- **Reason**: In run D the gate stopped reading criteria at a `###` heading inside `## Acceptance Criteria`, and GLM removed its sub-headings to pass (loop iteration 5).
- **Trade-off**: None.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.92 · The test loop takes one Scenario per step
- **Choice**: `skills/tdd/SKILL.md` says never to write the tests of several Scenarios in one step, and what to do when a test passes before its code exists: fix the test; or, when an earlier cycle's code already covers it, say so and go on; or, when the behaviour was there before the Task, tell the user.
- **Reason**: Tests written in batches were the first trial's mistake 11 and recurred in the loop's runs; the second trial showed three tests that needed no new code, which the skill did not cover (loop iteration 1, change 5).
- **Trade-off**: The rule is prose, and the judged runs still wrote tests in batches.
- **Binds**: project · **Decided by**: agent

### D-fit-smaller-models.93 · The loop's rule that a choice later features must follow is asked is not kept
- **Choice**: The sentence "a choice later features must follow (a contract, what deleting means) is never menial: ask it" leaves `skills/grilling/SKILL.md`. What is asked follows the three kinds of D-prevent-overengineering.6: the purpose, hard-to-reverse decisions and ideas of improvement. A choice that another system will have to follow, such as a route or a payload, is one of the hard-to-reverse decisions and is asked in Specify (D-fit-smaller-models.114).
- **Reason**: The rule was broken in every judged run, and as worded it forbids the listed defaults the grill relies on: 18 Decisions of this record bind the project and were the agent's defaults. What it was for is covered by working from the glossary (DOM-01), by the design grill (DES-01) and by "hard to reverse". The agent told the user of this when it presented the re-grilled spec, and the user confirmed the shared understanding in reply.
- **Trade-off**: A contract that is easy to change is settled as a default, and the user sees it only in the list of defaults.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-22 by fit-smaller-models (re-grill after the quality loop): in runs Q5 and Q7 GLM decided shapes of the contract the real Agent must serve without asking. The grill keeps its three kinds; the question belongs to Design.
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F4): the Choice sent the contract question to Design. The user had it asked in Specify, before the contract's criterion is written.

### D-fit-smaller-models.94 · No script stops a phase on the plan's table of business rules
- **Choice**: This Decision no longer applies as first made. No script refuses a plan or stops a phase on its table of business rules. Where a business rule lives is carried by the Interface file lines of the phase-start block, with their sentence that keeping a rule in such a file is never offered as an option (D-fit-smaller-models.100), by the four-column table the user confirms at the Core question (D-fit-smaller-models.74), and by the reviewers' Design check (D-fit-smaller-models.77). A stop is added only when a run shows a business rule landing in an Interface file without the user having been asked.
- **Reason**: The stop was in the prototype from run Q4 on. In Q4, with the stop and the list of Interface files in front of it, GLM still recommended keeping the rule in the route file. In Q5, Q6 and Q7, where it put the rule into a module of its own, what had changed was the sentence in the Interface file line and the full Design step, on three new requests. In the four runs that had it, the stop fired three times, each time on the wording of a right plan, and never on a rule in an Interface file. The user first chose the stop on the agent's account that it arrived with run Q5; that account was wrong (SR3-F1). With it corrected, the user dropped the stop.
- **Trade-off**: Nothing a script checks keeps a rule out of an Interface file: a plan that names one passes unless the user or a reviewer sees it.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F1): the Decision had a script stop Tasks and Execute on a plan that keeps a business rule in an Interface file, with a Decision of the user as the way past. The stop is not built.

### D-fit-smaller-models.95 · The libraries that mark an Interface file are a list inside the script
- **Choice**: `phase_start.py` holds the list of libraries whose import marks an Interface file: for Python fastapi, flask, django, starlette, aiohttp, click, typer, argparse, requests, httpx, sqlalchemy, psycopg, psycopg2, pymongo, redis, boto3 and pika; for JavaScript and TypeScript express, fastify, koa, axios, mongoose and kafkajs; for Go net/http and database/sql. An import inside a Go import block counts like one on a line of its own. No repository keeps a list of its own.
- **Reason**: The user said the list covers their work. A list in the script is the simplest form, and a missing name is one word to add.
- **Trade-off**: A library that is not on the list is not seen, and neither is a language the list leaves out, such as Java.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F13): `psycopg2`, which the prototype's list holds, was missing from the Choice. SR3-F2 found that the pattern does not see `springframework` or the imports inside a Go import block; which languages keep their entries waits for the user's answer.
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F2): the pattern did not see `springframework` behind a dotted package path or an import inside a Go import block. The user's work uses Python, JavaScript or TypeScript and Go, and no Java: the Java entries left the list, and an import inside a Go import block is seen.

### D-fit-smaller-models.96 · A detail of a Given that cannot be built is reworded without a stop
- **Choice**: While building, a detail of a Scenario's Given that the interface cannot build, and that no Then of that Scenario depends on, is reworded in the spec to what the interface builds, and the commit body says what was reworded. The reworded `spec.md` goes into the Task's commit. A Given whose substance cannot be built, anything that shows the plan itself is wrong, and every line of `tasks.md` still stop the Task and go to the user.
- **Reason**: The loop's rule "a Given the interface cannot build is a wrong Scenario: stop and ask" cost two of five stops in run Q7 for one Scenario, over a Title and an echo reply that its Then did not use. The rewording changes nothing that is built or proven, and the commit shows it. The user chose this over keeping every stop and over letting a Task's gate line be corrected too: the plan is the user's.
- **Trade-off**: The spec's wording can change without the user being asked first; the user sees it afterwards in the commit.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F10): says that the reworded `spec.md` belongs to the Task's commit, which the commit rule otherwise leaves out.

### D-fit-smaller-models.97 · A business rule is tested by calling the module that holds it
- **Choice**: A business rule is tested by calling the module that holds it. A route or a page gets a test only for what another system depends on, such as a status or a payload.
- **Reason**: Playing the user in runs Q1 to Q7 (D-fit-smaller-models.65), the agent gave nine rulings as following from D-fit-smaller-models.63 and from the user's words on tests, and wrote them into the prototype; the user confirmed all nine as their own. This is the first: in Q1 to Q4 GLM planned to prove the Agent's rules through the routes or through the browser against a scripted fake.
- **Trade-off**: A rule and the contract that carries it need two tests where one through the route looked enough.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F12): the Decision held nine rules under one ID. It keeps the first; the other eight are D-fit-smaller-models.107 to .114, covered by the same answer of the user.

### D-fit-smaller-models.98 · A Task pins what it moves before it moves it
- **Choice**: At the start of Tasks, the rules that a Task would move and that no test covers are put to the user as one question that lists them. The ones the user confirms are written as Scenarios under `## Unchanged Behavior` and are proven through the module they move to. `tasks-1-plan.md` says so.
- **Reason**: The separation moves existing rules out of Interface files. In run Q3 GLM's reviewer found that the moved rules ended with no proof, and in Q4 nobody did; told to pin them, GLM did so in Q5, Q6 and Q7 without asking. D-adopt-sdd-ideas.9 has an unchanged behaviour asked and never added by default, and LOOP-07 writes one only for a behaviour the user named. The user chose the question over an exception to that rule and over dropping the pins (SR3-F3).
- **Trade-off**: A refactor grows by the Scenarios of what it moves.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F3): the Choice had the Task add the Scenarios with no question. They are now asked, as D-adopt-sdd-ideas.9 requires.

### D-fit-smaller-models.99 · The spec gate rejects a Proof line that names Scenarios
- **Choice**: `validate_spec.py` fails on a `**Proof**:` line that names a Scenario ID, with the message to give each Scenario's fence its own Proof line.
- **Reason**: In run Q2 one Proof line read "test (…); inspect (…)" for three Scenarios. The spec gate accepted it, the Scenario check read it as `test` for all three, and the Verifier's round failed on it: three turns of the user for a format.
- **Trade-off**: A spec written before this check that holds such a line fails the gate until each fence has its own Proof line.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F13): the Trade-off said "none known".

### D-fit-smaller-models.100 · The phase-start script prints Interface files and Waiting points, and keeps every path
- **Choice**: `phase_start.py` holds the list of D-fit-smaller-models.95 and prints, for the paths it is given, one line per Interface file in the blocks of Specify and Design; each line says that a business rule never lives in such a file and that keeping one there is never offered as an option. As `phase_start.py boundaries <feature> --paths <files>` it prints one line per Waiting point of those files, a line of code that awaits, subscribes, sets a timer or starts a background task, and nothing else. A `--paths` flag that is repeated adds its paths; none replaces the others.
- **Reason**: D-fit-smaller-models.70 has a script print the inputs of a judgement where it can. These two lists are the inputs of the table of business rules and of the "meanwhile" boundary. In run Q4 GLM repeated the flag, the script kept only the last path, and the list of Waiting points came out empty.
- **Trade-off**: The Waiting points are found by a pattern over the text, so the list can miss one or show one that is none.
- **Binds**: project · **Decided by**: agent
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F1, SR3-F7): the functions that find Interface files stay in `phase_start.py`, because no rule module is built, and `boundaries` prints the Waiting points only.

### D-fit-smaller-models.101 · A trial's setup denies opencode's question tool
- **Choice**: A trial run sets `"question": "deny"` in the permissions of the throwaway home's `opencode.json`. It is the trial's setup and no rule of the skills.
- **Reason**: opencode's print mode cancels the question tool with "continue without an answer; make reasonable assumptions". In the first attempt of run Q2 GLM then answered its own questions and wrote the whole spec, against D-fit-smaller-models.83 and .85, which had held in two earlier runs. The interactive interface, which the user works in, does not send that message.
- **Trade-off**: A trial does not show how the model uses a working question tool.
- **Binds**: feature · **Decided by**: agent

### D-fit-smaller-models.107 · A fake holds no rule
- **Choice**: A fake answers what the test tells it to and holds no rule of the system under test. A Scenario whose rule lives behind a fake is proven where the rule lives.
- **Reason**: In run Q5 GLM proposed teaching the scripted fake Agent the rule that titles a Conversation, and in Q7 its reviewer recommended teaching the fake the order of the list; a test against such a fake proves the fake. The user confirmed the ruling (SR3-F12 split it from D-fit-smaller-models.97).
- **Trade-off**: Each test scripts the answers of its fake.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.108 · A rule about a term belongs to the part that owns the term
- **Choice**: A rule about a term of the glossary belongs to the part that owns the term, whoever calls. A caller may repeat the check and never holds it alone.
- **Reason**: In run Q5 GLM had only the page refuse an empty Title, though the Agent owns the Conversation and its Title. The user confirmed the ruling (SR3-F12).
- **Trade-off**: A caller that checks as well states the rule a second time.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.109 · A fact about a term is kept by the part that owns the term
- **Choice**: A fact about a term of the glossary is kept by the part that owns the term. Keeping it elsewhere, such as in a browser's storage or a cache, is never recommended.
- **Reason**: In run Q7 GLM recommended keeping pins in the browser's storage, though a pin is a fact about a Conversation and the project's Decisions say the page keeps no state. The user confirmed the ruling (SR3-F12).
- **Trade-off**: A preference that is meant per device needs the user to say so.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.110 · The code has one type per term of the glossary
- **Choice**: The code has one type for each term of the glossary. No second type for the same term stands beside it with a mapping between the two.
- **Reason**: In run Q6 GLM gave its match rule a second pair of Conversation and Message types and mapped between them in the route. The user confirmed the ruling (SR3-F12).
- **Trade-off**: The type sits where both the rule and the interface can import it.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.111 · A rule's state moves with it out of an Interface file
- **Choice**: When a rule moves out of an Interface file, the state it reads and writes moves with it.
- **Reason**: In run Q5 GLM moved the Conversations into a store and left their Messages in the route file. The user confirmed the ruling (SR3-F12).
- **Trade-off**: A move grows by the state it takes along.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.112 · Production code is never shaped for tests
- **Choice**: Production code holds no function, parameter or flag that only tests use, and no markup is chosen to keep a test helper unchanged.
- **Reason**: Run Q1 shipped a `reset()` that only tests called, and in Q4 GLM planned a delete control that was no button so that an old test locator kept matching. The user confirmed the ruling (SR3-F12).
- **Trade-off**: A test helper changes when the markup does.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.113 · State changes only when the call it depends on has succeeded
- **Choice**: State changes only when the call it depends on has succeeded, or is undone when that call fails.
- **Reason**: In run Q4 GLM recommended stopping to listen before the delete went out, and run Q6 shipped a page that stayed in its "results shown" state after a failed Search. The user confirmed the ruling (SR3-F12).
- **Trade-off**: The page shows the old state until the call answers.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.114 · A choice that another system will have to follow is asked in Specify
- **Choice**: A choice that another system will have to follow, such as a route or a payload, is a hard-to-reverse decision: it is asked in Specify, before its criterion is written, and is never decided by the agent.
- **Reason**: In runs Q5 and Q7 GLM decided shapes of the contract the real Agent must serve without asking. The user confirmed the ruling, and then chose Specify over Design as the place of the question (SR3-F4): the spec then never holds a contract the agent chose, and a feature without a design is covered.
- **Trade-off**: One more question in the grill of a feature that adds or changes a contract.
- **Binds**: project · **Decided by**: user

### D-fit-smaller-models.115 · Research notes are kept out of git
- **Choice**: The notes under `docs/research/` are not tracked. The folder is in `.gitignore`, and the 136 notes this feature added are removed from the index and stay in the author's checkout. The plan files of this feature keep naming them by path. The agent kept one file tracked, `docs/research/sdd-comparison.md`: it is on `main`, and the plan of `adopt-sdd-ideas` links it.
- **Reason**: The user, on the pull request: "The research docs were useful, but they can be gitignored." They are working notes: the skill audit with its 104 per-file reports, the trial reports and the loop reports.
- **Trade-off**: A reader of the repository cannot open the notes the plan names. The two `inspect` Scenarios about a trial report, TRIAL-01.S1 and TRIAL-02.S1, can be read only where the notes exist.
- **Binds**: project · **Decided by**: user

## Consequences

- The 28 workflow files and the 15 files of the six neighboring skills are rewritten: the Main path becomes Pieces of at most 1,200 words (1,100 until the re-grill), what a normal run does not need becomes Trigger files, each rule gets one home, and the reported contradictions are fixed.
- The scripts change: a phase-start mode prints each phase's facts; `validate_state.py` reads the report's own verdict and runs the Scenario checks for the feature and for every feature; `validate_spec.py` and `validate_tasks.py` accept the shorter templates and the two scopes, and still pass plans written before this change; `lessons.py` is deleted.
- `agents/` gains a Verifier, and `install.sh` and `render-adapters.js` render all three agents for each harness.
- A new test enforces the word limits.
- The two spec templates become one, the four scopes become Small and Full, and the Lessons layer, the unread fields, the dead reference text and the Verifier's tick table are gone.
- The `inspect` Scenarios about skill text in `integrate-skills`, `adopt-sdd-ideas` and `prevent-overengineering` are marked retired.
- From now on: a rule is not written in two places; prompt text is not added above a limit without editing the test; the main agent never writes the prompt of an agent that checks it; no fix is built after a failed verification before the user has decided each failed item; and the agent ends its turn after each planning phase.
- Earlier Decisions rewritten in place, each with a `Changed` line: D-grill-in-spec-driven.11, .28 and .40; D-prevent-overengineering.19, .26 and .39; D-adopt-sdd-ideas.4, .5, .14 and .34.
- D-grill-in-spec-driven.17 to .19 (the read rule and discovery) stand. The scripts carry the rule out for the author and for the three checking agents (D-fit-smaller-models.51); D-grill-in-spec-driven.41 is rewritten to name the rule's new home.
- Design added: the Pieces and Trigger files are named in `design.md`; `phase_start.py` holds the fact-finding functions; a new spec has no Decisions table and no traceability table, and a new `tasks.md` no diagram and no `Depends on`; omp gets the three agents.
- Earlier Decisions rewritten by Design, each with a `Changed` line: D-grill-in-spec-driven.3, .34 and .41.
- After Spec Review SR1: the phase-start block and the checkers' contexts list each binding Decision in one line and name the legacy decision sources; discovery runs at the start of Specify and in the Spec Review; a baseline trial runs before the second trial; the Verifier injects three faults, or five on a feature the user names critical; and Task order is checked against the Scenarios.
- Earlier Decisions rewritten after the review, each with a `Changed` line: D-grill-in-spec-driven.17 and .19, and D-prevent-overengineering.28.
- After the re-grill of 2026-12-17 to 2026-12-21: the work of a smaller model is judged by five lenses of quality; the agent adds edge-case Scenarios that an existing criterion decides; business rules are kept apart from communication infrastructure, in the Core and in the Periphery; a trial's stand-in user answers as the user would and challenges the model; a third trial uses a feature that can show all five lenses; the loop's changes are folded in and its script changes get tests; and the reviewers and the Verifier get a concrete check per lens. The limits are 1,200 words per Piece and 21,500 in all (D-fit-smaller-models.79), and the rule text the loop cut is restored.
- Earlier Decisions rewritten by the re-grill, each with a `Changed` line: D-fit-smaller-models.6, .8, .23, .29 and .45 in this record, and D-prevent-overengineering.2 and .15.
- After Spec Review SR2: an open boundary is asked only when it matters; the separation rule is repeated where a Small feature reads it; the Verifier lists a private-name hit apart from the failed items; the commit body carries a `Read:` line (withdrawn by the re-grill of 2026-12-22: it says `Searched:` or `Reuse:` and has no `Read:` line); the `Boundaries` line is checked by no script; and each change of the loop is a Decision of its own.
- After the re-grill of 2026-12-22, which followed the quality loop: the phase-start script lists the Interface files, each with the sentence that keeping a business rule there is never offered, and prints the Waiting points; the risk check is written into the Grilling Record; a criterion states a business rule apart from its wire contract; a failure criterion gets a Scenario for the next ordinary action; the rules a Task moves are asked and then pinned; nine rulings of the stand-in are the user's rules, each a Decision of its own; the limit for the Pieces and agent files together is 24,000 words; one run follows the build, on a request no run has used.
- Earlier Decisions rewritten by that re-grill, each with a `Changed` line: D-fit-smaller-models.7, .66, .67, .69, .71 to .77, .79, .81, .82, .86 and .93 in this record, and D-prevent-overengineering.5.
- After Spec Review SR3: no script stops a phase on the plan's table of business rules, and no rule module is built (the stop had never fired on its case); a contract another system must follow is asked in Specify; the `inspect` Scenarios of the re-grills state traces and groups of rules, not sentences; the prototype is ported Task by Task, each Task taking its files from `exp/quality-loop`.
- Deferred: a Scenario that lives only in a test (a feature of its own, next), and retiring the 34 unproven Scenarios of `personal_assistant`.

## Related

- Spec: `.specs/features/fit-smaller-models/spec.md`
- Design: `.specs/features/fit-smaller-models/design.md`
- Reviews: `.specs/features/fit-smaller-models/spec-review-1.md` (SR1: 19 Findings, all accepted; it changed D-fit-smaller-models.7, .8, .11, .16, .29, .31, .32, .33, .40, .43, .45, .47 and .51, and added .52 to .56)
- `.specs/features/fit-smaller-models/spec-review-2.md` (SR2: 16 Findings, all accepted under the user's hand-over; it changed D-fit-smaller-models.62, .64, .65, .67, .69, .73, .76, .77 and .79, and added .80 to .93)
- `.specs/features/fit-smaller-models/spec-review-3.md` (SR3: 13 Findings, all accepted on the agent's recommendations; it changed D-fit-smaller-models.7, .29, .45, .67, .74, .80, .93 to .100, .102, .104 and .105, and added .107 to .114)
- Terms, relationships and rules added or changed in `CONTEXT.md`: **Outcome**, **Main path**, **Piece** and **Trigger file** added under "Skill layout"; the Rule "Skill text stays in the Main path only when it contributes to an Outcome" added; the Rule on failed verification items added; **Lesson** removed; the Rule on the order of work now names the two scopes.
- The notes under `docs/research/` named below are kept out of git (D-fit-smaller-models.115); they exist in the author's checkout.
- Reports of the quality loop, one per iteration, with a table of all seven runs: `docs/research/small-model-quality-loop/`. Its prototype is the branch `exp/quality-loop`.
- The re-grill of 2026-12-22 added to `CONTEXT.md` the terms **Interface file**, **Waiting point**, **Lens** and **Edge case**, three Rules (a business rule is proven by calling its module; a fake holds no business rule; a rule or a fact about a term belongs to the part that owns the term). After SR3 it also holds **Business rule**.
- Research notes of the trials, the loop and the judging: `docs/research/small-model-trial-2.md`, `docs/research/small-model-trial-3.md`, `docs/research/small-model-loop/`, `docs/research/small-model-judging.md` and `docs/research/small-model-quality-eval.md`, which holds the verdict by the five lenses.
- The re-grill added the Rule on business rules and communication infrastructure to `CONTEXT.md`, and changed D-prevent-overengineering.2 and .15.
- Other records and legacy decision sources this one builds on or changes: it changes D-grill-in-spec-driven.11, .28 and .40, D-prevent-overengineering.19, .26 and .39, and D-adopt-sdd-ideas.4, .5, .14 and .34, each rewritten in its own record. Design also changed D-grill-in-spec-driven.3, .34 and .41. Spec Review SR1 changed D-grill-in-spec-driven.17 and .19 and D-prevent-overengineering.28. It builds on D-adopt-sdd-ideas.2, .3, .6, .7 and .14, D-prevent-overengineering.1, .2, .15, .18, .31 and .35, and `docs/adr/0001` to `0003`. Research notes used: `docs/research/small-model-trial-glm.md` and `docs/research/skill-audit.md` with `docs/research/skill-audit/`.
