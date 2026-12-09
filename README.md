# code-environment

Personal Claude Code skills, agents and hooks, kept here as the source of
truth and pushed into `~/.claude/` (and `~/.config/opencode/`) with
`install.sh`.

## Install / upgrade

```bash
git pull
./install.sh
```

Safe to re-run: skill, agent and hook files are always overwritten with the
repo's copy; `settings.json` and `opencode.json` entries are only added if
missing (never duplicated).

`install.sh`:
- removes installed copies of the skills this repo has retired (the names
  are in `RETIRED_SKILLS` at the top of `install.sh`). `~/.claude/skills/` is
  shared with other sources, so a folder is deleted only when it is not a
  symlink and its `SKILL.md` holds the text this repo shipped under that
  name. Anything else is left alone and reported as
  `skipped <name>: not installed by this repo`
- copies every `skills/<name>/` folder that has a `SKILL.md` into
  `~/.claude/skills/<name>/`
- renders `agents/*.md` (harness-neutral sources) through
  `render-adapters.js` into `~/.claude/agents/` (Claude Code; omp reads them
  too) and, when opencode is installed, into `~/.config/opencode/agents/`
- turns the human-only `spec-review` and `code-review` skills into opencode
  commands and denies opencode's model loading them as skills
  (`permission.skill` in `opencode.json`)
- installs graphify (`uv tool install graphifyy`) if it is missing
- warns when `fd` is not on PATH (it does not install it)
- copies every file in `hooks/` into `~/.claude/hooks/`
- adds caveman's `SessionStart`/`UserPromptSubmit` hooks and `statusLine`
  to `~/.claude/settings.json` (backing it up once, on first run, to
  `settings.json.bak`)

`CLAUDE_CONFIG_DIR` and `OPENCODE_CONFIG_DIR` override the target
directories. Edit the repo sources, never the rendered files.

## Layout

```
skills/<name>/SKILL.md   one skill per folder, one level deep
agents/<name>.md         harness-neutral agent sources (rendered by install.sh)
hooks/                   caveman's hook scripts (flat — see below)
render-adapters.js       per-harness rendering of agents and commands
tests/                   unittest suite for the scripts and install.sh
CONTEXT.md               domain model of the spec-driven workflow: terms, relationships, rules
.specs/decisions/        Grilling Records: the Decisions behind it, with summary.md as index
.specs/features/         this repo's own specs, designs, tasks and review reports
docs/adr/                legacy decisions (0001-0003): still read, never written again
install.sh
```

Skills must sit exactly one level under `skills/` (`skills/<name>/SKILL.md`)
— that's what Claude Code, opencode and `omp` scan for.

`hooks/` must stay flat: `caveman-config.js` locates the caveman skill via
a relative path (`../skills/caveman/SKILL.md`), so `hooks/` and `skills/`
have to remain siblings.

## Spec-driven workflow and reviews

`spec-driven` is the only way an agent builds code here. Every Change, a
one-line bug fix included, goes through the same flow:

```
Specify (grill) → Design (Medium+) → Tasks + Tickets → /spec-review → Dispositions
  → ["publish tickets"] → Execution Approval → Execute (tdd) → Verifier → /code-review
```

1. **Specify is a grill**, run by the rules of
   [`grilling`](skills/grilling/SKILL.md). Before the first question the
   agent reads `CONTEXT.md`, the domain model, and the Decisions and Repo
   Standards that bind the work, and searches the codebase with graphify for
   an existing equivalent. The grill settles the purpose first, then asks
   only what matters: what bears on the purpose, hard-to-reverse decisions,
   and ideas that serve the purpose at the same or lower cost. Its questions
   model the domain; menial branches become one-line defaults the user can
   override. It asks one question per turn, each with concrete options and
   the simplest option recommended ("you decide" and "decide the rest" are
   the two shortcuts). Every answer goes into a Grilling Record as it goes,
   and every settled term, relationship or rule into `CONTEXT.md`. The last
   question is the scope (Small, Medium, Large or Complex): the agent
   proposes it and the user confirms it. At shared understanding it writes
   `spec.md`: the purpose and the core in the Problem Statement, and
   acceptance criteria with Gherkin Scenarios. Scenarios, not tests, are the
   contract.
