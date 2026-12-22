# adopt-sdd-ideas · Adopt ten ideas from EGM, Kiro and OpenSpec into spec-driven

- **Date**: 2026-11-24 to 2026-12-11
- **Started from**: `/spec-driven` Specify in Claude Code, main session, branch `feat/integrate-open-spec`
- **Specs**: `adopt-sdd-ideas`
- **Binds**: project
- **Areas**: `skills/spec-driven/`, `skills/tdd/`, `skills/diagnosing-bugs/`, `agents/`, `render-adapters.js`, `CONTEXT.md`, `README.md`, `tests/`
- **Status**: active

## Context

**Purpose**: Changes built through spec-driven honor their Specs more reliably, and the Specs say what the user actually wants, by adopting the best ideas of similar tools (EGM, Kiro specs, OpenSpec).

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
- `skills/spec-driven/SKILL.md:161` and `skills/spec-driven/references/sub-agents.md:124` let the Verifier run as a "fresh-eyes pass" by the same agent when sub-agents are missing.
- `skills/spec-driven/references/validate.md:242` already has a `**Verifier**: independent sub-agent (author ≠ verifier)` line in the report template; `tests/` has no test for `validate_state.py`.
- `skills/spec-driven/scripts/prep_review.py:48-53` lists the Repo Standard sources review prep gathers: `AGENTS.md`, `CLAUDE.md`, contributor docs, `.editorconfig`, Copilot instructions, `docs/` standards globs, `.cursor/rules/` and `.claude/rules/`. Nothing from `.kiro/` or `openspec/`.
- `skills/spec-driven/references/implement.md:98` tells the agent to stop and ask when a Scenario-proving test looks wrong; no reference says how a later feature changes or retires another feature's Scenario.
- D-grill-in-spec-driven.38 accepted that `inspect` Scenarios "are not re-checked automatically on later Changes" (`.specs/decisions/grill-in-spec-driven.md:484`).
- The graph search for drift, verifier independence, tool allowlists, permissions, steering, property-based tests, escalation and paraphrase found no existing symbol; none of the ten items exists today.

What changed before the re-grill of 2026-12-03:

- The `prevent-overengineering` feature merged to `main` as `d49fc96` after this record was closed. Its record, `.specs/decisions/prevent-overengineering.md`, is active and binds the project over `skills/`, `agents/`, `CONTEXT.md` and `README.md`. This branch was rebased onto it on 2026-12-03, and the line numbers in the list above were brought up to date.
- It built none of the ten items. It did not touch `skills/spec-driven/references/review.md`, `render-adapters.js`, `install.sh`, `skills/spec-driven/scripts/prep_review.py` or any script except `validate_tasks.py`.
- It removed the implicit-requirement sweep, but `.specs/features/integrate-skills/spec.md:297-304` still holds criterion GRILL-10 and Scenario GRILL-10.S1, which promise the sweep, and `.specs/features/integrate-skills/validation.md:44` still shows that Scenario as PASS, citing lines of `specify.md` that no longer say it. No step retired the Scenario.
- Scenario IDs are not unique across features: REV-01.S1 to REV-06.S1 exist in both `integrate-skills` and `prevent-overengineering`, and this feature's first spec reused GRILL-01.S1 and GRILL-02.S1 from `integrate-skills`. `skills/spec-driven/scripts/scenarios_lib.py:189-202` keeps only the first feature, in alphabetical order, for each ID.
- `main` holds 178 Scenarios in two features: 144 `inspect` and 34 `test`.

Forces and constraints:

- Active record `grill-in-spec-driven` binds every area this feature touches. In particular D-grill-in-spec-driven.15 (Decisions rewritten in place), .20 (what the reviewers check), .38 (test strategy), .42 (proof types) and .43 (three kinds of plan) shape these items.
- Legacy ADRs apply: 0001 (only Execution Approval authorizes building), 0002 (Scenarios, not tests, are the contract), 0003 (one harness-neutral source rendered per harness; it rejected plain skills partly because they do not enforce tool limits).
- Everything must keep working in Claude Code, opencode and omp.
- Since 2026-12-03 the active record `prevent-overengineering` applies as well: the need rule (D-prevent-overengineering.1, .2), the private risk check (.5), the purpose and the Core in the Problem Statement (.24), optional spec sections only with content (.25), the narrower closure gate (.26), failure-mode Findings that follow the Grilling Records (.34), one test per `test` Scenario (.40), `CONTEXT.md` as the domain model (.42) and the scope set by the user at the end of the grill (.19).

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

### Re-grill after prevent-overengineering (2026-12-03)

The user asked to assess what the `prevent-overengineering` revamp changed and how this plan fits the new rules. The agent read the revamp, compared it with the ten items, and reported: items 1, 2, 3, 4, 7, 8 and 10 carry over, item 6 needs narrowing, item 9 partly conflicts, and item 5 needs a decision about Scenario IDs that clash across features. It listed the fixes that follow existing Decisions and that it would make without asking: rebase onto `main`; remove the sweep table and rewrite D-adopt-sdd-ideas.21 as no longer applying; add the Purpose line; write `retired` and the OpenSpec "change" note into `CONTEXT.md` now and drop criterion DOC-01; rename this spec's `GRILL-` criteria; make every story P1; re-point the citations whose lines moved; and drop two additions of its own that name no Need, the mistyped-proof guard (XSPEC-03, D-adopt-sdd-ideas.15) and the test that pins existing validator behavior (PBT-02). The user objected to none of them. The questions below follow the new `grilling` rules: the purpose first.

