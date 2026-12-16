# Pause and Resume

Open this when the user pauses work, ends a session before the feature is done, or asks to resume.

`.specs/STATE.md` holds one thing this workflow writes: the `## Handoff` snapshot. Decisions never live here. An older file may also hold a `## Decisions` section; it is a legacy decision source, read and never edited, reordered or removed.

## Pause

Replace the body of `## Handoff`, everything between that heading and the next `##` heading or the end of the file, with the current snapshot. Touch nothing else in the file: a whole-file write would destroy a legacy `## Decisions` section that exists nowhere else. When the file does not exist, create it with `# STATE` and the `## Handoff` heading only.

```markdown
## Handoff

- **Feature**: [feature name / .specs path]
- **Phase / Task**: [e.g. Execute / T4 - a cancelled contract is not invoiced (INV-02.S1)]
- **Completed**: [Task IDs, or "none"]
- **In-progress** (file:line): [e.g. `src/billing/subscription.py:88` - mid-write]
- **Next step**: [one sentence: exactly what to do next]
- **Blockers**: [none | description]
- **Uncommitted files**: [list, or "none"]
- **Branch**: [git branch]
```

Work in progress stays uncommitted and is listed under **Uncommitted files**. A Task is committed only after its gate passes, so a pause never commits or stashes half-done work.

## Resume

1. Read `## Handoff`. It is a hypothesis, not the truth.
2. Run the phase-start command for the phase it names; a Decision may have been added or rewritten since.
3. Check it against the evidence before you edit anything: the current branch, `git status --porcelain`, the recent commits with their messages and files, and the ticked Tasks in `tasks.md`.
4. Settle every difference by the evidence:
   - A Task with a passing gate and its commit on the branch is done. Do not redo it; tick it in `tasks.md` if it is still open, and go on to the next one.
   - Unfinished work in the tree is kept: run its gate again, then finish its tick and commit.
   - A stale or missing Handoff is rebuilt from git and `tasks.md`, and proposed to the user.
   - Local changes you cannot map to the current Task: stop and ask; never discard them.
5. Propose the next step to the user before you write any code.
