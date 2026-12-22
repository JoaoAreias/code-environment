# code-environment

Personal Claude Code skills, agents and hooks, kept here as the source of
truth and pushed into `~/.claude/` (and into `~/.config/opencode/` and
`~/.omp/agent/` when those harnesses are installed) with `install.sh`.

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
- renders `agents/*.md` (harness-neutral sources: the Spec Reviewer, the
  Change Reviewer and the Verifier) through `render-adapters.js` into
  `~/.claude/agents/` (Claude Code), into `~/.config/opencode/agents/` when
  opencode is installed, and into `~/.omp/agent/agents/` when omp is
  installed
- replaces `{{SPEC_DRIVEN_DIR}}` in the installed skills and agents with the
  installed spec-driven skill's path, so they can run its scripts
- turns the human-only `spec-review` and `code-review` skills into opencode
  commands and denies opencode's model loading them as skills
  (`permission.skill` in `opencode.json`)
- installs graphify (`uv tool install graphifyy`) if it is missing
- warns when `fd` is not on PATH (it does not install it)
- copies every file in `hooks/` into `~/.claude/hooks/`
- adds caveman's `SessionStart`/`UserPromptSubmit` hooks and `statusLine`
  to `~/.claude/settings.json` (backing it up once, on first run, to
  `settings.json.bak`)

`CLAUDE_CONFIG_DIR`, `OPENCODE_CONFIG_DIR` and `PI_CODING_AGENT_DIR` (omp)
override the target directories. Edit the repo sources, never the rendered files.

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
docs/research/           research notes, the skill audit and the small-model trial reports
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
Specify (grill) → Design (Full) → Tasks + Tickets → /spec-review → Dispositions
  → ["publish tickets"] → Execution Approval → Execute (tdd) → Verifier → /code-review