2. **Design** is required at Medium scope and above. It maps the core, the
   part of the feature that answers its purpose, to modules with the user,
   and describes the feature through three structures: modules, components
   and connectors, and allocation. The weight is Middle Out: the core gets
   typed public interfaces, explicit connectors and a stated coupling
   direction, and each peripheral part gets one typed line. Its Decisions go
   into the feature's Grilling Record, and `design.md` links to them.
3. **Tasks and Tickets, at every scope.** `tasks.md` is always written. The
   Spec is sliced into Tickets of about one day each, demoable on their own,
   and each Ticket is cut into atomic Tasks, one commit per Task. A Small
   change gets one Ticket.
4. **The human runs `/spec-review`.** The `spec-reviewer` agent judges the
   finished plan before anything is built: Redundant Features, risky
   approaches, weak proposed tests, whether the spec matches its Grilling
   Record and keeps to `CONTEXT.md`, and, in its Simplicity dimension,
   anything no need requires, which it recommends removing. A Finding that
   adds something cites a need or a concrete failure case.
5. **Dispositions.** The human accepts or rejects each Finding. An accepted
   Finding changes the plan, and a Decision it changes is rewritten in place
   in its record with a `Changed` line.
6. **"publish tickets" (optional).** On that explicit request, and only once
   the latest Spec Review's Findings all have Dispositions, the Tickets are
   published to the issue tracker that `setup-spec-driven` configured. Each
   tracker ID is written back into `tasks.md`, and a published Ticket is
   never created twice. Publishing does not start the build.
7. **Execution Approval.** Nothing is built until the human explicitly says
   to execute. Agreeing to a spec, a design or a task list along the way
   authorizes nothing.
8. **Execute runs the `tdd` loop per Task.** For each Scenario proven by a
   test: write the test, see it fail, then write the code that makes it
   pass. Every test proves the behaviour one Scenario names through real
   code and fakes only what lies outside that behaviour
   ([`mocking.md`](skills/tdd/mocking.md)). Each Task passes its gate and
   gets one atomic Conventional Commit.
9. **The Verifier runs automatically after the last Task.** It is always a
   separate sub-agent, never the agent that wrote the code. When no
   sub-agent can be started, Execute stops, says that independent
   verification cannot run, and the feature stays not done; the completion
   gate `validate_state.py` fails a `validation.md` without the line
   `**Verifier**: independent sub-agent`. The Verifier checks every Scenario
   against the built Change and runs a discrimination sensor on the tests. A
   Scenario marked `**Proof**: inspect` (a prompt, configuration,
   infrastructure code) has no test: the Verifier reads the final files and
   records one PASS row with `file:line` evidence for it in `validation.md`.
   It also runs the cross-feature check,
   `validate_scenarios.py --all --since <base>`, which checks the `test`
   Scenarios of every feature under `.specs/features/`, so a Change cannot
   break another feature's proof unnoticed. A test that is missing or whose
   Scenario text drifted is an error when a test at the base carried that
   Scenario's ID and text, and a warning when the break is older than the
   base. Gaps
   and errors come back as Tasks in one fix Ticket per round; warnings are
   listed in `validation.md`.
10. **The human runs `/code-review`.** The `change-reviewer` agent judges
    the built Change like a staff engineer, with graphify and SonarQube
    evidence, checks it against the active Decisions, and, in its Simplicity
    dimension, flags code the Change adds that no need requires. The agent
    only says the review is available. It never starts it.