### Q15 · What is this feature's purpose, which the Problem Statement must state and the Core must answer?
- **Options**: (a) "A Spec stays true after later features change behavior": the Core is the Scenario's life across features, changing or retiring an earlier Scenario and checking every feature's `test` Scenarios (items 4 and 5); the other eight items stay because the user asked for them. (b) "The Verifier and the reviewers can be trusted": the Core is independent verification and limited reviewers (items 2, 3, 1 and 10); the rest stay because the user asked for them. (c) No single purpose: the ten items are separate improvements, so the plan is split into about three features, each with its own spec and review, which changes D-adopt-sdd-ideas.1.
- **Recommended**: (a). The revamp itself just hit this gap (GRILL-10.S1), it is the OpenSpec idea the branch is named for, and it keeps the plan as one feature. Binds the feature.
- **Answer**: none of them. The user said: "This spec was originally meant to review my current workflow to review embrace the best ideas from similar skills, so I can create software that is more reliable and more adherent to what I actually want". That is the purpose, and the Context's Purpose line states it in the glossary's terms. It covers all ten items, so D-adopt-sdd-ideas.1 stands and option (c) is off. The Core is asked next.

### Q16 · Which part of the feature is its Core, the part that answers that purpose?
- **Options**: (a) Keeping Scenarios true and proven: a later feature can change or retire an earlier Scenario, every feature's `test` Scenarios are checked on every Change, and only an independent Verifier can pass a Change (items 4, 5 and 2); the "more reliable" half, where the scripts change. (b) Getting the Spec to say what the user wants: reviewer summaries, the check for conflicting criteria, unchanged behavior, and review grills that argue only from evidence (items 1, 9, 6 and 10); the "what I actually want" half, all prompt text. (c) Both halves: nearly the whole feature becomes Core, so Design gives every item full treatment.
- **Recommended**: (a). It is the only part with code interfaces and with choices that are costly to undo (the `retired` marker, how Scenario IDs work across features); the items in (b) are a paragraph or two of prompt text each and need no design. Naming the Core drops nothing: all ten items are built either way. Binds the feature.
- **Answer**: (a). → D-adopt-sdd-ideas.22

### Q17 · How do the validators treat a Scenario ID that two features use?
- **Options**: (a) Match by ID and text: the index keeps every feature's Scenario for an ID, and a test proves the one whose Given/When/Then text it carries; no renames and no new rule for spec authors; a small change in `scenarios_lib.py` and the two lookups in `validate_scenarios.py`. (b) Make IDs unique across the repository: `validate_spec.py` fails a new spec that reuses another feature's Scenario ID, and the six existing clashes are renamed in `prevent-overengineering`'s spec, tasks and validation report. (c) Accept the risk: leave the validator as it is and record the gap; `--all` can pass a missing test once two features have a `test` Scenario under one ID.
- **Recommended**: (a). It is the simplest option that makes `--all` give the right answer, and the test already carries the Scenario's full text. Binds the project.
- **Answer**: (a). → D-adopt-sdd-ideas.23

### Q18 · What does item 9, the requirement-set checks, keep after the revamp?
- **Options**: (a) Only the conflict check: Specify's closure gate and the Spec Reviewer each look for two criteria that cannot both hold. (b) The conflict check and the surprising-behavior check, the second raised only as a question that names the concrete case. (c) Drop item 9. (d) All four checks as decided in Q12, which contradicts the revamp's rule on uncovered situations (D-prevent-overengineering.34).
- **Recommended**: (a). It adds the one missing check and can only shrink or correct a plan; the surprising-behavior check invites the reviewer to imagine cases. Binds the project.
- **Answer**: (b). The user first asked for a recap of where the session stood, then chose (b). → D-adopt-sdd-ideas.12 rewritten

### Q19 · What scope does this feature get?
- **Options**: (a) Large: Design covers the Core and the three structures, Tasks gets the full breakdown with dependencies. (b) Medium: a briefer Design and a task list meant to stay under about ten Tasks. (c) Complex: adds a research step in Design and an interactive walkthrough during Execute.
- **Recommended**: (a). The feature changes five scripts, the agent renderer, both reviewer agents and about ten prompt files, with roughly 28 criteria, which is too much for Medium; nothing in it is a new domain or still ambiguous, so Complex adds steps with nothing to resolve. Binds the feature.
- **Answer**: (a). → D-adopt-sdd-ideas.24

### Shared-understanding check (re-grill, 2026-12-08)
- The agent summarised the re-grill's Decisions (the purpose, D-adopt-sdd-ideas.22, .23, the rewritten .12, and .24) and listed its defaults: item 6 narrowed so that `## Unchanged Behavior` appears only when the grill settled such a behavior and `diagnosing-bugs` hands over only behaviors its diagnosis showed the fix could break, each with a concrete case (D-adopt-sdd-ideas.9 rewritten); criteria XSPEC-03, PBT-02 and DOC-01 dropped; the `GRILL-` criteria renamed `CONTEST-`; every story P1; one test proves both Scenarios when two features share an ID and its text, and a test fails for claiming a retired Scenario only when its text matches the retired one (D-adopt-sdd-ideas.25); the reviewer summaries sit before the dimension table (D-adopt-sdd-ideas.26); the stale GRILL-10.S1 of `integrate-skills` is not retired by this feature and becomes a deferred Out of Scope row (D-adopt-sdd-ideas.27).
- The user corrected none of them and confirmed shared understanding: "Yes, we do".

### Design (2026-12-08)