```

The skill is cut so that an agent reads only what the moment needs:

- **`SKILL.md`** holds the rules that hold in every phase and the two
  scopes.
- **The phase-start command**,
  `python3 skills/spec-driven/scripts/phase_start.py <specify|design|tasks|execute> [feature]`
  ([`phase_start.py`](skills/spec-driven/scripts/phase_start.py)), starts
  every phase. It prints the phase's facts in one block: whether graphify is
  installed (it stops when it is not) and the refreshed graph, the project's
  rule files, the Decisions that bind the paths, the legacy decision
  sources, the skill's directory and the Piece to open. A line that starts
  with `STOP:` stops the phase. For Specify the block also holds the
  glossary's terms, Relationships and Rules. For Specify and Design it lists
  the Interface files under the paths: the files that import a web,
  command-line, client or database library, where a business rule never
  lives. Two more words take the place of a phase: `boundaries --paths
  <files>` prints the Waiting points of those files, the lines where the
  code waits for something else, and `task <feature>` prints the next
  unticked Task with the rule files and the nearest existing tests to read
  first.
- **Pieces** ([`skills/spec-driven/pieces/`](skills/spec-driven/pieces/))
  are the Main path: one file per moment of use, such as writing the spec
  or working one Task. Each Piece ends by naming the next one.
- **Trigger files** ([`skills/spec-driven/triggers/`](skills/spec-driven/triggers/))
  are opened only when their trigger occurs: "publish tickets", a
  teammate's plan as input, a change to an earlier spec, pausing and
  resuming, and the like.

A test ([`tests/skill_layout.py`](tests/skill_layout.py)) holds every Piece
and Trigger file to 1,200 words, every agent file to 1,600, and the Pieces
and agent files together to 24,000.

Piece, Trigger file and agent file, and the Main path as a whole, to a word
limit.

1. **Specify is a grill**, run by the rules of
   [`grilling`](skills/grilling/SKILL.md). Before the first question the
   agent reads `CONTEXT.md`, the domain model, and the Decisions and Repo
   Standards that bind the work, and searches the codebase with graphify for
   an existing equivalent. The grill settles the purpose first. Then it
   shows the glossary pass: a table that sets the request beside each
   Relationship and Rule of the glossary it touches, marked `keeps`,
   `changes` or `undecided`. Every row that changes or is undecided is a
   question. After that it asks only what matters: what bears on the
   purpose, hard-to-reverse decisions (a route or a payload another system
   follows is one), and ideas that serve the purpose at the same or lower
   cost. Its questions model the domain; menial branches become one-line
   defaults the user can override. A risk check goes through a fixed list of
   risks and writes one line per risk into the record: its concrete case,
   `no case`, or the Decision that settles it. Only an unsettled case is
   asked. The grill asks one question per turn, each with concrete options
   and the simplest option recommended ("you decide" and "decide the rest"
   are the two shortcuts). Every answer goes into a Grilling Record as it
   goes, and every settled term, relationship or rule into `CONTEXT.md`
   before the next question. The last question is the scope, Small or Full:
   the agent proposes it and the user confirms it. Small is a change stated
   in one sentence that touches about three files; Full is anything larger.
   A plan written under the old scopes (Medium, Large or Complex) is read as
   Full. At shared understanding it writes `spec.md`: the purpose and the
   core in the Problem Statement, and acceptance criteria with Gherkin
   Scenarios. Scenarios, not tests, are the contract. For each criterion the
   agent then looks for boundaries of seven kinds (nothing, one, many;
   limits; kinds; text as people type it; order and repetition; afterwards;
   meanwhile) and gives each kind a Scenario, a question or `none` on the
   criterion's `Boundaries` line. A case of the kind "meanwhile", found from
   the code's Waiting points, is always asked as a risk and never written
   unasked.
2. **Design** runs for every Full feature, and for a Small one only when the
   change holds an architectural choice; a business rule with no module of
   its own yet is one. It puts the Core question to the user as a table of
   the business rules the criteria state: for each rule, the module that
   holds it, the interface it is reached through, and the module its
   Scenarios are tested by calling. A business rule never lives in an
   Interface file, in the core or in the periphery, and the simplicity rules
   never argue against that separation. Design then describes the feature
   through three structures: modules, components and connectors, and
   allocation. The weight is Middle Out: the core gets typed public
   interfaces, explicit connectors and a stated coupling direction, and each
   peripheral part gets one typed line. Its Decisions go into the feature's
   Grilling Record, and `design.md` links to them.
3. **Tasks and Tickets, at every scope.** `tasks.md` is always written. The
   Spec is sliced into Tickets of about one day each, demoable on their own,
   and each Ticket is cut into atomic Tasks, one commit per Task. A Small
   change gets one Ticket, and a feature without a design gets the table of
   business rules at the start of Tasks.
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
8. **Execute runs the `tdd` loop per Task.** Each Task starts from the
   per-Task command, and the agent reads the rule files, the nearest tests
   and the code beside the file it changes before it writes, and follows
   their layout, naming and style. For each Scenario proven by a test: write
   the test, see it fail, then write the code that makes it pass. Every test
   proves the behaviour one Scenario names through real code and fakes only
   what lies outside that behaviour
   ([`fakes.md`](skills/tdd/triggers/fakes.md)). A business rule is tested
   by calling the module that holds it, a fake holds no rule, and no
   production code exists only for tests. Each Task passes its gate and gets
   one atomic Conventional Commit.
9. **The Verifier runs automatically after the last Task.** It is the
   `verifier` agent ([`agents/verifier.md`](agents/verifier.md)), rendered
   for Claude Code, opencode and omp like the two reviewers, so its
   instructions are fixed and never written by the agent it checks.
   `prep_review.py verify <feature>` prints its context, and the agent that
   built the Change passes that context on unchanged. When the harness has
   no `verifier` agent, Execute stops, says that independent verification
   cannot run, and the feature stays not done. The Verifier checks every
   Scenario against the built Change and runs a discrimination sensor on
   the tests in a scratch copy. A Scenario marked `**Proof**: inspect` (a
   prompt, configuration, infrastructure code) has no test: the Verifier
   reads the final files and records one PASS row with `file:line` evidence
   for it in `validation.md`. The completion gate, `validate_state.py`,
   then reads the report's own verdict line and fails anything but PASS, a
   report without the line `**Verifier**: independent sub-agent` included.
   It also runs the Scenario check for the feature and the cross-feature
   check, `validate_scenarios.py --all`, which checks the `test` Scenarios
   of every feature under `.specs/features/`, so a Change cannot break
   another feature's proof unnoticed. A failed verification goes to the
   user one item per turn: for each, the user decides whether the Change
   or the Spec is wrong. Only after the last decision do the fixes become
   Tasks in one fix Ticket for the round, built after a new go-ahead. The
   failed report stays in place, and `prep_review.py verify` then says the
   round is a re-verification and names each fix Task. The new Verifier
   checks only the failed items, the Scenarios the fix Tasks name and the
   gates, plants no new fault, and keeps every row of the report it does
   not check.
10. **The human runs `/code-review`.** The `change-reviewer` agent judges
    the built Change like a staff engineer, with graphify and SonarQube
    evidence, checks it against the active Decisions, and, in its Simplicity
    dimension, flags code the Change adds that no need requires. When no
    SonarQube tool is available, `/code-review` asks the user whether to
    run without it, and the report then says the Sonar evidence is missing.
    The agent only says the review is available. It never starts it.

A later feature can change or retire a Scenario that an earlier feature
owns. Its spec declares each change in a `## Changes to Earlier Specs`
section, so the Spec Review judges it with the rest of the plan, and one
Task per earlier spec applies it in one commit together with the test
changes. A retired Scenario keeps its text and its proof line becomes
`**Proof**: retired`: it needs no test and no `validation.md` row, and
`validate_scenarios.py` fails a test that still carries its ID and text.