A later feature can change or retire a Scenario that an earlier feature
owns. Its spec declares each change in a `## Changes to Earlier Specs`
section, so the Spec Review judges it with the rest of the plan, and one
Task per earlier spec applies it in one commit together with the test
changes. A retired Scenario keeps its text and its proof line becomes
`**Proof**: retired`: it needs no test and no `validation.md` row, and
`validate_scenarios.py` fails a test that still carries its ID and text.

Both reviewers are tool-limited as far as each harness allows. In Claude
Code the rendered agents carry `disallowedTools: Edit, NotebookEdit, Agent`:
a reviewer cannot edit a file or start a sub-agent, and it writes its report
with Write. In opencode the rendered agents are denied the `subagent` action
only. They keep their edit tool, which there also writes the report, so the
rule that a reviewer writes nothing but its report stays in the prompt.

Every addition to a plan or a Change names the need it serves: something
the user stated, or something an existing criterion, Repo Standard or
active Decision requires. Only a human starts a review. Terms are defined
in [CONTEXT.md](CONTEXT.md).

No other skill builds code. `diagnosing-bugs` ends at a confirmed root cause
and hands the repro, the root cause, the seam and the behaviors the fix
could break to Specify.
`prototype` keeps the prototype on a throwaway branch and hands its verdict
to Specify. `/grill-with-docs` and `/improve-codebase-architecture` end with
a Grilling Record.

### Decisions live in `.specs/decisions/`

Every grilling session writes one Grilling Record,
`.specs/decisions/<slug>.md`: the context, every question with its options
and the answer, and the Decisions that came out of it, each with its choice,
reason and trade-off. `.specs/decisions/summary.md` is the index, one row
per finished record. A record is `draft` while its grill runs and `active`
once it is finished. Decision IDs look like `D-<slug>.3`.

A Decision that changes is rewritten in place with a `Changed` line; git
keeps the old text. Skills that need the Decisions (spec-driven's phases,
both reviewers, `tdd`, `diagnosing-bugs`, `improve-codebase-architecture`,
`domain-modeling`) all find them through one read rule,
[`skills/spec-driven/references/decisions.md`](skills/spec-driven/references/decisions.md).

Older decision logs are legacy decision sources. A `docs/adr/` folder, a
`## Decisions` section in `.specs/STATE.md` and a feature's `context.md` are
still read wherever they exist. They are never written again and are not
migrated. This repo's own [docs/adr/](docs/adr/) is one of them; the reasons
for the current flow are in two Grilling Records:
[`.specs/decisions/grill-in-spec-driven.md`](.specs/decisions/grill-in-spec-driven.md)
and
[`.specs/decisions/prevent-overengineering.md`](.specs/decisions/prevent-overengineering.md).

### Plans from older rules and other flows

| Kind | What it is | How it is treated |
|---|---|---|
| Native plan | `spec.md` has a `**Grilling Record**:` line | every structural check applies |
| Legacy plan | a spec-driven `spec.md` without that line | read, reviewed and built from as it is; the newer checks only warn; never rewritten to the new shape |
| Foreign plan | anything written outside spec-driven: a teammate's PRD, RFC or design doc, another tool's spec folder | read and reviewable with `/spec-review <path>` (the report goes to `.specs/reviews/<path slug>/`); never validated, never edited |

To build from a foreign plan, start Specify with it as input. Specify asks
only about its gaps and writes a native spec that links the source.

### Requirements

- `python3`, `node` and `git`.
- **graphify**, installed by `install.sh`. spec-driven and both reviewers
  search the code graph before anything is added. The graph cache is
  `graphify-out/` in each repo. It is often gitignored, and it is still
  never deleted or cleaned: refresh it with `graphify update .`.
