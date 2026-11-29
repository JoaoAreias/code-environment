# adopt-sdd-ideas · Adopt ten ideas from EGM, Kiro and OpenSpec into spec-driven

- **Date**: 2026-11-24
- **Started from**: `/spec-driven` Specify in Claude Code, main session, branch `feat/integrate-open-spec`
- **Specs**: `adopt-sdd-ideas`
- **Binds**: project
- **Areas**: `skills/spec-driven/`, `skills/tdd/`, `skills/diagnosing-bugs/`, `agents/`, `render-adapters.js`, `CONTEXT.md`, `README.md`, `tests/`
- **Status**: active

## Context

The user asked to plan items 1 to 10 of the "Worth adopting" list in the research note that compares this repository's spec-driven flow with Google's Elephant-Goldfish Model (EGM), Kiro's specs and OpenSpec. Item 11, a light path for trivial changes, is excluded: the user said it cuts against what they are planning for the skill.

The ten items, as the note ranks them (`docs/research/sdd-comparison.md:226-256`):

1. A paraphrase-first Spec Review (from EGM's Comprehension reviewer).
2. No same-agent Verifier: stop instead, and check independence in `validate_state.py`.
3. Reviewer tool limits enforced in the rendered agents.
4. A defined way for a later feature to change or retire an earlier feature's Scenario.
5. A cross-feature drift check.
6. "Unchanged behavior" Scenarios for bug fixes (from Kiro's bugfix specs).
7. Property-based tests as proofs of invariant Scenarios (from Kiro).
8. Kiro and OpenSpec interop in review prep and in the Repo Standard sources.
9. Requirement-set checks in the Spec Reviewer (from Kiro's requirements analysis).
10. ESCALATE and checkable contests when grilling Findings (from EGM's resolve step).

What the code showed at the start:

- `render-adapters.js:68-69` writes each Claude Code agent with only `name` and `description` in its frontmatter, so no tool allowlist is set; `render-adapters.js:71-72` writes the opencode agents with `description`, `mode` and `hidden` only.
- `skills/spec-driven/SKILL.md:159` and `skills/spec-driven/references/sub-agents.md:124` let the Verifier run as a "fresh-eyes pass" by the same agent when sub-agents are missing.
- `skills/spec-driven/references/validate.md:242` already has a `**Verifier**: independent sub-agent (author ≠ verifier)` line in the report template; `tests/` has no test for `validate_state.py`.
- `skills/spec-driven/scripts/prep_review.py:48-53` lists the Repo Standard sources review prep gathers: `AGENTS.md`, `CLAUDE.md`, contributor docs, `.editorconfig`, Copilot instructions, `docs/` standards globs, `.cursor/rules/` and `.claude/rules/`. Nothing from `.kiro/` or `openspec/`.
- `skills/spec-driven/references/implement.md:97` tells the agent to stop and ask when a Scenario-proving test looks wrong; no reference says how a later feature changes or retires another feature's Scenario.
- D-grill-in-spec-driven.38 accepted that `inspect` Scenarios "are not re-checked automatically on later Changes" (`.specs/decisions/grill-in-spec-driven.md:476`).
- The graph search for drift, verifier independence, tool allowlists, permissions, steering, property-based tests, escalation and paraphrase found no existing symbol; none of the ten items exists today.

Forces and constraints:

- Active record `grill-in-spec-driven` binds every area this feature touches. In particular D-grill-in-spec-driven.15 (Decisions rewritten in place), .20 (what the reviewers check), .38 (test strategy), .42 (proof types) and .43 (three kinds of plan) shape these items.
- Legacy ADRs apply: 0001 (only Execution Approval authorizes building), 0002 (Scenarios, not tests, are the contract), 0003 (one harness-neutral source rendered per harness; it rejected plain skills partly because they do not enforce tool limits).
- Everything must keep working in Claude Code, opencode and omp.

Outside sources used:

- `docs/research/sdd-comparison.md`, untracked, written 2026-11-24 in this session. It cites EGM at `ef27af6`, OpenSpec v2.1.1 at `0c737dc`, and Kiro's docs fetched 2026-11-24.

## Session path

Each question was asked alone, with a recommendation, and answered before the next.

### Q1 · Should items 1 to 10 be one feature with its own spec, or several?
- **Options**: (a) One Large feature, `adopt-sdd-ideas`, with one spec and one Grilling Record; each item becomes one or more Tickets, so each still ships and demos on its own. (b) Two features: the Scenario change rules (item 4) plus the drift check (item 5) as one, the other eight smaller items as the other, so a possible redesign of item 4 does not hold back the small items. (c) Ten Small or Medium features, one per item, each with its own spec, review and Execution Approval.
- **Recommended**: (a). The items touch the same files (`agents/spec-reviewer.md`, `review.md`, `standards.md`, the validators), so one plan avoids ten overlapping reviews, and Tickets already give each item its own slice. If item 4 turns into OpenSpec-style living specs, the split is asked again. Binds the feature.
- **Answer**: (a). → D-adopt-sdd-ideas.1

### Q2 · How does a later feature change or retire a Scenario an earlier feature owns (item 4)?
- **Options**: (a) Rewrite in place: the later feature edits the Scenario in the earlier `spec.md` and adds a `Changed` line, mirroring D-grill-in-spec-driven.15; a retired Scenario is rewritten to say it no longer applies and the validators skip it; tests keep pointing at the same ID. (b) OpenSpec-style living specs: `.specs/specs/<capability>/spec.md` holds current behavior, each feature writes ADDED, MODIFIED and REMOVED deltas, and a closing step merges them with conflict checks; a new artifact type, new merge code, validators reading current specs. (c) Supersede by reference: the later feature writes a new Scenario that names the ID it replaces, the old text stays untouched, and the validators treat a replaced ID as retired.
- **Recommended**: (a). It reuses the rule Decisions already follow, needs small validator changes, and leaves (b) open as a later feature on this branch. (c) leaves stale text beside the new one, which D-grill-in-spec-driven.15 rejected for Decisions. Binds the project.
- **Answer**: (a). → D-adopt-sdd-ideas.2

### Q3 · How is a retired Scenario marked in the earlier `spec.md`?
- **Options**: (a) Its proof line becomes `**Proof**: retired`, followed by the `Changed` line; its Given/When/Then text stays; the validators require no proof for it, and a test that still claims a retired ID fails, so the retiring change also removes or re-claims that test. (b) The Scenario block is deleted and a `Changed` line stays at its place; git keeps the text; a test still claiming the ID fails as an unknown ID. (c) The heading gets a suffix, `Scenario: PAY-01.S2 (retired)`, the text stays, and the validators recognise the suffix.
- **Recommended**: (a). It extends the `**Proof**:` line `scenarios_lib.py:35` already parses, keeps the old promise readable, and names a test left claiming a retired ID instead of reporting an anonymous unknown ID. (b) hides the promise in git history; (c) adds a second marker syntax. Binds the project.
- **Answer**: (a). → D-adopt-sdd-ideas.3

### Q4 · When and where does a later feature make its change to an earlier feature's Scenario?
- **Options**: (a) The later `spec.md` declares it in a `## Changes to Earlier Specs` section, one row per changed or retired Scenario (ID, new text or `retired`, reason); the Spec Reviewer judges it with the plan; during Execute a Task rewrites the earlier `spec.md` and updates or removes its tests in the same commit. (b) Specify rewrites the earlier `spec.md` as soon as the grill settles the change, so the reviewer sees the final text in place. (c) Only the `Changed` line is written in the earlier spec; the later spec says nothing and the reviewer finds the change in the diff.
- **Recommended**: (a). Rewriting the earlier spec before Execution Approval (b) breaks that feature's validators at once and lands an unapproved plan change (ADR 0001); (c) hides the change from the plan the reviewer reads. (a) changes the spec text and its tests together in one commit. Binds the project.
- **Answer**: (a). → D-adopt-sdd-ideas.4

### Q5 · What form does the drift check take (item 5)?
- **Options**: (a) A `validate_scenarios.py --all` mode checks every feature's `test` Scenarios (test still present, text not drifted) and the Verifier runs it on every Change; a human-only `/drift-report` also re-reads every `inspect` Scenario against today's files and writes a report. (b) The `--all` mode run by the Verifier only; `inspect` Scenarios stay un-re-checked, as D-grill-in-spec-driven.38 accepted. (c) A human-only `/drift-report` covering both proof types, nothing automatic.
- **Recommended**: (a). `--all` is a cheap deterministic catch for cross-feature regressions, so it belongs in the Verifier; re-reading every `inspect` Scenario is model work too costly for every Change in a big repo, so the human starts it. Binds the project.
- **Answer**: (b). → D-adopt-sdd-ideas.5

### Q6 · What happens when the Verifier cannot run as a separate sub-agent (item 2)?
- **Options**: (a) Stop: Execute says independent verification cannot run and the feature stays not done; the fallback text goes; `validate_state.py` fails a `validation.md` without the `**Verifier**: independent sub-agent` line. (b) Stop by default; on the user's explicit go-ahead the same agent verifies, the report says `**Verifier**: same agent (approved by user)`, and `validate_state.py` accepts it with a warning. (c) Keep the fallback but label it `same agent` in the report; `validate_state.py` warns, nothing stops.
- **Recommended**: (a). Claude Code, opencode and omp all start sub-agents, so an escape would only be a quiet way around author ≠ verifier; EGM draws the same line ("a review in the same context is not a Goldfish review"). The `validate_state.py` check rests on the Verifier's own line, so it catches a skipped step, not a lie. Binds the project.
- **Answer**: (a). → D-adopt-sdd-ideas.6

### Q7 · How strict are the reviewers' enforced tool limits (item 3)?
- **Options**: (a) Remove the tools they never need: each rendered agent loses Edit, notebook editing and the sub-agent tool; Read, Grep, Glob, Bash and Write stay, plus SonarQube for the change-reviewer. Bash can still write files, so the prompt rule and the post-review `git status` check stay. (b) Search and read only (Read, Grep, Glob, plus SonarQube): the trigger skill runs every shell query first, passes the results in, and writes the report from the agent's reply; real isolation as in EGM, but both review skills and `prep_review.py` are rewritten. (c) No limits: keep the prompt rule and `git status` check and record that ADR 0003's tool-limit reason is not acted on.
- **Recommended**: (a). It is cheap and closes the realistic accidents (an Edit to the plan, a reviewer spawning sub-agents). (b) stops a reviewer running graphify itself, while `agents/spec-reviewer.md:49` tells it to re-run searches as Claims. Whether each harness takes an allowlist or a denylist is a Design question. Binds the project.
- **Answer**: (a). → D-adopt-sdd-ideas.7

### Q8 · Which reviews open with the reviewer's own summary, and what is a wrong summary (item 1)?
- **Options**: (a) Both: the Spec Reviewer opens with "What this plan proposes" and "How the existing system works, according to this plan" (2 to 5 sentences each), the Change Reviewer with "What this Change does"; a summary the human finds wrong is recorded as a Finding against the plan (it can be misread) and gets a Disposition like any other. (b) The Spec Review only, same rule; the Change Review keeps its opening. (c) The Spec Reviewer runs two passes: it returns only the summary, the human confirms, then it writes the Findings.
- **Recommended**: (a). A Change Reviewer that misreads the diff misleads as much as a Spec Reviewer that misreads the plan, and the summary costs a few lines each. (c) doubles round trips, and ADR 0003 rejected resuming a reviewer for a second pass. Binds the project.
- **Answer**: (a). → D-adopt-sdd-ideas.8

### Q9 · How does a bug-fix spec state the behavior that must not change (item 6)?
- **Options**: (a) An optional `## Unchanged Behavior` section in every spec template: EARS criteria "WHEN ... THE system SHALL CONTINUE TO ...", each with its own Scenarios and proofs; `diagnosing-bugs` hands Specify a candidate list with the root cause. (b) The same section, required for bug fixes: a `**Kind**: bugfix` line makes it mandatory (or `none because ...`), enforced by `validate_spec.py`. (c) No new section; `specify.md` says a bug fix's criteria include regression Scenarios for what must keep working.
- **Recommended**: (a). It gives the criteria a home the grill and the reviewer can point to, and `validate_spec.py` already accepts them because they contain SHALL. (b) adds a spec kind and a validator rule to force what the reviewer can ask for; (c) is guidance lost among the other criteria. Binds the project.
- **Answer**: (a). → D-adopt-sdd-ideas.9

### Q10 · How are property-based tests brought in (item 7)?
- **Options**: (a) An allowed proof chosen by judgment: `standards.md` and `tdd` say a property-based test may prove a Scenario whose Given ranges over many inputs (typically ubiquitous or state-driven criteria), one property per Scenario, fixed seed, Scenario text in the docstring, the project's own property-testing library; the proof type stays `test`. (b) A new proof type `property` that the validators tell apart and the Verifier's sensor treats differently. (c) The default for invariants: every ubiquitous criterion needs a property-based test unless its Task explains why not.
- **Recommended**: (a). Enough to make property tests a normal choice; (b) adds a proof type the validators would check exactly like `test`; (c) forces a library on projects without one (this repo is standard-library only). Binds the project.
- **Answer**: the user first asked what the question meant. The agent explained property-based testing with an example ("for any list of items, the total equals the sum of the item prices"), restated each option in plain terms, and asked again. Answer: (a). → D-adopt-sdd-ideas.10

### Q11 · What does Kiro and OpenSpec interop cover (item 8)?
- **Options**: (a) All three parts: (1) `.kiro/steering/*.md` and `openspec/config.yaml` become Repo Standard sources in `prep_review.py` and `standards.md`; (2) `/spec-review` on an `openspec/changes/<name>/` folder lists the current `openspec/specs/<capability>/spec.md` of each capability its deltas touch; (3) a `CONTEXT.md` note that OpenSpec's "change" is a planning folder while our Change is a code diff. (b) Part 1 only. (c) Parts 1 and 2, without the glossary note.
- **Recommended**: (a). Part 1 makes teammates' Kiro and OpenSpec rules bind our work, part 2 stops a review judging deltas in a vacuum, part 3 is one line that prevents a real term clash. Binds the project.
- **Answer**: (a). → D-adopt-sdd-ideas.11

### Q12 · Where does the requirement-set check run (item 9)?
- **Options**: (a) Both, from one list defined in `specify.md`: Specify runs it in closure-gate step 1 before presenting the spec, and the Spec Reviewer runs it again under Verification, raising each problem as a Finding that names the criteria involved. (b) The Spec Reviewer only. (c) Specify's closure gate only.
- **Recommended**: (a). Specify catches most of these cheaply during the grill; the reviewer is the independent second look a missed conflict needs; one list avoids two copies drifting. The four checks come from Kiro's requirements analysis: a criterion that reads two ways, two criteria that conflict, a situation no criterion covers, behavior the criteria allow or forbid that a user would find surprising. Binds the project.
- **Answer**: (a). → D-adopt-sdd-ideas.12

### Q13 · How does the agent argue a Finding while it is being grilled (item 10)?
- **Options**: (a) Checkable contests plus ESCALATE: a disputed Finding needs evidence the reviewer could have read (`file:line`, command output), and a disagreement without it is not offered as an argument; a disagreement resting on knowledge outside the repository (product intent, team agreements, production facts) is marked `ESCALATE: <what only the human knows>` and put to the human without arguing either side; the `**Grill notes**:` line records which kind it was. (b) Checkable contests only. (c) No change; "lead with evidence" (`review.md:29-32`) already covers it.
- **Recommended**: (a). The agent probably wrote the plan and is biased toward it; checkable evidence limits that bias, and ESCALATE stops it arguing facts it cannot know. Binds the project.
- **Answer**: (a). → D-adopt-sdd-ideas.13

### Q14 · What does the Verifier do when `--all` finds a broken Scenario in another feature?
- **Options**: (a) Fail only on breaks this Change made: compared against the Change's base commit, a break this Change introduced fails verification and becomes a fix Task in this feature's fix Ticket; a break already present at the base is listed in `validation.md` as a warning and does not block. (b) Fail on any break, pre-existing or not, so the tree must be clean before any feature passes. (c) Warn on every break; `--all` never blocks.
- **Recommended**: (a). It stops this Change regressing another feature without blocking it for debt it did not create; (b) lets one old breakage freeze every feature; (c) turns the check into noise. Binds the project.
- **Answer**: (a). → D-adopt-sdd-ideas.14

### Shared-understanding check
- The agent summarised D-adopt-sdd-ideas.1 to .14 and listed its defaults for the implicit-requirement sweep, which this Large feature runs on every dimension: a mistyped `**Proof**:` value fails `validate_spec.py` (input validation, D-adopt-sdd-ideas.15); a retired Scenario returns only through another feature's `## Changes to Earlier Specs` row (state transitions, .16); that section covers criterion text too, and a criterion whose Scenarios are all retired is rewritten to say it no longer applies (.17); the rules apply when the earlier spec is a legacy plan, and foreign plans stay untouched (.18); two branches changing the same earlier Scenario collide as a git conflict, with no lock (concurrency, .19); a harness that cannot express a tool limit gets what it supports plus the prompt rule, and Design checks opencode (external dependency, .20); retired Scenarios are never deleted; a cross-spec Task is one atomic commit and `--all` catches what a Change breaks (partial failure); idempotency, auth and rate limits, and observability are N/A (.21).
- The user corrected none of them and confirmed shared understanding: "Yes, write the spec".

## Decisions

### D-adopt-sdd-ideas.1 · One feature for the ten items
- **Choice**: items 1 to 10 are planned as one Large feature, `adopt-sdd-ideas`, with one spec and this Grilling Record. Each item becomes one or more Tickets.
- **Reason**: The items touch the same files (`agents/spec-reviewer.md`, `references/review.md`, `references/standards.md`, the validators), so one plan avoids ten overlapping reviews, and Tickets still give each item its own demoable slice.
- **Trade-off**: One large plan: a problem found in one item can hold up the review and approval of all ten.
- **Binds**: feature · **Decided by**: user

### D-adopt-sdd-ideas.2 · Earlier Scenarios are rewritten in place
- **Choice**: a later feature that changes or retires a Scenario owned by an earlier feature rewrites that Scenario in the earlier feature's `spec.md` and adds a `Changed` line naming the later feature and the reason, as Decisions are rewritten (D-grill-in-spec-driven.15). A retired Scenario is rewritten to say it no longer applies; the validators skip it. Tests keep the same Scenario ID.
- **Reason**: It reuses the rule Decisions already follow (D-grill-in-spec-driven.15), needs only small validator changes, and keeps every spec showing its current promise. OpenSpec-style living specs stay open as a later feature.
- **Trade-off**: An old spec no longer shows exactly what its own feature built; the `Changed` line points to git for that. There is still no per-capability view of current behavior as OpenSpec has.
- **Binds**: project · **Decided by**: user

### D-adopt-sdd-ideas.3 · `**Proof**: retired` marks a retired Scenario
- **Choice**: a retired Scenario keeps its Given/When/Then text, its proof line becomes `**Proof**: retired`, and a `Changed` line follows it. The validators require no proof for a retired Scenario, and a test that claims a retired Scenario ID fails.
- **Reason**: It extends the `**Proof**:` line `scenarios_lib.py:35` already parses, keeps the old promise readable where it was made, and names a test left claiming a retired Scenario instead of reporting an anonymous unknown ID.
- **Trade-off**: Retired Scenarios stay in their specs, so specs keep growing.
- **Binds**: project · **Decided by**: user

### D-adopt-sdd-ideas.4 · Cross-spec changes are declared in the plan and applied by a Task
- **Choice**: a feature that changes or retires another feature's Scenario lists it in its own `spec.md` under `## Changes to Earlier Specs`, one row per Scenario with the ID, the new text or `retired`, and the reason. The Spec Reviewer judges that section. During Execute, one Task rewrites the earlier `spec.md` with the `Changed` line and updates or removes the affected tests in the same commit.
- **Reason**: The change stays inside the plan the human reviews, nothing is edited before Execution Approval (ADR 0001), and the spec text and its tests change together in one commit, so no validator is ever red in between.
- **Trade-off**: A new spec section to write and review, and a later feature edits a file another feature owns.
- **Binds**: project · **Decided by**: user

### D-adopt-sdd-ideas.5 · The Verifier checks every feature's `test` Scenarios
- **Choice**: `validate_scenarios.py` gains an `--all` mode that checks the `test` Scenarios of every feature in `.specs/features/`: each has its test and the test's text has not drifted. The Verifier runs it on every Change. No `/drift-report` command is added, and `inspect` Scenarios are still not re-checked on later Changes (D-grill-in-spec-driven.38 stands).
- **Reason**: A deterministic, cheap check catches cross-feature regressions of `test` Scenarios on every Change. The user chose not to add a model-run drift report.
- **Trade-off**: `inspect` Scenarios can drift unseen on later Changes, as before, and every Verifier run checks every feature.
- **Binds**: project · **Decided by**: user

### D-adopt-sdd-ideas.6 · No same-agent Verifier
- **Choice**: when no sub-agent can be started, Execute stops, says independent verification cannot run, and leaves the feature not done. The standalone fallback in `SKILL.md` and `sub-agents.md` is removed. `validate_state.py` fails a `validation.md` that lacks the `**Verifier**: independent sub-agent` line.
- **Reason**: Claude Code, opencode and omp all start sub-agents, so author ≠ verifier can hold without exception.
- **Trade-off**: A session whose sub-agent tool fails cannot finish a feature. The `validate_state.py` check trusts the Verifier's own line, so it catches a skipped step, not a false one.
- **Binds**: project · **Decided by**: user

### D-adopt-sdd-ideas.7 · Reviewers lose the tools they never need
- **Choice**: `render-adapters.js` renders both reviewer agents, for Claude Code and opencode, without file-editing tools (Edit, notebook editing) and without the tool that starts sub-agents. Read, Grep, Glob, Bash and Write stay, and the change-reviewer keeps the SonarQube MCP tools. The read-only prompt rule and the post-review `git status` check stay, because Bash can still write.
- **Reason**: It closes the realistic accidents (an Edit to the plan, a reviewer starting sub-agents) at low cost, and keeps the reviewers able to re-run graphify searches as Claims (`agents/spec-reviewer.md:49`).
- **Trade-off**: Bash can still write files, so isolation is partial and the prompt rule and `git status` check stay. Two harness syntaxes must be maintained in `render-adapters.js`.
- **Binds**: project · **Decided by**: user

### D-adopt-sdd-ideas.8 · Both reviews open with the reviewer's own summary
- **Choice**: a Spec Review report opens with "What this plan proposes" and "How the existing system works, according to this plan", 2 to 5 sentences each, before its Findings; a Change Review report opens with "What this Change does". When the human finds the summary wrong, that is recorded as a Finding against the plan (it can be misread) and gets a Disposition like any other.
- **Reason**: A misread plan or Change shows up before anyone trusts the Findings built on that reading, as EGM's Comprehension reviewer intends.
- **Trade-off**: A few more lines in every report, and the human has to read and judge the summary.
- **Binds**: project · **Decided by**: user

### D-adopt-sdd-ideas.9 · Optional `## Unchanged Behavior` section
- **Choice**: every spec template, Small included, gains an optional `## Unchanged Behavior` section of EARS criteria in the form "WHEN [condition] THE system SHALL CONTINUE TO [existing behavior]", each with an ID, Scenarios and proof types like any criterion. `diagnosing-bugs` hands Specify a list of candidate unchanged behaviors with the repro and root cause.
- **Reason**: Behavior that must keep working gets a named home the grill and the reviewer can point to, and `validate_spec.py` already accepts its criteria because they contain SHALL.
- **Trade-off**: The section is optional, so a bug fix can still leave it out; only the reviewer asks for it.
- **Binds**: project · **Decided by**: user

### D-adopt-sdd-ideas.10 · Property-based tests are an allowed `test` proof
- **Choice**: `standards.md` and `tdd` state that a property-based test may prove a Scenario whose Given ranges over many inputs. It proves exactly one Scenario, carries the Scenario text in its docstring, runs with a fixed seed, and uses the property-testing library the project already has. Its proof type is `test`; the validators do not change for it.
- **Reason**: Rules over many inputs get a stronger proof than one example, with no new syntax and no forced dependency.
- **Trade-off**: Nothing makes a feature use property tests where they would help.
- **Binds**: project · **Decided by**: user

### D-adopt-sdd-ideas.11 · Kiro and OpenSpec interop
- **Choice**: `.kiro/steering/*.md` and `openspec/config.yaml` are Repo Standard sources, listed by `prep_review.py` and named in `standards.md` section 1. A Spec Review of an `openspec/changes/<name>/` folder lists in its Review context the current `openspec/specs/<capability>/spec.md` of every capability the change's deltas touch. `CONTEXT.md` notes that OpenSpec's "change" is a planning folder, not a Change.
- **Reason**: Teammates' Kiro and OpenSpec rules bind work in the same repository, an OpenSpec change is reviewed against the specs its deltas modify, and the word "change" stops meaning two things.
- **Trade-off**: `prep_review.py` has to know two more tools' layouts.
- **Binds**: project · **Decided by**: user

### D-adopt-sdd-ideas.12 · Requirement-set checks in Specify and the Spec Reviewer
- **Choice**: `specify.md` defines one list of requirement-set checks: a criterion that reads two ways, two criteria that conflict, a situation no criterion covers, and behavior the criteria allow or forbid that a user would find surprising. Specify runs it in closure-gate step 1; the Spec Reviewer runs it under Verification and raises each problem as a Finding naming the criteria involved.
- **Reason**: Specify catches most of these problems cheaply during the grill, the Spec Reviewer is the independent second look, and one list keeps the two from drifting.
- **Trade-off**: The checks are model judgment, not Kiro's solver, and the reviewer reads more.
- **Binds**: project · **Decided by**: user

### D-adopt-sdd-ideas.13 · Checkable contests and ESCALATE in review grills
- **Choice**: while grilling a Finding, the agent disputes it only with evidence the reviewer could have read (`file:line`, command output). A disagreement that rests on knowledge outside the repository is marked `ESCALATE: <what only the human knows>` and put to the human without arguing either side. The Finding's `**Grill notes**:` line records whether it was a contest or an escalation.
- **Reason**: The agent usually wrote the plan under review; requiring checkable evidence limits its bias, and ESCALATE stops it arguing facts it cannot know.
- **Trade-off**: Grill notes carry more structure, and the agent may escalate where it could have dug further.
- **Binds**: project · **Decided by**: user

### D-adopt-sdd-ideas.14 · `--all` blocks only on breaks the Change made
- **Choice**: the Verifier compares the `--all` result with the Change's base commit. A missing or drifted test that this Change introduced fails verification and becomes a fix Task in this feature's fix Ticket; one already present at the base is listed in `validation.md` as a warning and does not block.
- **Reason**: The Change cannot regress another feature, and no feature is blocked by breakage it did not create.
- **Trade-off**: Pre-existing breakage can linger as warnings until someone plans a fix.
- **Binds**: project · **Decided by**: user

### D-adopt-sdd-ideas.15 · A mistyped proof type fails the spec gate
- **Choice**: `validate_spec.py` fails a `**Proof**:` line whose value is not `test`, `inspect` or `retired`, naming the line. Today such a line is ignored and the Scenario silently counts as `test`.
- **Reason**: with `retired` added, a typo such as `retierd` would otherwise make a retired Scenario demand a test, or an `inspect` Scenario demand one, with no hint why.
- **Trade-off**: none worth naming: no spec in this repository uses any other value.
- **Binds**: project · **Decided by**: agent (listed at the shared-understanding check, not objected to)

### D-adopt-sdd-ideas.16 · A retired Scenario returns only through a later plan
- **Choice**: a retired Scenario becomes `test` or `inspect` again only through a `## Changes to Earlier Specs` row of a later feature, applied the same way with a `Changed` line.
- **Reason**: retiring and reviving are the same kind of cross-spec change, so they follow one route the reviewer sees.
- **Trade-off**: reviving a Scenario retired by mistake needs a planned feature.
- **Binds**: project · **Decided by**: agent (listed at the shared-understanding check, not objected to)

### D-adopt-sdd-ideas.17 · Cross-spec changes cover criteria too
- **Choice**: `## Changes to Earlier Specs` also lists changes to an earlier criterion's text. A criterion whose Scenarios are all retired is rewritten to say it no longer applies, with a `Changed` line.
- **Reason**: a Scenario rewritten under an unchanged criterion would contradict it.
- **Trade-off**: more rows in the section for wide behavior changes.
- **Binds**: project · **Decided by**: agent (listed at the shared-understanding check, not objected to)

### D-adopt-sdd-ideas.18 · Legacy specs can be changed; foreign plans cannot
- **Choice**: the cross-spec rules apply when the earlier spec is a legacy plan. A foreign plan is never edited (D-grill-in-spec-driven.43) and has no Scenarios of ours to change.
- **Reason**: legacy specs carry Scenarios and tests like native ones; foreign plans belong to their authors.
- **Trade-off**: none: the rule only restates the existing plan kinds.
- **Binds**: project · **Decided by**: agent (listed at the shared-understanding check, not objected to)

### D-adopt-sdd-ideas.19 · Concurrent changes collide in git
- **Choice**: two branches that change the same earlier Scenario collide as a git conflict in that `spec.md`; there is no lock.
- **Reason**: the same reasoning as D-grill-in-spec-driven.7: a visible conflict is enough for a file-based workflow.
- **Trade-off**: the second branch resolves the conflict by hand.
- **Binds**: project · **Decided by**: agent (listed at the shared-understanding check, not objected to)

### D-adopt-sdd-ideas.20 · A harness that cannot limit tools keeps the prompt rule
- **Choice**: when a harness's agent file cannot express a tool limit, `render-adapters.js` writes what it can and the prompt rule remains the guard. Design checks which fields opencode's agent files accept.
- **Reason**: opencode's per-agent permission syntax was not verified by the research (`docs/research/sdd-comparison.md:281`).
- **Trade-off**: opencode's reviewers may stay prompt-limited only.
- **Binds**: project · **Decided by**: agent (listed at the shared-understanding check, not objected to)

### D-adopt-sdd-ideas.21 · Implicit-requirement sweep for this feature
- **Choice**: input validation: D-adopt-sdd-ideas.15. State-transition integrity: D-adopt-sdd-ideas.3 and .16. Concurrency: D-adopt-sdd-ideas.19. External-dependency failure: D-adopt-sdd-ideas.20; a missing graphify still stops review prep and the Verifier as today. Failure and partial failure: D-adopt-sdd-ideas.4 (one atomic commit) and .14. Data lifecycle: retired Scenarios are never deleted (D-adopt-sdd-ideas.3). Idempotency and retry: N/A because every new check is read-only and safe to rerun. Auth and rate limits: N/A because there is no service. Observability: N/A because nothing runs unattended; `validation.md` and the review reports are the trail.
- **Reason**: Large scope runs the full sweep (D-grill-in-spec-driven.29).
- **Trade-off**: none: it records outcomes already decided.
- **Binds**: feature · **Decided by**: agent (listed at the shared-understanding check, not objected to)

## Consequences

- spec-driven's `specify.md` gains the `## Changes to Earlier Specs` and `## Unchanged Behavior` sections and the requirement-set checks; `implement.md` gains the cross-spec Task; `standards.md` gains property-based tests as proofs and the Kiro and OpenSpec standard sources; `review.md` gains checkable contests and ESCALATE; `finding-format.md` gains the reviewer summaries; `validate.md`, `sub-agents.md` and `SKILL.md` lose the same-agent Verifier fallback and gain the `--all` check.
- `scenarios_lib.py`, `validate_spec.py`, `validate_scenarios.py`, `validate_state.py` and `prep_review.py` change; `tests/` gains tests for each, including a first `tests/test_validate_state.py`.
- `render-adapters.js` writes tool limits into both reviewer agents; both reviewer agents open with a summary and run the requirement-set checks (spec-reviewer).
- `tdd` and `diagnosing-bugs` change; `CONTEXT.md` gains the retired Scenario and the OpenSpec "change" note; `README.md` reflects the new rules.
- Off-limits from now on: a same-agent Verifier; editing another feature's spec outside a declared `## Changes to Earlier Specs` row and its Task; a test that claims a retired Scenario.

## Related

- Spec: `.specs/features/adopt-sdd-ideas/spec.md`
- Reviews: none yet
- Glossary terms added or changed in `CONTEXT.md`: Proof type (`retired`), Change (OpenSpec note)
- Other records and legacy decision sources this one builds on: D-grill-in-spec-driven.15, .20, .29, .38, .42, .43 in `.specs/decisions/grill-in-spec-driven.md`; `docs/adr/0001` to `0003`
- Source of the ten items: `docs/research/sdd-comparison.md` section 7