The three agents (both reviewers and the Verifier) are tool-limited as far
as each harness allows. In Claude Code the rendered agents carry
`disallowedTools: Edit, NotebookEdit, Agent`: an agent cannot edit a file or
start a sub-agent, and it writes its report with Write. In omp the rendered
agents get only `read, grep, glob, lsp, ast_grep, bash, write`: no edit tool
and no sub-agents. In opencode the rendered agents are denied the
`subagent` action only. They keep their edit tool, which there also writes
the report, so the rule that an agent writes nothing but its report stays
in the prompt.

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
[`skills/spec-driven/triggers/decisions.md`](skills/spec-driven/triggers/decisions.md).
Inside spec-driven, the phase-start command applies that rule and prints
the Decisions that bind the work.

Older decision logs are legacy decision sources. A `docs/adr/` folder, a
`## Decisions` section in `.specs/STATE.md` and a feature's `context.md` are
still read wherever they exist. They are never written again and are not
migrated. This repo's own [docs/adr/](docs/adr/) is one of them; the reasons
for the current flow are in two Grilling Records:
[`.specs/decisions/grill-in-spec-driven.md`](.specs/decisions/grill-in-spec-driven.md)
and
[`.specs/decisions/prevent-overengineering.md`](.specs/decisions/prevent-overengineering.md).
The two scopes, the Pieces and Trigger files, the phase-start command and
the Verifier agent come from
[`.specs/decisions/fit-smaller-models.md`](.specs/decisions/fit-smaller-models.md).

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
- A configured SonarQube MCP server for `/code-review`. When it is missing,
  the review asks whether to run without it.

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
| `spec-driven` | Adapted from Tech Leads Club — Spec-Driven Development v3.3.0 by Felipe Rodrigues ([felipfr](https://github.com/felipfr)), licensed [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/). Modified: renamed; Specify as a grill with Grilling Records; Tickets; Execution Approval; Gherkin Scenarios as the test contract with `test` and `inspect` proofs; graphify search; Repo Standards and smell baseline; two scopes; the Main path cut into Pieces and Trigger files; the phase-start command; the Verifier as an agent; new scripts. |
| `spec-review`, `code-review` | This repo |
| `caveman` | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) — skill only, not the proxy |
| `escrita-natural` | [JoaoAreias/escrita-natural](https://github.com/JoaoAreias/escrita-natural) |

## Agents

| Agent | Started by | Job |
|---|---|---|
| `spec-reviewer` | `/spec-review` | Judges a finished plan before build; writes `spec-review-N.md` |
| `change-reviewer` | `/code-review` | Judges a built Change after the Verifier; writes `change-review-N.md` |
| `verifier` | spec-driven Execute, after the last Task | Proves every Scenario of the built feature and runs the discrimination sensor; writes `validation.md` |

## Notes

- Caveman's hooks (`caveman-activate.js`, `caveman-mode-tracker.js`,
  `caveman-statusline.sh`) speak Claude Code's own hook protocol — they
  don't run under `omp`. The `caveman` skill itself works in both via
  shared `SKILL.md` discovery.
- Only the caveman "small rock" skill is installed here, not its BSL-1.1
  proxy component.
- Agents never pin a model: they inherit the session's model in every harness.