- **`fd`** ([sharkdp/fd](https://github.com/sharkdp/fd)), which you install
  yourself. spec-driven lists each repo with it to find Decisions and other
  flows' plans, gitignored ones included. `install.sh` warns when it is
  missing, and Specify stops and asks for it.
- A configured SonarQube MCP server for `/code-review` (the review stops and
  says so when it is missing).

The repo's own tests run with `python3 -m unittest discover -s tests -v`.
They call the real graphify, not a stub.

## Skills

| Skill | What it does |
|---|---|
| `spec-driven` | The flow above: Specify, Design, Tasks, Execute and the Verifier, with their validator scripts |
| `spec-review`, `code-review` | Human-only commands that start the Spec Review and the Change Review |
| `grilling` | What every grill asks: the purpose first, in the terms of `CONTEXT.md`; questions that model the domain; only what bears on the purpose, hard-to-reverse decisions and improvements at the same or lower cost, with menial branches as one-line defaults; one question per turn with the simplest option recommended; two shortcuts |
| `domain-modeling` | What every grill writes: the domain model in `CONTEXT.md` (terms, relationships, rules) as each is settled, and the Grilling Record with its `summary.md` row; owns their formats |
| `tdd` | The test-first loop Execute runs for each Task |
| `setup-spec-driven` | Per-repo setup: which issue tracker Tickets are published to, and where the domain docs live |
| `grill-with-docs` | A grill for something that is not a feature; writes a Grilling Record and the glossary |
| `improve-codebase-architecture` | Finds deepening opportunities, reports them as HTML, grills the one you pick into a Grilling Record |
| `codebase-design` | Deep-module design: adds depth, leverage, locality, seam and adapter on top of the design vocabulary of `design.md` (modules, components and connectors, core and periphery) |
| `diagnosing-bugs` | Diagnosis loop for hard bugs; hands the confirmed root cause to Specify |
| `prototype` | Throwaway prototype that answers a design question; hands its verdict to Specify |
| `research` | Researches a question against primary sources and saves the findings as Markdown |
| `resolving-merge-conflicts` | Resolves an in-progress merge or rebase conflict |
| `caveman` | Compressed communication mode |
| `escrita-natural` | Natural Portuguese prose, without translationese or chatbot register |

Where they come from:

| Skill | Source |
|---|---|
| `codebase-design`, `diagnosing-bugs`, `domain-modeling`, `grill-with-docs`, `grilling`, `improve-codebase-architecture`, `prototype`, `research`, `resolving-merge-conflicts`, `setup-spec-driven`, `tdd` | Based on [mattpocock/skills](https://github.com/mattpocock/skills) (`skills/engineering`), MIT. They started as copies and have been changed to fit this workflow: Decisions go into Grilling Records, and every route to building code leads to spec-driven. |
| `spec-driven` | Adapted from Tech Leads Club — Spec-Driven Development v3.3.0 by Felipe Rodrigues ([felipfr](https://github.com/felipfr)), licensed [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/). Modified: renamed; Specify as a grill with Grilling Records; Tickets; Execution Approval; Gherkin Scenarios as the test contract with `test` and `inspect` proofs; graphify search; Repo Standards and smell baseline; review lessons; new scripts. |
| `spec-review`, `code-review` | This repo |
| `caveman` | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) — skill only, not the proxy |
| `escrita-natural` | [JoaoAreias/escrita-natural](https://github.com/JoaoAreias/escrita-natural) |

## Agents

| Agent | Started by | Job |
|---|---|---|
| `spec-reviewer` | `/spec-review` | Judges a finished plan before build; writes `spec-review-N.md` |
| `change-reviewer` | `/code-review` | Judges a built Change after the Verifier; writes `change-review-N.md` |

## Notes

- Caveman's hooks (`caveman-activate.js`, `caveman-mode-tracker.js`,
  `caveman-statusline.sh`) speak Claude Code's own hook protocol — they
  don't run under `omp`. The `caveman` skill itself works in both via
  shared `SKILL.md` discovery.
- Only the caveman "small rock" skill is installed here, not its BSL-1.1
  proxy component.
- Agents never pin a model: they inherit the session's model in every harness.
