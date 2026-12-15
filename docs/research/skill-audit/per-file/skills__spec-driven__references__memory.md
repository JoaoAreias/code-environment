# Audit of `skills/spec-driven/references/memory.md`

- **Words**: 716 · **Lines**: 92
- **What the file is for**: How to write the `## Handoff` snapshot in `.specs/STATE.md` when work pauses, and how to resume from it by reconciling it with git and `tasks.md`.
- **Files read completely besides this one**: `skills/spec-driven/SKILL.md`, `skills/spec-driven/references/implement.md`, `skills/spec-driven/references/decisions.md` (plus the `STATE.md` passages of `skills/spec-driven/scripts/prep_review.py`, and every `STATE.md` / Handoff / pause / resume hit from `rg` over `skills/` and `agents/`)

## Summary

The file says one rule (replace only the `## Handoff` body, never the whole file) four times (L5, L54, L62, L72-L74), the legacy-Decisions warning three times (L7, L9, L64, plus L46), and "the Handoff is a hypothesis, reconcile with git" twice (L17, L81-L82). The Read/Write Triggers table (L50-L56) only repeats the procedures below it. The one real defect is Pause step 4 (L75), "Commit or stash outstanding changes": a mid-task commit breaks the gate-then-atomic-commit rule, and a stash hides the work from the resume check, which only looks at `git status --porcelain`. The file could drop about 355 words, to about 360.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L60-L75 | 130 | 52 | "A pause **replaces** `## Handoff` and touches nothing else. Locate the `## Handoff` header…" | "## Pause — In `.specs/STATE.md`, replace only the body of `## Handoff` (up to the next `##` header or end of file) with the current snapshot. Never overwrite the whole file: an older file may hold a legacy `## Decisions` section that exists nowhere else. Then commit or stash outstanding changes as appropriate." (This keeps step 4 only so nothing is lost. Section 2 recommends deleting it.) |
| L77-L92 | 221 | 163 | "1. Read the `## Handoff` section of `.specs/STATE.md`. 2. Re-run the read rule…" | "1. Read `## Handoff` as a hypothesis, not as ground truth. 2. Re-run the read rule in decisions.md for the paths the work touches; a Decision may have changed since the last session. 3. Before editing anything, check the Handoff against the current branch, `git status --porcelain`, the branch's recent commits (messages and files), and the completion marks, gate evidence and commit references in `tasks.md`. 4. Where they disagree, evidence wins: a task with a green gate and its atomic commit on the branch is done (mark it complete in `tasks.md` if still open, continue from the next incomplete task); partial unverified work in the tree: keep it, re-run its gate, then finish the status-and-commit step; stale or missing Handoff: rebuild the next step from git and `tasks.md`; local changes you cannot map to the current task: stop and ask, never discard them. 5. Propose the reconciled next step to the user before writing any code." |
| L3-L5, L9 | 69 | 39 | "The file holds one thing this skill writes: the `## Handoff` snapshot…" | "**File:** `.specs/STATE.md`. It holds only the `## Handoff` snapshot that lets paused work resume. An older file may also hold a `## Decisions` section, a legacy decision source (decisions.md section 3): never add to, edit, reorder or remove it." |
| L36-L46 | 40 | 23 | "## File shape … If the file does not yet exist, create it with the `## Handoff` header…" | "If the file does not exist, create it as `# STATE` followed by an empty `## Handoff` section, with no `## Decisions` section." |

No smaller passages outside these rows.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L75 | "4. Commit or stash outstanding changes as appropriate." | `skills/spec-driven/SKILL.md` L30-L31; `skills/spec-driven/references/implement.md` L232-L237; this file L30, L84, L89 | SKILL.md: "The gate must pass (tests pass) before a task is done… One atomic commit per task." implement.md: "After the gate is green, close the task record **before** creating the commit". Here: "**Uncommitted files**: [list or \"none\"]"; "`git status --porcelain` (uncommitted / unexpected paths)"; "Partial unverified work in the working tree → preserve it, re-run the relevant gate" | At a pause, the in-progress task has usually not passed its gate. Committing it makes a commit before the gate is green and splits the task across commits. Stashing hides the work: the Resume check (L84) runs only `git status --porcelain`, which does not show stashes, and no step runs `git stash list`. A stashed partial task then looks like a "stale Handoff" (L90) and gets redone, or is lost. The Handoff's own `Uncommitted files` field and the L89 resume branch assume the work stays in the tree. implement.md's own pause procedure (L486-L491) has no commit or stash step. | Delete step 4. Leave in-progress work uncommitted in the tree and list it under `Uncommitted files`. | high |
| L79-L84 | "2. Re-run the read rule in [decisions.md]… 4. **Reconcile with git before editing anything:**" | `skills/spec-driven/SKILL.md` L118-L120 | "2. Reconcile Handoff against git… 3. Re-read the Decisions that apply with the read rule in [decisions.md]" | The two files order the resume steps differently: here Decisions come before reconciliation, in SKILL.md after it. Following both is impossible, but either order works. | This file, which has the full procedure. SKILL.md should keep only the pointer at L119. | medium (the conflict is real but the impact is low) |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L50-L56 | "## Read / Write Triggers … Pause work / end of session \| `## Handoff` \| **Replace**…" | this file L68-L92 (Pause and Resume procedures); `skills/spec-driven/SKILL.md` L184-L185 (routing table); decisions.md (Decisions row) | summary | The Pause/Resume procedures in this file. The table can go. |
| L17 | "Captures mid-task / in-flight state so work can resume… on resume, the Handoff is a starting hypothesis that must be reconciled…" | this file L5 (purpose) and L81-L82 (hypothesis, reconcile with git) | paraphrase | This file, Resume steps (L81-L82) |
| L7 | "**Decisions do not live here.** Every Decision is written into a Grilling Record under `.specs/decisions/`…" | `skills/spec-driven/SKILL.md` L40 (Critical Rule 12), L79; `skills/spec-driven/references/decisions.md` L5; `skills/spec-driven/references/implement.md` L491 | paraphrase | SKILL.md Critical Rule 12. Here, the short legacy warning in the shortened L9 is enough. |
| L5, L60-L75 | "Writes are always targeted at that section - never whole-file overwrites." / "Locate the `## Handoff` header and replace only the content…" | `skills/spec-driven/references/implement.md` L484-L493 | paraphrase (nearly identical, including the "(critical)" label and the legacy-Decisions rationale) | This file. implement.md should keep one line: "On pause, write the Handoff as memory.md says." No words leave this file. |
| L77-L92 | "1. Read the `## Handoff` section… 2. Re-run the read rule… 4. **Reconcile with git**…" | `skills/spec-driven/SKILL.md` L116-L121 | summary | This file. SKILL.md's four steps could shrink to the pointer. No words leave this file. |

Repeats inside this file that are already handled by the rewrites in section 1: L5 = L62 = L72-L74 (replace only the Handoff); L9 = L46 = L64 (legacy `## Decisions`); L79 = L81 (read the Handoff); L90 "propose that to the user" = L92.

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |
| L26 | 7 | "- **Completed**: [comma-separated task IDs or \"none\"]" | Resume never reads it. L81 lists the fields it uses ("feature, phase/task, next step, blockers, uncommitted files, branch"), and Completed is not among them. Completion is taken from the `tasks.md` marks and commits instead (L86, L88). implement.md L490 only repeats it as a field to write. The field can also drift from `tasks.md`. Confidence: medium. |

## Totals

- Words now: 716
- Words saved by shortening: 183
- Words that are covered elsewhere and could go from this file: 165
- Words that serve no purpose: 7
- Estimated words left: 361
