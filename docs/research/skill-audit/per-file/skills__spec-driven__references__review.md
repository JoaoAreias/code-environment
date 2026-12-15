# Audit of `skills/spec-driven/references/review.md`

- **Words**: 2205 · **Lines**: 116
- **What the file is for**: tells the main session what to do around the two human-triggered reviews: when Execution Approval holds, how to collect, grill and record Dispositions after a reviewer returns, how accepted Findings change Decisions and become fix tasks, and what to check if a reviewer touched other files.
- **Files read completely besides this one**: `skills/spec-driven/SKILL.md`, `skills/spec-driven/references/finding-format.md`, `skills/spec-driven/references/decisions.md`, `skills/spec-driven/references/lessons.md`, `skills/spec-driven/references/tickets.md`, `skills/spec-driven/references/implement.md`, `skills/spec-driven/references/design.md`, `skills/domain-modeling/GRILLING-RECORD-FORMAT.md`, `skills/spec-review/SKILL.md`, `skills/code-review/SKILL.md`, `agents/spec-reviewer.md`, `agents/change-reviewer.md`. Also read the relevant parts of `skills/spec-driven/scripts/prep_review.py` and `skills/spec-driven/scripts/lessons.py`, and searched (not read in full) `specify.md`, `tasks.md`, `validate.md` and `skills/grilling/SKILL.md` for every passage on reviews, Dispositions, Execution Approval, fix Tickets and changing Decisions.

## Summary

About half the file restates rules that already have a home elsewhere. The "Dispositions and Decisions" section (L54-L90, 837 words) says that `GRILLING-RECORD-FORMAT.md` owns the format, and then repeats that file's "Changing a Decision later" section almost point for point. It also repeats design.md's billing-retries example. "Fix Ticket for a Change Review" repeats tickets.md section 2. "Execution Approval" and "Publishing Tickets" repeat SKILL.md Critical Rules 5, 6 and 9, implement.md and tickets.md.

The file has four contradictions:
- Step 6 says to commit the report, but for `--no-spec` the script writes the report inside `.git/`, where it cannot be committed.
- Step 2 appends a Finding to the report, but step 4 says to edit only the Disposition lines.
- "Only the human changes a Decision" clashes with design.md, which lets an agent revisit agent Decisions.
- An escalation has no recommendation, but the Session-path entry has to record one.

The file could lose about 1,250 of its 2,205 words, leaving about 960.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L29 | 96 | 52 | "A summary the human calls wrong is a Finding. When the human says a summary section is wrong, the reviewer misread the plan…" | **A summary the human calls wrong is a Finding**: append it to the report with the next free ID, under Communication, marked as raised by the human, quoting the wrong sentence, what the human says is true, and the plan or Change passage that allows the misreading. It gets a Disposition like any other. |
| L33 | 60 | 25 | "Contest with evidence the reviewer could have read. Dispute a Finding only with something the reviewer could have opened or run itself…" | **Contest only with evidence the reviewer could have checked**: a `file:line` or a command's output. Do not offer a disagreement you cannot back that way. |
| L89 | 79 | 54 | "Legacy decision sources (`docs/adr/`, an old `## Decisions` section in `.specs/STATE.md`, a feature's `context.md`) are never written to…" | Never write to a legacy decision source. When an accepted Finding changes a choice that lives only there, add a new Decision under `## Review` naming the legacy entry it changes. For a legacy plan with no record, create none: put the change in its `spec.md` and tell the human which legacy entry no longer holds. |
| L27 | 49 | 25 | "Show the report path, the summary sections that open the report, and the reviewer's table of Findings… The summary comes first because…" | **Show** the report path, then the report's opening summary sections, then the reviewer's Findings table (ID, severity, dimension, one-line Finding). Do not paste the rest. |
| L34 | 62 | 38 | "Escalate what only the human knows. When a disagreement rests on knowledge outside the repository, such as a business rule…" | **Escalate what only the human knows.** When a disagreement rests on facts outside the repository (a business rule, an agreement with another team, real production use), mark it `ESCALATE: <the fact>` and ask the human, arguing neither side. |
| L116 | 61 | 43 | "Reviewers may write only their own report file. After each review, check `git status`. If anything else changed…" | After each review, run `git status`. If anything besides the report changed, name the changed paths and the commit to restore them from (the pre-review commit for a Spec Review, `HEAD` for a Change Review), and restore nothing without the human's go-ahead. |

