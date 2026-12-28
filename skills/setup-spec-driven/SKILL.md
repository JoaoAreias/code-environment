---
name: setup-spec-driven
description: "Configure this repo for spec-driven: set up the issue tracker its Tickets are published to and the domain docs layout. Run once per repo, before the first \"publish tickets\"."
disable-model-invocation: true
---

# Setup spec-driven

Write the per-repository configuration that spec-driven reads: `docs/agents/issue-tracker.md`, which says where "publish tickets" creates issues and with which commands, and `docs/agents/domain.md`, which points agents at the glossary and the Decisions. Explore, present what you found, let the user confirm, then write.

## 1. Explore

Read what exists; do not assume:

- `git remote -v`: a GitHub or a GitLab remote (`gitlab.com` or a self-hosted host)?
- `CLAUDE.md` and `AGENTS.md` at the root: does either exist, and does it already hold an `## Agent skills` section?
- `docs/agents/`: did an earlier run already write its files?
- `.scratch/`: a sign that local Markdown issues are already in use.

## 2. Ask for the issue tracker

Summarise what you found, then ask one question: where does the team follow this repository's work? When the user says "publish tickets", spec-driven creates one issue there per Ticket of a reviewed plan. Recommend the tracker the remote points at, so the user can accept it in a word; with no such remote, offer the list without a recommendation:

- **GitHub**: the repository's GitHub Issues, through the `gh` CLI.
- **GitLab**: the repository's GitLab Issues, through the [`glab`](https://gitlab.com/gitlab-org/cli) CLI.
- **Local Markdown**: files under `.scratch/<feature>/` in this repository, for solo projects or repositories without a remote.
- **Other** (Jira, Linear and so on): the user describes the workflow in one paragraph, and you record it as written.

The domain docs need no question. A repository has one context unless a `CONTEXT-MAP.md` at the root lists several, and every skill infers that from the file.

## 3. Confirm

Show the user a draft of the `## Agent skills` block and of the two `docs/agents/` files, and let them edit it before you write.

## 4. Write

**The file to edit:** `CLAUDE.md` if it exists, else `AGENTS.md` if it exists. If neither exists, ask the user which to create. Never create one when the other exists. If the file already has an `## Agent skills` section, update it in place, and leave the surrounding sections alone.

```markdown
## Agent skills

### Issue tracker

[One line: where issues are tracked.] See `docs/agents/issue-tracker.md`.

### Domain docs

See `docs/agents/domain.md`.
```

Then write the two files from the seeds in this skill's folder:

- `docs/agents/issue-tracker.md` from [issue-tracker-github.md](issue-tracker-github.md), [issue-tracker-gitlab.md](issue-tracker-gitlab.md) or [issue-tracker-local.md](issue-tracker-local.md); for another tracker, from the user's description.
- `docs/agents/domain.md` from [domain.md](domain.md).

## 5. Done

Tell the user the setup is complete: spec-driven publishes Tickets to the configured tracker when they say "publish tickets". They can edit `docs/agents/*.md` directly later; running this skill again is needed only to switch trackers or start over.
