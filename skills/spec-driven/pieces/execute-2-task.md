# Execute 2: One Task

Start every Task by running `python3 {{SPEC_DRIVEN_DIR}}/scripts/phase_start.py task <feature>`: it prints the next unticked Task and the rules of this Piece in short. Work one Task at a time, from the first step to its commit.

## 1. Pick the Task and state the plan

Take the first unticked Task in `tasks.md`, in the listed order. When its Ticket's `Blocked by` names a Ticket with unticked Tasks, stop and ask the user whether to build that one first.

Read the Task's fields and the Scenarios it names in `spec.md`. Then read first what the command printed under `Rule files` and `Nearest tests`, and the code beside the file you change: what you write follows their layout, naming and style. Before you write anything, state in chat:

- **Assumptions**: what you take as given, and any uncertainty.
- **Files**: the files the Task's `Where` names, and nothing else.
- **Success**: the `Done when` checks and the gate the Task names.

## 2. The doubt rule

- A doubt that bears on the feature's purpose, or that would be hard to reverse, stops the Task: name it and ask the user.
- Any other doubt, a choice between two readings included, takes the simplest reading. Note it in the commit body.
- When that reading departs from the spec or the design, also mark it where the code departs, in the file's own comment syntax: `SPEC_DEVIATION: <what diverged>. Reason: <why>`.
- A Given that names a detail the interface cannot build, and that no Then depends on, is reworded in the spec to what the interface builds, with a note in the commit body, and the reworded `spec.md` goes into the Task's commit. No stop. A Given whose substance cannot be built stops the Task.
- A gate or a Scenario that shows the plan itself is wrong (the order of the Tasks, a missing Task, a Scenario that cannot pass) is a doubt of the first kind. Stop and tell the user. Never edit the plan on your own.

## 3. Search before adding

The spec's `## Existing Capabilities` and the design's reuse table already hold the searches for what they name. Search again only before you add an exported function, class, module or endpoint that neither of them names: `graphify update .`, then `python3 {{SPEC_DRIVEN_DIR}}/scripts/graph_queries.py symbols --match <concept words and synonyms>`, `graphify query "<question>"`, and `rg` for literal terms. Reuse or extend what fits.

In the commit body, write `Searched: <the command> -> <what it found>` only for a search you ran in this Task. For what the plan already searched, write `Reuse: <the reuse row or the Existing Capabilities line>`. Never write a search you did not run.

## 4. Tests first

For each `test` Scenario the Task names, one at a time, load the `tdd` skill by name with your harness's skill tool and run its loop: the test, its failing run, the code, its passing run. If the skill cannot be loaded, read `SKILL.md` in the `tdd` folder beside spec-driven.

An `inspect` Scenario gets no test: the Verifier proves it after the last Task. A Task with `Tests: none` goes straight to the code.

When the Task modifies or breaks a test that claims no Scenario, open [a touched pre-existing test](../triggers/touched-old-test.md). When the Task applies changes to an earlier feature's spec, open [changes to earlier specs](../triggers/earlier-specs.md).

## 5. Touch only what the Task needs

- Write the simplest code that meets the Task's `Done when`, and no more.
- A business rule goes into the module that holds it, apart from the interface it is reached through. A route, a command or an adapter holds no rule.
- Touch only the files the Task's `Where` names, plus the ticked boxes of step 8.
- Every changed line traces to the Task. Do not improve adjacent code, comments or formatting, and do not refactor what is not broken. Match the existing style.
- Remove only the imports, variables and functions your own change left unused. Dead code that was there before stays; mention it.
- A bug or an idea you notice is reported to the user, in chat or in the batch report, and not acted on. An Out of Scope row goes into `spec.md` only on the user's go-ahead.

## 6. The gate

Look up the command for the Task's `Gate` level in the `## Gate Check Commands` section of `tasks.md`, and run it as written. Whatever the level, a Task that names a `test` Scenario also runs `python3 {{SPEC_DRIVEN_DIR}}/scripts/validate_scenarios.py <feature> --only <IDs> --since HEAD`, where `<IDs>` are the Task's `test` Scenarios only; a Scenario with no `**Proof**:` line is `test`, and an `inspect` ID is never passed. After the last Task of a Ticket, run the Build gate as well. A non-zero exit means fix and run it again. The test runner decides, not your own reading of the code.

## 7. Check the work

With the gate green, ask two things and act on the answers:

1. **Overcomplicated?** Would a senior engineer call this code overcomplicated? If yes, simplify it and run the gate again.
2. **Do the tests prove the Scenarios?** For each test the Task wrote: it carries its Scenario's ID and text; its assertion targets the exact outcome the Scenario's Then names; and it would fail under a plausible wrong implementation. A Then with no precise outcome is a spec-precision gap: say so in the commit body and to the user, and never pass a vague assertion silently.

## 8. Tick, then commit

1. In `tasks.md`, tick every `Done when` box of the Task. The ticks go into the Task's commit, never into a later one.
2. Stage exactly the Task's files and `tasks.md` with its ticked boxes, and `spec.md` when you reworded a Given. For a file the Task deletes, use `git rm` or `git add -A -- <path>`.
3. Write one Conventional Commit, using the Task's `Commit` line as its subject. The body holds the `Searched:` or `Reuse:` line, every `Removed test:` line, each doubt you settled with the simplest reading, and each `SPEC_DEVIATION`.
4. Check the whole message, body included: `python3 {{SPEC_DRIVEN_DIR}}/scripts/check_commit.py --message "<message>"`. Fix it until it exits 0, then commit.
5. Run `git show --stat HEAD` and confirm the commit holds every file of the Task and nothing else.

One Task, one commit. Nothing is pushed.

Next: run `phase_start.py task <feature>` again; it names the next Task, or [`execute-3-verify.md`](execute-3-verify.md) once every Task is ticked.