There are 4 smaller passages that would save about 28 words together:
- L38: the "so the report and the records always agree" rationale.
- L39: "A later review needs a clean tree."
- L45: the rest of the Spec Review bullet.
- L32: "You probably wrote the plan or the code under review."

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L39, L48 | "Commit the report together with the Grilling Records and the `summary.md` rows… Nothing else goes in this commit." (no `--no-spec` exception) | `skills/spec-driven/scripts/prep_review.py` L452-L455 | `rdir = os.path.join(must_git(root, "rev-parse", "--absolute-git-dir"), "spec-driven", "reviews", branch)` | With `--no-spec`, the report is written inside `.git/spec-driven/reviews/<branch>/`, which git cannot track. Step 6 applies to every review, and the `--no-spec` bullet at L48 does not exempt it, so the step cannot be carried out. | The script's location is deliberate (there is no feature folder). review.md should say that a `--no-spec` report is not committed. | high |
| L29 | "append it to the report's Findings with the next free ID, under Communication…" | same file, L37 | "editing only the `**Disposition**` lines (`accept` or `reject: <reason>`) and… one `**Grill notes**:` line under it. Never edit the reviewer's text." | Step 2 tells the main session to add a whole Finding to the report. Step 4 limits its edits to the Disposition and Grill-notes lines. | Step 4 should name the human-raised Finding as the one allowed addition. | medium |
| L88 | "Only the human changes a Decision. A Disposition of `accept` is that go-ahead for the Decisions the Finding names." | `skills/spec-driven/references/design.md` L19, L132 (also `specify.md` L358) | "A row with Decided by `agent` may be revisited here, but only as a recorded change" / "A `Decided by: user` Decision changes only when the user says so." | review.md (and decisions.md L57) say that only the human changes any Decision. design.md lets the agent rewrite an agent-decided Decision during Design without asking. | One rule stated once, in GRILLING-RECORD-FORMAT.md: either an agent Decision may be revisited by the agent, or every change goes to the user. | medium |
| L34, L81 | "put it to the human as a question, without arguing either side" / Session-path entry holds "what was asked, the options, the recommendation, the answer" | `skills/grilling/SKILL.md` L54 | "Your recommendation: exactly one option marked as recommended" | An escalation is a grill question with no recommendation. The Session-path entry (and the grilling rules that "Grill" implies) require one. | review.md should say that an escalation records "no recommendation (escalation)". | low |
| L83-L84 | "Add the review report to the record's Related section." (in item 6, without a condition) | same file, L79; `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` L89 | "touch no record" / "Reviews: <paths of review reports that changed this record>" | Read literally, every review adds itself to Related. L79 and the template say that only a review that changed the record is listed. | GRILLING-RECORD-FORMAT.md: list only reviews that changed the record. | low |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L94-L104 | "Accepted Change Review Findings never go back into a finished Ticket. They become fix tasks…" | `skills/spec-driven/references/tickets.md` L64-L87 | paraphrase | tickets.md section 2. Keep one line in step 8: fix task titles are `Fix CR<r>-F<k> <title>`, with `**Fixes**`, in Ticket `K<n>: Fix CR<r>`. |
| L60-L73 | "Rewrite the Decision's Choice so that it states the new choice… Add one line at the end of that Decision: `- **Changed**…`" | `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` L121-L127 | paraphrase | GRILLING-RECORD-FORMAT.md. Keep here only: find the record by the Decision ID, the source is `spec-review-<n> SR<n>-F<k>`, and `Decided by: agent` becomes `user`. |
| L75 (all but its last sentence) | "The Decision stays in the record that made it, whoever changes it. The same rule holds when a later phase or a later feature…" | `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` L128; `skills/spec-driven/references/design.md` L133 (same billing-retries example) | paraphrase | GRILLING-RECORD-FORMAT.md. It is about Design and later features, not reviews. |
| L14-L21 | "Nothing gets built without the human's explicit go-ahead to execute. Agreeing to a Spec, a design or a task list…" | `skills/spec-driven/SKILL.md` L33-L34; `skills/spec-driven/references/implement.md` L13, L334 | paraphrase | implement.md "Before Starting" (read at the moment of building). Move "If Findings lack Dispositions, list them" there and point SKILL.md L53/L132 at it. |
| L77 | "Add a `## Review` section to the feature's record if it has none (after `## Design`, before `## Consequences`)…" | `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` L76-L79, L130 | paraphrase | GRILLING-RECORD-FORMAT.md |
| L108-L110 | "Tickets are published to the tracker only when the human explicitly says "publish tickets", and only when a Spec Review exists…" | `skills/spec-driven/references/tickets.md` L95-L108; `skills/spec-driven/SKILL.md` L37 | paraphrase | tickets.md section 3 |
| L87 | "A record's Status is only `draft` or `active`. A Decision has no status of its own and is never marked as replaced…" | `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` L115, L129 | identical | GRILLING-RECORD-FORMAT.md |
| L81 | "The Session path is never rewritten. A grill held during the review appends its own subsection…" | `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` L131 | identical | GRILLING-RECORD-FORMAT.md |
| L40-L43 | "Distill Lessons with `python3 <skill-dir>/scripts/lessons.py add ...`… `--signal spec_review_finding`…" | `skills/spec-driven/references/lessons.md` L43-L51 | paraphrase | lessons.md. Keep a one-line pointer in step 7. |
| L56 | "A Decision always shows its current choice. When a Disposition changes what was decided, the Decision's text is rewritten…" | `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` L119-L121 | paraphrase | GRILLING-RECORD-FORMAT.md (keep the pointer sentence) |
| L83 | "If the rewrite changed what the record's Summary says, its Areas, its Binds or its Specs, correct the record's header and its row…" | `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` L132; `skills/spec-driven/references/design.md` L127 | paraphrase | GRILLING-RECORD-FORMAT.md |
| L79 | "A Finding that changes no Decision leaves only its Disposition. A rejected Finding, and an accepted one that only fixes…" | `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` L130 | identical | GRILLING-RECORD-FORMAT.md |
| L90 | "A foreign plan has no record of its own and is never edited. Its Dispositions stay in the report." | same file, L46; `skills/spec-driven/SKILL.md` L38 | paraphrase | review.md L46 |
| L45 (last sentence), L47 ("leave re-review to the human") | "A new Spec Review after these edits is the human's call." | same file, L8 | identical | review.md L8 |
| L50 | "The order of steps 4 to 7 is fixed: record Dispositions, rewrite Decisions, commit, distill Lessons." | same file, L37-L43 (the numbered list already orders them) | summary | the numbered list L37-L43 |

## 4. Serves no purpose

None found. Every passage either directs an action or feeds a record that a later reader uses: the Grill notes, the Session-path subsection and the `Changed` lines. The restatements at L50 and in L45/L47 are reported under section 3.

## Totals

- Words now: 2205
- Words saved by shortening: 198
- Words that are covered elsewhere and could go from this file: ~1047
- Words that serve no purpose: 0
- Estimated words left: ~960