#### Which modules hold the Core?
- **Options**: (a) The three existing scripts, with no new module: `scenarios_lib.py` gains the `retired` proof type and an index that keeps every feature's Scenario for an ID; `validate_scenarios.py` gains matching by ID and text, the retired rules and the `--all` mode with its `--since` comparison; `validate_state.py` gains the check for the independent-Verifier line. (b) A new module `scenario_index.py` for the index, the matching and `--all`, called by `validate_scenarios.py`. (c) A new script `validate_all_scenarios.py` for the cross-feature check, leaving `validate_scenarios.py` per-feature.
- **Recommended**: (a). Each change extends a function that already does that job, so nothing new is wired, installed or documented; a new module would split logic that changes together. Binds the feature.
- **Answer**: (a). → D-adopt-sdd-ideas.28

### Spec Review SR1 grill (2026-12-08)
- **SR1-F1** (sample tests under `tests/fixtures/` are scanned as real tests). The agent confirmed the evidence and had none against it. Options: (a) store sample tests as `<name>.py.txt` and have `build_repo` drop the suffix; (b) have `is_test_path` skip `tests/fixtures/`; (c) write sample tests from inside each test function; (d) reject. Recommended (a), the smallest change, inside the test helper. Answer: (a), accept. No Decision changed; the fixture rule in `tasks.md` and the reuse table change.
- **SR1-F2** (the Full gate passes a Scenario with no test). The agent confirmed that `--no-missing` switches off the check `--only` narrows; the mistake was its own. Options: (a) accept, using `--only <IDs> --since HEAD` as `implement.md` defines; (b) reject. Recommended (a). Answer: (a), accept. No Decision changed; the Gate Check Commands in `tasks.md` change.
- **SR1-F3** (the `--since` Decision contradicts the answers to Q14 and Q17). The agent confirmed both points and reported one counter-fact: pre-existing drift already blocks every run today. Options: (a) make the code follow D-adopt-sdd-ideas.14, with the base compared by ID and text and one more Scenario; (b) narrow D-adopt-sdd-ideas.14 to missing tests; (c) reject. Recommended (a). Answer: the user had to leave and said "use your recommendation for all findings", so (a) stands, decided by the agent. → D-adopt-sdd-ideas.31 rewritten
- **SR1-F4** (nothing proves an earlier `inspect` Scenario after a later feature rewrites it). Options the reviewer gave: the later Verifier re-inspects and replaces the earlier row; the later feature retires the earlier Scenario and restates the behavior as its own; accept the risk. The agent took the second under the user's hand-over: it needs no new step, because the later feature's own Verifier already proves its own Scenarios. → D-adopt-sdd-ideas.2 rewritten
- **SR1-F5** (opencode reviewers keep edit tools against Q7). The agent could not verify a path-scoped `edit` rule from the docs and cannot run an opencode reviewer session here. Decided under the user's hand-over: keep D-adopt-sdd-ideas.30, make D-adopt-sdd-ideas.7 say so, defer the path-scoped rule, and log the omp assumption. → D-adopt-sdd-ideas.7 rewritten
- **SR1-F6** (`TOOLS-02.S1` needs opencode on PATH). Accepted by the agent under the user's hand-over: the Given names an existing config directory. No Decision changed.
- **SR1-F7** (one test proving two Scenarios contradicts `CONTEXT.md`). Options: correct the Relationship to "within its Spec", or drop the same-text rule. The agent took the removal under the user's hand-over. → D-adopt-sdd-ideas.25 rewritten
- **SR1-F8** (stale bookkeeping). Accepted by the agent under the user's hand-over. No Decision changed.

### Change Review CR1 grill (2026-12-10)
- **CR1-F1 and CR1-F3** (old drift still blocks through the per-feature run; `--all --since` calls a break pre-existing when the Change made it by editing a spec). The agent confirmed both in the code and had no evidence against them. Options: (a) decide "pre-existing" from the base commit's specs and tests, and narrow the per-feature run; (b) narrow D-adopt-sdd-ideas.14 and record the limit; (c) accept F3 only; (d) reject both. Recommended (a). Answer: none of them; the user said "this all is becoming much more complicated than what it should be, is there a way to simplify the validate_scenarios?". The agent then offered: (a) `--all` fails on any missing or drifted test, with no base comparison and no pre-existing warning, removing `base_claims`, the sorting logic and criterion DRIFT-02; (b) keep the rule and fix it by reading the base's specs and tests; (c) keep the code and record its limits. Recommended (a), which removes code and a concept; its cost is that an existing break must be fixed before any feature passes. Answer: (a). → D-adopt-sdd-ideas.14 and .31 rewritten
- **CR1-F2** (an unresolvable `--since` ref turns every break into a warning). Settled by the answer to CR1-F1 and CR1-F3: the base comparison is removed. No separate question was asked.
- **CR1-F3**: see the entry for CR1-F1 and CR1-F3 above.
- **CR1-F4** (the "no longer applies" rule makes the earlier spec fail `validate_spec.py`). The agent confirmed both lines and had no evidence against the Finding. Options: (a) remove the rule, so a criterion whose Scenarios are all retired keeps its text; (b) prescribe a sentence form that keeps SHALL; (c) have `validate_spec.py` skip the SHALL check for such a criterion; (d) reject. Recommended (a), which removes a rule nobody asked for. Answer: (a). → D-adopt-sdd-ideas.17 rewritten
- **CR1-F5** (the Verifier's `validate_tasks.py` defect does not occur in the real flow). The agent ran the reviewer's deciding case on fixture `base` with DEMO-01.S1 marked retired: `validate_tasks.py` exits 0. Options: (a) accept and drop the item, no code change; (b) reject and teach `validate_tasks.py` about `retired`. Recommended (a). Answer: (a). No Decision changed.

### Verifier round 4 follow-up (2026-12-11)
- Verifier rounds 2, 3 and 4 each returned FAIL although every live Scenario passed. Rounds 2 and 3 each found one surviving mutant in the `--all` branch; fix Tickets K9 and K10 added a Scenario and a test for each. Round 4 swept every line the Change added with 54 mutants; 8 survived. Three of them break behavior a criterion states (two gaps: `--all` on a feature with two `test` Scenarios, DRIFT-01; `validate_state.py` accepting a report that has the Verifier line, VERI-01). Five break behavior no criterion states (`--all --no-missing`, the usage error for `--all` with a feature, a test claiming an `inspect` Scenario, and two cases that change only the number of error lines).
- The agent put the conflict to the user: `validate.md` makes every surviving mutant a fix Task, while D-prevent-overengineering.40 allows a test only for a Scenario, so each round adds Scenarios nobody asked for. Options: (a) fix the two gaps a criterion covers, accept the five other survivors, and write into `validate.md` that a surviving mutant is a gap only when it breaks behavior a criterion states; (b) fix all eight, with about six new Scenarios; (c) accept all eight and close as is. Recommended (a). The user first asked what `--all` is for; the agent explained it and what it had cost and caught so far. Answer: "I accept your recommendation", so (a). → D-adopt-sdd-ideas.34

### Verifier round 5 follow-up (2026-12-11)
- Round 5 injected 60 mutants. The three round 4 survivors on stated behavior were killed; the five accepted ones still survive. Four new survivors break behavior a criterion's sentence states but none of its Scenarios covers: a report with a different Verifier line (VERI-01), the SonarQube tools being kept (TOOLS-01), a test claiming a retired Scenario under `--all` (XSPEC-02), and "every" Kiro steering file tested with one file (INTEROP-01).
- The agent told the user that it had asked each Verifier round for more mutants than `validate.md` prescribes (1 to 3 on a standard feature, 5 or more on critical paths; the rounds ran 27, 22, 30, 54 and 60), and that the loop would not converge at that depth. Options: (a) one last fix Ticket (tighten two existing tests, add a Scenario and test for the other two gaps), then verify at the depth `validate.md` prescribes; (b) narrow the four criteria to what their Scenarios say and verify at that depth; (c) fix nothing more and verify at that depth. Recommended (a). Answer: (a). No Decision changed.

## Decisions

### D-adopt-sdd-ideas.1 · One feature for the ten items
- **Choice**: items 1 to 10 are planned as one Large feature, `adopt-sdd-ideas`, with one spec and this Grilling Record. Each item becomes one or more Tickets.
- **Reason**: The items touch the same files (`agents/spec-reviewer.md`, `references/review.md`, `references/standards.md`, the validators), so one plan avoids ten overlapping reviews, and Tickets still give each item its own demoable slice.
- **Trade-off**: One large plan: a problem found in one item can hold up the review and approval of all ten.
- **Binds**: feature · **Decided by**: user

### D-adopt-sdd-ideas.2 · Earlier Scenarios are rewritten in place
- **Choice**: a later feature that changes or retires a Scenario owned by an earlier feature rewrites that Scenario in the earlier feature's `spec.md` and adds a `Changed` line naming the later feature and the reason, as Decisions are rewritten (D-grill-in-spec-driven.15). A retired Scenario is rewritten to say it no longer applies; the validators skip it. Tests keep the same Scenario ID. This holds for `test` Scenarios. An earlier `inspect` Scenario is never rewritten in place: the later feature retires it and states the new behavior as a Scenario of its own, which its own Verifier proves.
- **Reason**: It reuses the rule Decisions already follow (D-grill-in-spec-driven.15), needs only small validator changes, and keeps every spec showing its current promise. OpenSpec-style living specs stay open as a later feature.
- **Trade-off**: An old spec no longer shows exactly what its own feature built; the `Changed` line points to git for that. There is still no per-capability view of current behavior as OpenSpec has.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-08 by adopt-sdd-ideas (spec-review-1 SR1-F4): an earlier `inspect` Scenario is retired and restated, not rewritten, because nothing re-reads its old PASS row. Decided by the agent under the user's hand-over of the remaining Findings.

### D-adopt-sdd-ideas.3 · `**Proof**: retired` marks a retired Scenario
- **Choice**: a retired Scenario keeps its Given/When/Then text, its proof line becomes `**Proof**: retired`, and a `Changed` line follows it. The validators require no proof for a retired Scenario, and a test that claims a retired Scenario ID fails.
- **Reason**: It extends the `**Proof**:` line `scenarios_lib.py:35` already parses, keeps the old promise readable where it was made, and names a test left claiming a retired Scenario instead of reporting an anonymous unknown ID.
- **Trade-off**: Retired Scenarios stay in their specs, so specs keep growing.
- **Binds**: project · **Decided by**: user

### D-adopt-sdd-ideas.4 · Cross-spec changes are declared in the plan and applied by a Task
- **Choice**: a feature that changes or retires another feature's Scenario lists it in its own `spec.md` under `## Changes to Earlier Specs`, one row per Scenario with the ID, the new text or `retired`, and the reason. D-fit-smaller-models.11 makes one exception: that feature retires all the `inspect` Scenarios about skill text of each earlier feature in one row per feature. The Spec Reviewer judges that section. During Execute, one Task rewrites the earlier `spec.md` with the `Changed` line and updates or removes the affected tests in the same commit.
- **Reason**: The change stays inside the plan the human reviews, nothing is edited before Execution Approval (ADR 0001), and the spec text and its tests change together in one commit, so no validator is ever red in between.
- **Trade-off**: A new spec section to write and review, and a later feature edits a file another feature owns.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-15 by fit-smaller-models (grill Q9): records the bulk exception the user chose for `fit-smaller-models`. The rule itself is unchanged.

### D-adopt-sdd-ideas.5 · The Verifier checks every feature's `test` Scenarios
- **Choice**: `validate_scenarios.py` gains an `--all` mode that checks the `test` Scenarios of every feature in `.specs/features/`: each has its test and the test's text has not drifted. The completion gate, `validate_state.py`, runs it whenever a feature is checked for completion (D-fit-smaller-models.9). No `/drift-report` command is added, and `inspect` Scenarios are still not re-checked on later Changes (D-grill-in-spec-driven.38 stands).
- **Reason**: A deterministic, cheap check catches cross-feature regressions of `test` Scenarios on every Change. The user chose not to add a model-run drift report.
- **Trade-off**: `inspect` Scenarios can drift unseen on later Changes, as before, and every Verifier run checks every feature.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-15 by fit-smaller-models (grill Q8): the check moved from the Verifier's instructions into the completion gate, because the trial's Verifier waived it.

### D-adopt-sdd-ideas.6 · No same-agent Verifier
- **Choice**: when no sub-agent can be started, Execute stops, says independent verification cannot run, and leaves the feature not done. The standalone fallback in `SKILL.md` and `sub-agents.md` is removed. `validate_state.py` fails a `validation.md` that lacks the `**Verifier**: independent sub-agent` line.
- **Reason**: Claude Code, opencode and omp all start sub-agents, so author ≠ verifier can hold without exception.
- **Trade-off**: A session whose sub-agent tool fails cannot finish a feature. The `validate_state.py` check trusts the Verifier's own line, so it catches a skipped step, not a false one.
- **Binds**: project · **Decided by**: user

### D-adopt-sdd-ideas.7 · Reviewers lose the tools they never need
- **Choice**: `render-adapters.js` renders both reviewer agents, without the tool that starts sub-agents on Claude Code and opencode, and without file-editing tools (Edit, notebook editing) on Claude Code. On opencode the reviewers keep their edit tool, because its `edit` permission also covers writing the report (D-adopt-sdd-ideas.30). Read, Grep, Glob, Bash and Write stay, and the change-reviewer keeps the SonarQube MCP tools. The read-only prompt rule and the post-review `git status` check stay, because Bash can still write.
- **Reason**: It closes the realistic accidents (an Edit to the plan, a reviewer starting sub-agents) at low cost, and keeps the reviewers able to re-run graphify searches as Claims (`agents/spec-reviewer.md:50`).
- **Trade-off**: Bash can still write files, so isolation is partial and the prompt rule and `git status` check stay. Two harness syntaxes must be maintained in `render-adapters.js`.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-08 by adopt-sdd-ideas (spec-review-1 SR1-F5): the Choice now says opencode reviewers keep their edit tool. Decided by the agent under the user's hand-over of the remaining Findings.

### D-adopt-sdd-ideas.8 · Both reviews open with the reviewer's own summary
- **Choice**: a Spec Review report opens with "What this plan proposes" and "How the existing system works, according to this plan", 2 to 5 sentences each, before its Findings; a Change Review report opens with "What this Change does". When the human finds the summary wrong, that is recorded as a Finding against the plan (it can be misread) and gets a Disposition like any other.
- **Reason**: A misread plan or Change shows up before anyone trusts the Findings built on that reading, as EGM's Comprehension reviewer intends.
- **Trade-off**: A few more lines in every report, and the human has to read and judge the summary.
- **Binds**: project · **Decided by**: user

### D-adopt-sdd-ideas.9 · Optional `## Unchanged Behavior` section
- **Choice**: every spec template, Small included, offers an optional `## Unchanged Behavior` section of EARS criteria in the form "WHEN [condition] THE system SHALL CONTINUE TO [existing behavior]", each with an ID, Scenarios and proof types like any criterion. The section appears only when the grill settled such a behavior. `diagnosing-bugs` hands Specify, with the repro and root cause, only the behaviors its diagnosis showed the fix could break, each with a concrete case; each one becomes a grill question and never a criterion by default.
- **Reason**: behavior that must keep working gets a named home the grill and the reviewer can point to, and `validate_spec.py` already accepts its criteria because they contain SHALL.
- **Trade-off**: the section is optional, so a bug fix can still leave it out; a behavior the diagnosis did not see at risk is not listed.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-08 by adopt-sdd-ideas (re-grill after prevent-overengineering): the hand-off went from "a list of candidate unchanged behaviors" to behaviors with a concrete case that become grill questions, and the section appears only with content (D-prevent-overengineering.2, .5, .25).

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
- **Choice**: `specify.md` defines two requirement-set checks: two criteria that conflict, and behavior the criteria allow or forbid that the user would find surprising. Specify runs them in its closure gate, and the Spec Reviewer runs them under Verification. A conflict is raised naming the criteria involved and is resolved by changing or removing a criterion. A surprising behavior is raised only as a question that names the concrete case (in a review, a Thought Partnership Finding); the user decides whether it becomes a criterion. A criterion that reads two ways is already checked in both places, and a situation no criterion covers follows D-prevent-overengineering.34, so neither is part of this list.
- **Reason**: nothing checks conflicts or surprising consequences today; Specify catches most of them cheaply during the grill, the Spec Reviewer is the independent second look, and one list keeps the two from drifting.
- **Trade-off**: the checks are model judgment, not Kiro's solver, and the surprising-behavior check can cost the user a question for a case that turns out not to matter.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-08 by adopt-sdd-ideas (re-grill after prevent-overengineering, Q18): the list went from four checks to two; "reads two ways" was already covered, and "a situation no criterion covers" was removed by D-prevent-overengineering.34.

### D-adopt-sdd-ideas.13 · Checkable contests and ESCALATE in review grills
- **Choice**: while grilling a Finding, the agent disputes it only with evidence the reviewer could have read (`file:line`, command output). A disagreement that rests on knowledge outside the repository is marked `ESCALATE: <what only the human knows>` and put to the human without arguing either side. The Finding's `**Grill notes**:` line records whether it was a contest or an escalation.
- **Reason**: The agent usually wrote the plan under review; requiring checkable evidence limits its bias, and ESCALATE stops it arguing facts it cannot know.
- **Trade-off**: Grill notes carry more structure, and the agent may escalate where it could have dug further.
- **Binds**: project · **Decided by**: user

### D-adopt-sdd-ideas.14 · `--all` fails on any break
- **Choice**: `validate_scenarios.py --all` fails on every `test` Scenario, in any feature, whose test is missing or drifted, whenever the break happened. There is no comparison with the base commit and no pre-existing warning. Each failure is a failed verification item, which the user decides before any fix is planned (D-fit-smaller-models.23).
- **Reason**: sorting breaks into "made by this Change" and "older than the base" drew a Finding in the Spec Review, a defect from the Verifier and three Findings in the Change Review; a check that fails on any break is one a reader can predict, and drift already blocked every per-feature run.
- **Trade-off**: a repository with an existing broken test must fix it before any feature passes verification.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-10 by adopt-sdd-ideas (change-review-1 CR1-F1, CR1-F2, CR1-F3): "blocks only on breaks the Change made, older ones warn" became "fails on any break". The user asked for the simpler rule.
- **Changed**: 2026-12-15 by fit-smaller-models (grill Q20): failures no longer become fix Tasks at once; they are written down and decided by the user one by one.

### D-adopt-sdd-ideas.15 · A mistyped proof type fails the spec gate (no longer applies)
- **Choice**: this Decision no longer applies. A `**Proof**:` line with an unknown value is treated as it is today: the line is ignored and the Scenario counts as `test`, so the check for a missing test reports that Scenario.
- **Reason**: the guard was the agent's own default from the old sweep and names no Need (D-prevent-overengineering.2); the mistake already surfaces as a missing test.
- **Trade-off**: the error names a missing test, not the typo.
- **Binds**: project · **Decided by**: agent (listed in the re-grill assessment of 2026-12-03, not objected to)
- **Changed**: 2026-12-03 by adopt-sdd-ideas (re-grill after prevent-overengineering): the guard was dropped because it names no Need.

### D-adopt-sdd-ideas.16 · A retired Scenario returns only through a later plan
- **Choice**: a retired Scenario becomes `test` or `inspect` again only through a `## Changes to Earlier Specs` row of a later feature, applied the same way with a `Changed` line.
- **Reason**: retiring and reviving are the same kind of cross-spec change, so they follow one route the reviewer sees.
- **Trade-off**: reviving a Scenario retired by mistake needs a planned feature.
- **Binds**: project · **Decided by**: agent (listed at the shared-understanding check, not objected to)

### D-adopt-sdd-ideas.17 · Cross-spec changes cover criteria too
- **Choice**: `## Changes to Earlier Specs` also lists changes to an earlier criterion's text. A criterion whose Scenarios are all retired keeps its text: the retired Scenarios and their `Changed` lines say it no longer holds.
- **Reason**: a Scenario rewritten under an unchanged criterion would contradict it; a fully retired criterion needs no rewrite, and rewriting it to "no longer applies" made the spec fail `validate_spec.py`, which requires SHALL in every criterion.
- **Trade-off**: a reader sees the old sentence of a dead criterion and learns it is dead only from the Scenarios below it.
- **Binds**: project · **Decided by**: agent (listed at the shared-understanding check, not objected to)
- **Changed**: 2026-12-10 by adopt-sdd-ideas (change-review-1 CR1-F4): the rule that a fully retired criterion is rewritten to say it no longer applies was removed, by the user's choice.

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

### D-adopt-sdd-ideas.21 · Implicit-requirement sweep for this feature (no longer applies)
- **Choice**: this Decision no longer applies. The implicit-requirement dimensions are a written risk check (D-prevent-overengineering.5), so the spec carries no sweep table and no `N/A` rows. The outcomes that are Decisions of their own stand where they are: D-adopt-sdd-ideas.16 to .20.
- **Reason**: the form this Decision filled in was removed.
- **Trade-off**: none: nothing it listed is lost.
- **Binds**: feature · **Decided by**: agent (listed in the re-grill assessment of 2026-12-03, not objected to)
- **Changed**: 2026-12-03 by adopt-sdd-ideas (re-grill after prevent-overengineering): the sweep table was replaced by the private risk check.
- **Changed**: 2026-12-22 by fit-smaller-models (spec-review-3 SR3-F13): the risk check is written into the Grilling Record (D-prevent-overengineering.5) and is no longer called private.

### D-adopt-sdd-ideas.22 · The Core is keeping Scenarios true and proven
- **Choice**: the Core of this feature is the part that keeps Scenarios true and proven: a later feature changes or retires an earlier Scenario, every feature's `test` Scenarios are checked on every Change, and only an independent Verifier passes a Change (items 4, 5 and 2). Every other item is Periphery and is still built.
- **Reason**: it is the "more reliable" half of the purpose and the only part with code interfaces and with choices that are costly to undo: the `retired` marker and how Scenario IDs work across features.
- **Trade-off**: the items that make the Spec say what the user wants (reviewer summaries, conflicting criteria, unchanged behavior, review grills) get one line each in the design and no structure of their own.
- **Binds**: feature · **Decided by**: user

### D-adopt-sdd-ideas.23 · A test proves the Scenario whose ID and text it carries
- **Choice**: Scenario IDs stay local to their feature. The validators' index keeps every feature's Scenario for an ID, and a test proves the Scenario whose ID and Given/When/Then text it carries. A test whose text matches no Scenario of that ID is reported as drifted, as today.
- **Reason**: REV-01.S1 to REV-06.S1 already exist in two features, and with first-feature-wins a correct test can be reported as drifted and a missing test can count as proven; the test already carries the text, so no rename and no new rule for spec authors is needed.
- **Trade-off**: an ID alone no longer names one Scenario across the repository; a reader needs the feature as well.
- **Binds**: project · **Decided by**: user

### D-adopt-sdd-ideas.24 · This feature is Large scope
- **Choice**: `adopt-sdd-ideas` is planned at Large scope, confirmed by the user as the last question of the re-grill.
- **Reason**: it changes five scripts, the agent renderer, both reviewer agents and about ten prompt files, with roughly 28 criteria; nothing in it is a new domain.
- **Trade-off**: the Periphery items ride through a Large plan's review and task breakdown although each is small.
- **Binds**: feature · **Decided by**: user

### D-adopt-sdd-ideas.25 · A retired claim is matched by text
- **Choice**: a test fails for claiming a retired Scenario only when its text matches the retired one. The case of two features defining a Scenario with the same ID and the same text is left undecided until it occurs.
- **Reason**: it follows from D-adopt-sdd-ideas.23 with no extra rule: the text decides which Scenario a test proves.
- **Trade-off**: the validator's behavior for a Scenario copied word for word into two features is not specified.
- **Binds**: project · **Decided by**: agent (listed at the re-grill's shared-understanding check, not objected to)
- **Changed**: 2026-12-08 by adopt-sdd-ideas (spec-review-1 SR1-F7): the rule that one test proves both same-text Scenarios was dropped; it contradicted a `CONTEXT.md` Relationship and nobody asked for it.

### D-adopt-sdd-ideas.26 · Reviewer summaries come before the dimension table
- **Choice**: the summary sections of D-adopt-sdd-ideas.8 sit at the top of a review report, before the dimension table.
- **Reason**: the reader sees how the reviewer read the plan before any count of Findings.
- **Trade-off**: none: it only fixes a position.
- **Binds**: project · **Decided by**: agent (listed at the re-grill's shared-understanding check, not objected to)

### D-adopt-sdd-ideas.27 · The stale GRILL-10.S1 is left for a later feature
- **Choice**: this feature does not retire `integrate-skills` Scenario GRILL-10.S1, which `prevent-overengineering` made untrue. It is an Out of Scope row with reason `deferred`.
- **Reason**: retiring it needs the mechanism this feature builds, and nobody asked for the cleanup here.
- **Trade-off**: that Scenario keeps a PASS row that no longer holds until a later feature retires it.
- **Binds**: feature · **Decided by**: agent (listed at the re-grill's shared-understanding check, not objected to)

## Design

### D-adopt-sdd-ideas.28 · The Core lives in the three existing scripts
- **Choice**: the Core is held by `skills/spec-driven/scripts/scenarios_lib.py` (the `retired` proof type and the index that keeps every feature's Scenario for an ID), `validate_scenarios.py` (matching by ID and text, the retired rules, `--all` with `--since`) and `validate_state.py` (the independent-Verifier line). No new module is added.
- **Reason**: each change extends a function that already does that job, and the index, the matching and the missing-proof check change together.
- **Trade-off**: `validate_scenarios.py` grows, and its per-feature and cross-feature modes share one `run` path.
- **Binds**: feature · **Decided by**: user

### D-adopt-sdd-ideas.29 · Claude Code reviewers get a `disallowedTools` line
- **Choice**: `render-adapters.js` writes `disallowedTools: Edit, NotebookEdit, Agent` into the frontmatter of every Claude Code agent it renders from `agents/`. It is one constant in the renderer, not a key in each agent source.
- **Reason**: Claude Code's subagent frontmatter accepts `disallowedTools`, a denylist applied to the inherited tools, so Read, Grep, Glob, Bash, Write and the SonarQube MCP tools stay without being listed (https://code.claude.com/docs/en/sub-agents, read 2026-12-08). Both agents in `agents/` are reviewers and need the same limits.
- **Trade-off**: an agent added to `agents/` later that needs Edit has to change the renderer.
- **Binds**: feature · **Decided by**: agent

### D-adopt-sdd-ideas.30 · opencode reviewers are denied sub-agents only
- **Choice**: `render-adapters.js` writes a `permissions` list into each opencode agent that denies the `subagent` action. It does not deny `edit`: in opencode that action covers the edit, write and patch tools together, and the reviewer needs to write its report. File edits stay limited by the prompt rule there (D-adopt-sdd-ideas.20).
- **Reason**: opencode v2.4.6 is installed here, and its agent docs give `permissions` as a list of `action`, `resource`, `effect` rules, with `edit` covering write (https://opencode.ai/docs/agents/, read 2026-12-08).
- **Trade-off**: on opencode a reviewer can still edit files with its edit tool; only the prompt rule and the post-review `git status` check guard that.
- **Binds**: feature · **Decided by**: agent

### D-adopt-sdd-ideas.31 · `--since` decides by what the base commit held (no longer applies)
- **Choice**: this Decision no longer applies. `--all` makes no comparison with the base commit (D-adopt-sdd-ideas.14). `--since` keeps only the job it had before this feature: flagging a touched test that claims no Scenario.
- **Reason**: the rule it implemented was removed.
- **Trade-off**: none: nothing else depended on it.
- **Binds**: feature · **Decided by**: agent
- **Changed**: 2026-12-08 by adopt-sdd-ideas (spec-review-1 SR1-F3): drifted tests follow the same rule as missing ones, and the base is compared by ID and text, not by ID alone.
- **Changed**: 2026-12-10 by adopt-sdd-ideas (change-review-1 CR1-F1, CR1-F2, CR1-F3): the base comparison was removed with the pre-existing rule.

### D-adopt-sdd-ideas.32 · OpenSpec baselines come from the change's `specs/` folders
- **Choice**: when the target of a Spec Review is a folder under `openspec/changes/`, `prep_review.py` lists, for every `specs/<capability>/` folder inside it, `openspec/specs/<capability>/spec.md` when that file exists, and names the capability as new when it does not.
- **Reason**: that is where OpenSpec keeps deltas and current specs (`docs/research/sdd-comparison.md` section 3.3).
- **Trade-off**: a team that moved OpenSpec's folders gets no baselines listed.
- **Binds**: feature · **Decided by**: agent

### D-adopt-sdd-ideas.33 · `## Unchanged Behavior` is parsed like `## Edge Cases`
- **Choice**: `parse_spec` in `scenarios_lib.py` reads criteria under a `## Unchanged Behavior` heading the way it reads `## Edge Cases`, so every existing check applies to them.
- **Reason**: today a criterion under an unknown heading is not parsed at all, so it could lack a Scenario unnoticed (checked on 2026-12-08 with a fixture spec).
- **Trade-off**: none: one heading name joins an existing pattern.
- **Binds**: feature · **Decided by**: agent

## Review

### D-adopt-sdd-ideas.34 · A surviving mutant is a gap only for behavior a criterion states
- **Choice**: in the Verifier's discrimination sensor, a surviving mutant is a gap, and so a failed verification item the user decides (D-fit-smaller-models.23), only when it breaks behavior an Acceptance Criterion of the Spec states. A survivor on behavior no criterion states is listed in `validation.md` as unproven behavior and does not fail verification. For this feature, the five such survivors of Verifier round 4 are accepted as unproven.
- **Reason**: a test exists only to prove a Scenario (D-prevent-overengineering.40); treating every survivor as a gap added Scenarios nobody asked for in three rounds running.
- **Trade-off**: behavior the code has but no criterion names stays untested, and a regression in it is caught by nothing.
- **Binds**: project · **Decided by**: user
- **Changed**: 2026-12-15 by fit-smaller-models (grill Q20): a gap no longer becomes a fix Task at once; the user decides each failed item first.

## Consequences

- spec-driven's `specify.md` gains the `## Changes to Earlier Specs` and `## Unchanged Behavior` sections and the requirement-set checks; `implement.md` gains the cross-spec Task; `standards.md` gains property-based tests as proofs and the Kiro and OpenSpec standard sources; `review.md` gains checkable contests and ESCALATE; `finding-format.md` gains the reviewer summaries; `validate.md`, `sub-agents.md` and `SKILL.md` lose the same-agent Verifier fallback and gain the `--all` check.
- `scenarios_lib.py`, `validate_scenarios.py`, `validate_state.py` and `prep_review.py` change; `tests/` gains tests for each, including a first `tests/test_validate_state.py`.
- `render-adapters.js` writes tool limits into both reviewer agents; both reviewer agents open with a summary and run the requirement-set checks (spec-reviewer).
- `tdd` and `diagnosing-bugs` change; `README.md` reflects the new rules. `CONTEXT.md` already holds `retired`, the OpenSpec "change" note and the rule that a Scenario changes only in the Spec that owns it, written during the re-grill.
- `scenarios_lib.py` keeps every feature's Scenario for an ID, and a test proves the one whose text it carries (D-adopt-sdd-ideas.23).
- Off-limits from now on: a same-agent Verifier; editing another feature's spec outside a declared `## Changes to Earlier Specs` row and its Task; a test that claims a retired Scenario.

## Related

- Spec: `.specs/features/adopt-sdd-ideas/spec.md`
- Reviews: `.specs/features/adopt-sdd-ideas/spec-review-1.md` (SR1; changed D-adopt-sdd-ideas.2, .7, .25 and .31), `.specs/features/adopt-sdd-ideas/change-review-1.md` (CR1; changed D-adopt-sdd-ideas.14, .17 and .31), `.specs/features/adopt-sdd-ideas/validation.md` (Verifier round 4; added D-adopt-sdd-ideas.34)
- Terms, relationships and rules added or changed in `CONTEXT.md`: Proof type (`retired`), Change (the OpenSpec note), and the rule that a Scenario changes only in the Spec that owns it; written on 2026-12-03
- Other records and legacy decision sources this one builds on: D-grill-in-spec-driven.15, .20, .38, .42, .43 in `.specs/decisions/grill-in-spec-driven.md`; D-prevent-overengineering.1, .2, .5, .19, .24, .25, .26, .34, .40, .42 in `.specs/decisions/prevent-overengineering.md`; `docs/adr/0001` to `0003`
- Source of the ten items: `docs/research/sdd-comparison.md` section 7
- Outside sources Design used: https://code.claude.com/docs/en/sub-agents and https://opencode.ai/docs/agents/, both read 2026-12-08
