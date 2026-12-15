# Audit D: the reviews

Files audited (8,636 words): `skills/spec-driven/references/review.md` (2,205), `skills/spec-driven/references/finding-format.md` (1,361), `agents/spec-reviewer.md` (2,603), `agents/change-reviewer.md` (2,129), `skills/spec-review/SKILL.md` (125), `skills/code-review/SKILL.md` (213).

Evidence used besides the files: every script under `skills/spec-driven/scripts/`, `install.sh`, `render-adapters.js`, the trial's reviewer session (`SpecReviewer.jsonl`, 129 events), transcripts of turns 8 and 9, the trial project's plan at the reviewed commit `ce79ba7`, and one run of `prep_review.py change` on a scratch clone of the trial project (nothing in the repository or the trial folder was changed).

Word counts are `wc -w` style, taken per line range. "Trial" for `agents/spec-reviewer.md` is always "never read": omp had no such agent type, so the file never reached a model. I add what the improvised reviewer did instead. `agents/change-reviewer.md` and `skills/code-review/SKILL.md` were not exercised: no Change Review ran.

Summary of the whole partition:

| Treatment | Words now | Words left in the main path |
| --- | --- | --- |
| KEEP | 2,851 | 2,851 |
| SHRINK | 2,293 | about 1,205 |
| SCRIPT | 952 | about 280 |
| MOVE | 2,484 | about 145 (trigger lines); about 1,590 stay in on-demand files |
| DELETE | 35 | 0 |
| Total | 8,636 (21 words are separators) | about 4,500 |

---

## 1. `skills/spec-driven/references/review.md` (2,205 words)

Reader of the whole file: the main agent. In the trial it was read once, completely, at turn 8 (`/spec-review`), before `prep_review.py` ran.

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L7` title, the two reviews (48w) | Names the two reviews, their agents and their triggers. | main agent | No step needs it. | none | nothing | `SKILL.md` L10-L19; `CONTEXT.md` L31-L37, L159-L165 | read; nothing to follow | SHRINK to 0-10w | Restates `SKILL.md`. |
| `L8` only the human starts a review (38w) | Never run a review, dispatch a reviewer or re-run one yourself. | main agent | Whenever a review seems due: end of Tasks, end of Execute, after plan edits. | none of O1-O9 (human control, `docs/adr/0001`) | Claude Code: `disable-model-invocation: true` (`spec-review/SKILL.md` L4, `code-review/SKILL.md` L4). opencode: `permission.skill` deny (`render-adapters.js` L119-L135). omp: prose only | `SKILL.md` L19, L33, L111; `implement.md` L378, L477; both agents L3 | followed | SHRINK to 0w here | Fourth copy the main agent meets. `SKILL.md` Rule 5 keeps it. |
| `L10` links (9w) | Points to the report format and the rule list. | main agent | never | none | nothing | none | not applicable | DELETE | The main agent writes no report. |
| `L14-L19` Execution Approval (110w) | Build only after an explicit go-ahead and a Spec Review with every Disposition. | main agent | When the user says "execute", before Execute's first step. | O1, O4, O5, O6 indirectly: every Spec Review Finding is decided before code exists | prose only before Execute. `disposition_status()` exists (`prep_review.py` L112-L128) but only `prep_change` calls it (L473-L479), after the build. The Change Reviewer flags a miss late (`change-reviewer.md` L70) | `SKILL.md` L33, L53, L72; `implement.md` L13, L47, L470; `tasks.md` L214; `CONTEXT.md` L39-L41, L178; `design.md` L232; `specify.md` L554; `docs/adr/0001` | followed | SCRIPT, then SHRINK to about 25w | Stated in at least ten places and gated by no script. A check before Execute that the latest `spec-review-N.md` exists and has no pending Disposition, reusing `prep_review.py` L112-L128, turns it into a gate. The prose here can then shrink to the one line that names the check. |
| `L21` remote and destructive actions (14w) | Push, deploy and production changes need their own go-ahead. | main agent | Before any push or deploy. | none (blast radius) | prose only | `SKILL.md` L34; `implement.md` L334 | not exercised (the clone had no remote) | SHRINK to 0w here | Third copy. |
| `L25-L28` steps 1-2 (75w) | Show the report path, summary sections and Findings table; ask for Dispositions. | main agent | The moment the reviewer returns. | O7: the human sees the reviewer's own reading, not the author's version of it. Gateway for every Finding | prose only | `finding-format.md` L82, L90-L108 | followed loosely: GLM paraphrased the two summary sections and added a sentence from omp's JSON verdict ("It confirmed requirement closure, Decision conformance and the reuse claim") | KEEP (about 55w without the "because" sentence) | Needed on every review. |
| `L29` a wrong summary is a Finding (96w) | Record a summary the human calls wrong as a human-raised Communication Finding. | main agent | Only when the human says a summary section is wrong. | none (plan readability) | prose only | only here | not exercised | MOVE | Trigger: the human disputes the reviewer's summary. |
| `L30-L36` grilling a Finding (230w) | Grill each `grill` Finding with checkable evidence; escalate what only the human knows. | main agent | Only when a Disposition is `grill`. | O7: the author does not argue for its own plan without evidence the human can check | prose only | `finding-format.md` L84-L85; `GRILLING-RECORD-FORMAT.md` L131 | not exercised ("accept all") | MOVE, and SHRINK to about 120w | Trigger: a Disposition says `grill`. Two "because" sentences and the cross-reference to step 4 go. |
| `L37` step 4, record Dispositions (33w) | Edit only the Disposition lines; never the reviewer's text. | main agent | After the human gives Dispositions. | O7. Read later by `prep_review.py` L112-L128, `tickets.md` L106, and the reviewers' previous-run step | prose only | `finding-format.md` L85 | followed. The harness edit dropped the leading `- ` of each line; the regex at `prep_review.py` L124 still matches | KEEP | A script and two later steps read the result. |
| `L38` step 5, pointer (36w) | Rewrite the Decisions the Dispositions changed, before the commit. | main agent | After Dispositions, when an accepted Finding changes a Decision. | O3, O7 | prose only | see `L54-L83` below | broken, see `L54-L83` | SHRINK to about 20w | Becomes the one-line trigger for the moved section. |
| `L39` step 6, commit (37w) | Commit the report and the changed records; nothing else. | main agent | After step 5. | none directly; the next review needs a clean tree | `prep_review.py` L411-L413 stops a Change Review on a dirty tree; L270-L273 stops a Spec Review on changes outside the plan. Message shape: `check_commit.py` L50-L88 | none | followed (`da7bbe7`) | KEEP | A script depends on it. |
| `L40-L43` step 7, Lessons (66w) | Add a Lesson for each Finding whose Disposition generalizes. | main agent | After the commit. | none on this run. A Lesson is trusted only when a second feature repeats it (`lessons.py` L289) | `lessons.py` owns IDs and promotion. Whether to call it, and the "generalizes" filter, are prose only | `lessons.md` L43-L51 | followed mechanically: five Lessons for five Findings. L-015 is about traceability bookkeeping, a process lesson that `lessons.md` L9 says not to record | MOVE (a 15w trigger line stays) | Trigger: Dispositions are committed and `.specs/lessons.json` exists. `lessons.md` already holds the table. |
| `L44-L45` step 8, Spec Review (63w) | Apply accepted Findings to the plan, re-run the validators, wait for approval. | main agent | After the Dispositions of a Spec Review. | O1, O5 and the rest: this is where an accepted Finding changes the plan (trial mistake 5 was fixed here) | `validate_spec.py` and `validate_tasks.py` for structure; "stop and wait" is prose only | `SKILL.md` L109 | followed. The row for D-conversation-delete-search.9 in spec.md L54 was not updated | KEEP | Needed on every Spec Review. |
| `L46` foreign plan (45w) | Never edit a foreign plan; list accepted Findings for its author. | main agent | Only when the context says `foreign`. | none | `prep_review.py` L333-L363 never writes the plan | `decisions.md` L116-L119; `SKILL.md` L38 | not exercised | MOVE | Trigger: the Review context line `Plan: ... · foreign`. |
| `L47` Change Review next step (52w) | Turn accepted Findings into fix tasks in one fix Ticket; wait for approval. | main agent | After the Dispositions of a Change Review. | O1: fixes go through Tasks with tests and a gate | `validate_tasks.py` L153-L168 for Ticket membership | `tickets.md` L64-L87; `SKILL.md` L112 | not exercised | KEEP, in the Change Review piece | Normal path of a Change Review. |
| `L48` `--no-spec` (25w) | With `--no-spec`, list accepted Findings as a fix plan in chat. | main agent | Only after `/code-review --no-spec`. | none | prose only | none | not exercised | MOVE | Trigger: the context says `Feature: none (--no-spec)`. |
| `L50` fixed order (16w) | Steps 4 to 7 run in that order. | main agent | none | none | nothing | the numbered list | followed | SHRINK to 0w | Restates the numbering. |
| `L54-L83` Dispositions and Decisions, items 1-6 (642w) | Rewrite a changed Decision in its own record with a `Changed` line; add new ones under `## Review`. | main agent | Only when an accepted Finding changes or adds a Decision. | O3: the record is what later work and the Change Reviewer hold the code to (`change-reviewer.md` L49-L52). O7 | prose only | `GRILLING-RECORD-FORMAT.md` L117-L132 (308w, the same rules); `design.md` L130-L133 (the same `billing-retries` example); `SKILL.md` L40, L109; `domain-modeling/SKILL.md` L81; `CONTEXT.md` L44 | broken, and not among the 13 listed mistakes. Accepted SR1-F3 changed the task gate to `make check && uv run pytest tests/api`. D-conversation-delete-search.9 still says "the task gate is `uv run pytest`" (record L116), and so do spec.md L22 and L54. GLM wrote "No Decisions changed, so no Grilling Record rewrites were needed". Item 6 was also skipped: the record's Related section still says "Reviews: none yet" (L155) | MOVE, and SHRINK to about 200w | Trigger: an accepted Finding changes a choice a Decision states. The three worked examples (L73, L75, L77: about 170w) and every item `GRILLING-RECORD-FORMAT.md` already holds go. A script cannot do this in general: SR1-F3 cited the Decision it enforced (D-chat-ui.33), not the one it changed. |
| `L85-L90` rules that hold throughout (195w) | No status markers; only the human changes a Decision; legacy and foreign cases. | main agent | Same trigger. L89 only when the choice lives in a legacy source; L90 only for a foreign plan. | L88: O3, O7 (no Decision rewritten that the Finding did not question). The rest: none | prose only | `GRILLING-RECORD-FORMAT.md` L129 (for L87); `decisions.md` L81, L116 | not exercised | MOVE with the row above | L87 is a duplicate and goes. L88 (32w) stays inside the piece. L89 and L90 sit behind their own triggers. |
| `L94-L104` Fix Ticket for a Change Review (229w) | Append fix tasks with a `Fixes` field and one new fix Ticket per review; validate. | main agent | After the Dispositions of a Change Review include an accept. | O1 through normal Task discipline. The Ticket bookkeeping itself: none | `validate_tasks.py` L153-L168 (each Task in exactly one Ticket, `Blocked by` names earlier Tickets). No script reads `**Fixes**` | `tickets.md` L64-L87 (298w, the same K4, T9, T10 example); `implement.md` L357-L374; `validate.md` L190-L201; `tasks.md` L197 | not exercised | MOVE, and SHRINK to about 50w | Fifth statement of one procedure. A pointer to `tickets.md` section 2 does the job. |
| `L108-L110` publishing Tickets (76w) | Publish Tickets only on "publish tickets", with a dispositioned Spec Review. | main agent | Only on "publish tickets". | none | prose only | `tickets.md` L95-L108 (the procedure); `SKILL.md` L18, L37 | not exercised | MOVE | It already lives in `tickets.md` section 3. This copy goes. |
| `L114-L116` a reviewer touched more than its report (61w) | After each review run `git status`; report any path besides the report. | main agent | Right after the reviewer returns, before step 1. | O7: the judge did not alter what it judged | The check is prose only. prep makes it meaningful: snapshot commit (`prep_review.py` L267-L283), clean-tree stop (L411-L413). Tool limits are partial: Claude Code denies Edit, NotebookEdit and Agent (`render-adapters.js` L31); opencode denies only sub-agents (L34). Write and Bash stay | `spec-reviewer.md` L13; `change-reviewer.md` L14 | followed (turn 8, `git status --porcelain`). The reviewer had tried to create `.specs/tmp-probe.txt` through an IDE tool | SCRIPT, prose to about 15w | A post-review command that fails when anything except the report path changed. Today the rule is the last section of the file, behind 1,150 words of conditional text. |

### Totals

- Words now: 2,205.
- KEEP 265, SHRINK 152, SCRIPT 171, MOVE 1,604, DELETE 9 (4 words are separators).
- After treatment: about 395 words in the main path (KEEP 265, SHRINK 30, SCRIPT 40, trigger lines 60). About 710 words stay in on-demand pieces.

### Kernel

- Never start a review or dispatch a reviewer yourself.
- Build nothing until the latest `spec-review-N.md` has a Disposition on every Finding and the human says to execute.
- When a reviewer returns, run `git status` first. If anything besides the report changed, tell the human and restore nothing without a go-ahead.
- Show the report path, the reviewer's summary sections as written, and its Findings table. Show nothing else and add nothing.
- Ask for Dispositions and accept shorthand.
- Edit only the `**Disposition**` lines of the report.
- If an accepted Finding changes what a Decision says, rewrite that Decision in its record with a `Changed` line, and its row in the spec, before the commit.
- Commit the report and the changed records alone.
- Spec Review: apply the accepted Findings to the plan, re-run `validate_spec.py` and `validate_tasks.py`, then stop and wait.
- Change Review: accepted Findings become fix tasks in one new fix Ticket, and building them waits for Execution Approval.

### Load points

| Piece | First needed | Words (estimate) |
| --- | --- | --- |
| A. Approval gate | The user says "execute" | 25, plus the script |
| B. After a review returns: status check, show, ask, record, commit, next step for a Spec Review | The reviewer sub-agent returns | 300 |
| C. After a Change Review: fix tasks, pointer to `tickets.md` section 2 | Dispositions of a Change Review include an accept | 100 |
| D. Grilling a Finding | A Disposition says `grill` | 120 |
| E. A Disposition changes a Decision | An accepted Finding changes or adds a Decision | 200, or `GRILLING-RECORD-FORMAT.md` L117-L132 directly |
| F. The human disputes the summary | The human says a summary section is wrong | 96 |
| G. Lessons from Dispositions | After the Dispositions commit | 66, better placed in `lessons.md` L43-L51 |
| H. Foreign plan, `--no-spec`, legacy source | The Review context says so | 170 |

Today the main agent loads all 2,205 words twice by instruction: `SKILL.md` L132 says to read the file "before Execute (Execution Approval) and after a reviewer returns". Before Execute it needs 110 of them, and `implement.md` L13 restates those.

### Problems

1. **Step 6 promises a clean tree and steps 7 and 8 dirty it.** L39 says the commit holds nothing else because "a later review needs a clean tree". Step 7 then writes `.specs/lessons.json` and `LESSONS.md`, and step 8 edits the plan, and no step commits either. In the trial GLM invented a second commit (`2c5c618`).
2. **Execution Approval has no gate.** It is stated in at least ten places and checked by no script before Execute.
3. **"Dispositions and Decisions" depends on the main agent noticing that a Finding changes a Decision.** `finding-format.md` L81 covers "a Finding about a Decision", not "a recommendation that changes one". The one time the section applied in the trial, the model said no Decision had changed.
4. **L29 conflicts with L37.** L29 has the main session append a Finding to the reviewer's report. L37 says never edit the reviewer's text. `finding-format.md` defines no "raised by the human" mark, and the Dimensions table count goes stale.
5. **The `git status` check is the last section.** Both review skills say to follow the file 'from "After a reviewer returns"'. A reader that stops at step 8 never reaches L114.
6. **L5-L6 name agent types a harness may lack** (trial mistake 2).
7. **The fix-Ticket procedure is written five times**, twice with the same example (`review.md` L102 and `tickets.md` L74-L78).
8. **L21, L108-L110 and L8 are third or fourth copies** of rules the main agent already holds from `SKILL.md`.

---

## 2. `skills/spec-driven/references/finding-format.md` (1,361 words)

Readers: both reviewers, completely, before judging. The trial's improvised reviewer read it first and produced a report in the right shape from it.

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L3` intro (46w) | One new report per run; each Finding stands alone; no overall verdict. | both reviewers | Before writing the report. | O7 | prose only | `CONTEXT.md` L23-L25 | followed in the file. omp's `reviewer` output schema still demanded `overall_correctness` and got "incorrect" | KEEP | Sets the contract. |
| `L6-L12` header lines (104w) | Header names the reviewed commit, inputs read, outside sources, evidence, Lessons applied. | both reviewers | When the report file is created. | O7: shows what the review was judged against | prose only. No script reads these lines | `spec-reviewer.md` L27; `change-reviewer.md` L27; L83 here | followed in form. "Outside sources: none" was written although no discovery ran | SCRIPT, prose to about 60w | prep already has the commit, the run number, the graph line and the check results (`prep_review.py` L375-L394). It can write them into the report file as a skeleton. |
| `L14-L23` summary sections (113w) | Open with two summary sections (one for a Change Review), in your own words. | both reviewers | First thing written. | O7: a misread shows before the Findings are trusted | prose only | L82 here; `spec-reviewer.md` L115; `change-reviewer.md` L87; `review.md` L27 | followed | SHRINK to about 50w | The example prose can be two placeholder lines. |
| `L25-L39` Dimensions table (99w) | Report all nine dimensions with a status and a count. | both reviewers | When writing. | Makes the reviewer account for every dimension | prose only | L87-L88 here | followed. Functional Correctness was marked `assessed` in a Spec Review | KEEP, with the example fixed | The example contradicts `spec-reviewer.md` L34. |
| `L41-L48` Previous run (46w) | List earlier Findings with Disposition and current state, or "First run." | both reviewers | Only when the context names a previous run. | O7 | prose only. prep gives the path (`prep_review.py` L381, L482) | `spec-reviewer.md` L28; `change-reviewer.md` L28 | followed ("First run.") | MOVE (a 10w line stays) | Trigger: `Previous run:` is not `none`. prep could pre-fill the table from the previous report's IDs and Dispositions (L112-L128). |
| `L50-L65` example Finding (148w) | Each Finding has dimension, severity, confidence, where, problem, evidence, failure scenario, recommendation, a fact that would change the reviewer's mind, a pending Disposition. | both reviewers; main agent for the Disposition line | Per Finding. | O7 (evidence); O8 (a concrete failure scenario is a required field); O6 (the recommendation) | The heading and the Disposition line are parsed (`prep_review.py` L117-L127). The rest is prose only | `review.md` L37 | followed | KEEP | The contract every later step reads. |
| `L70-L71` IDs and order (26w) | IDs carry the run; order by severity. | both reviewers | Per Finding. | none directly | Run number: `prep_review.py` L105-L109, L380. Order: prose only | both agents' Output sections | followed | KEEP | Short, and a script parses the IDs. |
| `L72-L76` severity (77w) | Defines Blocker, Major, Minor, Cosmetic. | both reviewers | Per Finding. | Ranks O1, O4, O5 and O7 problems above smells and wording | prose only | only here | followed. F5, a stale status column, was rated Minor where the scale says Cosmetic | KEEP | The only definition. |
| `L77` additions cite a need (67w) | A recommendation that adds something cites its need or a failure case; offer the removal. | both reviewers | Per recommendation. | O6: the review does not inflate the plan | prose only | `SKILL.md` L41; `CONTEXT.md` L80, L175; `spec-reviewer.md` L76; `change-reviewer.md` L77 | partly. F3 cited a Decision and F2 a failure case. F5 added bookkeeping on "precedent" alone | SHRINK to about 30w | The definition of a need is a fifth copy. |
| `L78` failure modes follow the records (75w) | Accepted risk: not raised. Handled risk with no Scenario: Major. Unaddressed risk: a question. | both reviewers | When raising a failure-mode Finding. | O8 | prose only | `standards.md` L105-L109; `spec-reviewer.md` L47, L75; `change-reviewer.md` L46, L58, L76; `specify.md` L192 | followed by default: no failure-mode Finding was raised | SHRINK to 0w here | One reviewer reads this rule four or five times in one run. Keep one copy, in the agent prompt. |
| `L79-L80` confidence, evidence (61w) | Defines confidence levels; evidence is quoted, located and reproducible. | both reviewers | Per Finding. | O7 | prose only | both agents L16 | followed (omp also forced a numeric confidence) | KEEP | "No location, no Finding" is the core honesty rule. |
| `L81` Decisions cited by ID (83w) | Name a Decision by ID and record; cite both places for a contradiction. | both reviewers | When a Finding concerns a Decision. | O3, O7 | prose only | `spec-reviewer.md` L39, L41, L59; `change-reviewer.md` L50 | followed for D-chat-ui.33. F3 did not name D-conversation-delete-search.9, which its recommendation changed | SHRINK to about 40w | Four cases fit one sentence. |
| `L82-L83` the reading comes first; Inputs read (132w) | Restates the summary-section and Inputs-read rules. | both reviewers | none | as rows `L6-L12` and `L14-L23` | prose only | L9, L14-L23 here | followed | SHRINK to about 15w | Restates the template above it. |
| `L84-L85` change my mind; Disposition pending (68w) | Name one checkable fact; leave the Disposition pending. | both reviewers | Per Finding. | O7 | prose only | both agents' Output sections; `review.md` L37 | followed | SHRINK to about 30w | The second half describes the main session's job. |
| `L86-L87` report path; not assessable (53w) | Write to the path the context names; mark dimensions you could not assess. | both reviewers | When writing. | O7: no guessed dimension | Path: `prep_review.py` L380, L481 | both agents' ground rules and Output | followed | SHRINK to about 25w | The foreign-path detail belongs with the foreign-plan piece. |
| `L88` nine dimensions, history (26w) | Old eight-dimension reports stay valid. | both reviewers | never | none | nothing | none | not applicable | DELETE | History. A reviewer cannot rewrite an old report anyway. |
| `L90-L108` final message (133w) | Return only a header line, the report path, the Findings table and unassessable dimensions. | both reviewers; the main agent reads it | Last step. | O7: the hand-off is the reviewer's table, not prose | prose only | `review.md` L27 | followed exactly, next to omp's JSON payload | SHRINK to about 90w | One example row is enough. |

### Totals

- Words now: 1,361.
- KEEP 457, SHRINK 724, SCRIPT 104, MOVE 46, DELETE 26 (4 words are headings).
- After treatment: about 805 words.

### Kernel

- Write one new file, at the path the Review context names, and no other file.
- The header lists exactly what you read and the evidence you ran. Do not write "none" for something you did not look for.
- Open with your own summary of the plan or the Change.
- Give all nine dimension rows. Write `not assessable (<why>)` instead of guessing.
- Each Finding starts `### <ID> · <title>` and has: Dimension, Severity, Confidence, Where, Problem, Evidence, Failure scenario, Recommendation, Would change my mind, `**Disposition**: _(pending)_`.
- No location, no Finding.
- Use the severity scale as defined.
- A recommendation that adds something names the need it serves or a concrete failure case.
- Cite Decisions by ID.
- The final message is the table and nothing else.

### Load points

A reviewer needs the Finding rules while it judges and the template only when it writes. A split in two fits:

| Piece | First needed | Words (estimate) |
| --- | --- | --- |
| Finding rules: fields, severity, confidence, evidence, need rule, Decision IDs | The first Finding | 300. Small enough to sit in the agent prompt |
| Report skeleton: header, summary sections, dimension table, final message | Writing the report | 450. prep can write the skeleton into the report path, so the reviewer fills a file instead of reproducing a format |
| Previous-run table | The context names a previous run | 46 |

### Problems

1. **The example contradicts itself.** Its summary says "No webhook handler exists today" (L20). Its Finding SR2-F1 quotes that handler's code at `stripe.py:47` and a `graphify path` through it (L54-L58). It is a Change Review Finding inside a Spec Review report.
2. **The Spec Review example marks Functional Correctness `assessed`** (L29). `spec-reviewer.md` L34 says it is always `not assessable (nothing built yet)`. The trial's reviewer copied the example and filed its one Major Finding there.
3. **The example header lists Sonar and a Scenario check as Spec Review evidence** (L11). Only a Change Review has them.
4. **L78 is one of eight copies** of the failure-mode rule.
5. **No rule makes a recommendation name the Decision it changes.** That gap is why D-conversation-delete-search.9 went stale in the trial.
6. **Bookkeeping Findings pass the need rule.** F5 asked for a status column to be updated, citing only "precedent". The trial report itself recommends deleting that column.
7. **L85 sends the reviewer to `review.md`**, a file for the main session.
8. **A harness can add a verdict.** L3 says there is no overall verdict. omp's `reviewer` agent has a fixed output schema with `overall_correctness`, and the main agent relayed part of it.

---

## 3. `agents/spec-reviewer.md` (2,603 words)

Reader: the Spec Reviewer, as its prompt. Trial: never read by any model.

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L5` frontmatter (47w) | Names the agent; dispatch only from `/spec-review`. | harness; main agent sees the description | Agent listing. | none (routing) | harness | `review.md` L8 | never read. omp answered `Unknown agent "spec-reviewer"` | KEEP | The harness needs it. |
| `L6-L8` role and skill path (63w) | You are an independent judge with no stake in the plan. | Spec Reviewer | Start. | O7 (independence) | prose only | the context repeats the skill path (`prep_review.py` L233) | never read. The improvised prompt said "You are the independent Spec Reviewer" | KEEP | Short. |
| `L10-L16` ground rules (114w) | Need a Review context; write one file; read-only shell; stop if graphify fails; no evidence, no Finding. | Spec Reviewer | Start, and before any write. | O7 (the judge edits nothing); O4 (L15: no duplicate claim without the graph); O8 (L16: no padded Findings) | L12: the skill stops first (`spec-review/SKILL.md` L11; `prep_review.py` exit 1). L15: `prep_review.py` L138-L159 stops before dispatch. L13-L14: prose plus partial tool limits (`render-adapters.js` L31, L34) and the later `git status` (`review.md` L116) | `change-reviewer.md` L12-L16; `finding-format.md` L80 | never read. The reviewer had `bash`, `task` and IDE tools, wrote its report with a shell heredoc, and first tried to create `.specs/tmp-probe.txt` through `mcp__pycharm_create_new_file` (session events 72-77). That failed only because the IDE had another project open | KEEP | Each line is short and guards the review's independence. |
| `L20-L21` read first, 1-2 (41w) | Read `finding-format.md`, `standards.md`, then the plan files. | Spec Reviewer | Start. | Precondition for every check | prose only | context lists the plan files (`prep_review.py` L300) | never read. The improvised prompt named both references; the reviewer read them | KEEP | A Spec Reviewer uses about 865 of `standards.md`'s 2,011 words. |
| `L22-L27` read first, 3: the read rule (252w) | Read `decisions.md` completely; run discovery; read the feature's records and the project-binding ones. | Spec Reviewer | Start. | O3: the plan is judged against the Decisions that bind it. The Session path feeds the O7 checks | prose only. prep lists only the feature's own records (`prep_review.py` L191-L204, L302) and a `context.md` (L304). It does not check `fd`, run the listings, or list project-binding records | `decisions.md` L11-L100 (the source this restates); `change-reviewer.md` L23-L27; `standards.md` L17 | never read. No `decisions.md`, no `fd` listing, no `summary.md`. The reviewer opened the feature's record and `chat-ui.md` because the main agent named them. Those two happen to be the exact set the read rule selects. "Outside sources: none" was written unchecked | SCRIPT, prose to about 60w | prep can check `fd`, run both listings, and print the records to open: `summary.md` rows with Status `active` and either the feature in Specs, or Binds `project` with Areas `*` or overlapping the plan's paths. It can list the legacy sources that exist and the index problems of `decisions.md` L63-L67. The reviewer then reads what the context lists, and `decisions.md` (1,844w) leaves its reading load. |
| `L28` previous run (47w) | Report earlier Findings as resolved or open; do not re-raise a rejected one. | Spec Reviewer | Only when the context names a previous run. | O7 (respects the human's Dispositions) | prose only | `finding-format.md` L41-L48 | not exercised (first run) | MOVE | Trigger: `Previous run:` is not `none`. prep can print this instruction next to the path. |
| `L29` Reviewer Lessons (27w) | Do not raise what a confirmed reviewer Lesson rules out. | Spec Reviewer | Only when the context lists Lessons. | none | prose only | `lessons.md` | not exercised (none existed) | MOVE | Trigger: the Reviewer Lessons block is not empty. |
| `L30` `CONTEXT.md` (30w) | Read the domain model. | Spec Reviewer | Start. | none directly; feeds L68-L70 | prose only | `change-reviewer.md` L30 | never read. The improvised prompt listed `CONTEXT.md`; the reviewer never opened it | KEEP | A glossary is short and makes the plan readable. |
| `L32-L34` Functional Correctness (22w) | Mark Functional Correctness not assessable: nothing is built. | Spec Reviewer | Writing the dimension table. | none (a dead row in every Spec Review) | prose only | contradicted by `finding-format.md` L29 | never read. The report says "assessed, 1 Finding" | KEEP | Needed while the nine-row table exists. |
| `L36-L39` Practical Judgment (128w) | Search for a Redundant Feature; question the request; find conflicts with active Decisions. | Spec Reviewer | Judging. | O4 (L37), O6 (L38), O3 (L39) | prose only. `graph_queries.py` L101-L115 supplies candidates | `standards.md` L126-L132; `CONTEXT.md` L93-L95; `decisions.md` L57 | never read. The improvised prompt asked for "reuse claims" and "conformance to active Decisions". The reviewer ran one `symbols --match` query and found F3 | KEEP (about 110w without the emphasis sentence) | The check with the highest payoff before code exists. |
| `L40-L43` Thought Partnership (135w) | Flag high-impact agent Decisions, branches never asked, ambiguous criteria. | Spec Reviewer | Judging. | none by name. Nearest: O7 (the agent's own behavior-changing choices are surfaced) and O1 (criteria that read two ways) | prose only | `specify.md` L226-L230; `GRILLING-RECORD-FORMAT.md` L97 | never read. The report says "assessed, 0" and shows no pass over the seven agent Decisions (D-...6 to .12) | KEEP | See Problems 2: L41 and L42 disagree about confirmed defaults. |
| `L44-L48` Verification core (156w) | Scenarios are concrete, observable and about behavior; failure modes follow the records; the test plan can prove every Scenario. | Spec Reviewer | Judging. | O5 (L45, L46, L48); O8 (L47) | `validate_spec.py` checks structure only. `validate_tasks.py` L252-L267 checks that each Scenario is assigned to a Task, not that the Task can prove it | `standards.md` L101-L109; `specify.md` L191-L192 | never read. The improvised prompt covered "Scenarios as the test contract" and "task granularity/coverage/dependencies". Result: mistakes 5 and 7 found, mistake 3 missed | KEEP | L48 is the line that should catch mistake 3 and is too general to do it. Twenty-five words would make it concrete: each step of a Task's Scenarios must be served by code that Task or an earlier one builds. |
| `L49-L55` Changes to Earlier Specs (220w) | Check each row of that section against the earlier spec and its tests. | Spec Reviewer | Only when `spec.md` has `## Changes to Earlier Specs`. | O5, O1: earlier promises and their tests are not silently broken | Row soundness: prose only. After Execute: `validate_scenarios.py` L130-L140 | `specify.md` L196-L218; `tasks.md` L149; `implement.md` L118-L126 | not exercised (no such section) | MOVE | Trigger: prep finds the heading in `spec.md` and names the piece. |
| `L56` the criteria as a set (82w) | Run the two requirement-set checks defined in `specify.md`. | Spec Reviewer | Judging. | O1 (conflicting criteria); O8 (surprising behavior becomes a question) | prose only | `specify.md` L32-L39, L232 | never read; not done | SHRINK to about 55w | It spends 82 words on not restating two checks, and sends the reviewer into a 6,236-word file for 220 of them. Stating both checks inline is shorter. |
| `L57` Engineering Craft (28w) | The design fits the architecture and Repo Standards; no planned duplicates; sane tasks. | Spec Reviewer | Judging. | O3, O4 | prose only | `standards.md` L9-L25 | never read. F3 is this kind of Finding | KEEP | Short. |
| `L58-L60` Truthful Reporting (152w) | Re-run the plan's Claims; walk the Session path against the Spec; flag Spec content with nothing behind it. | Spec Reviewer | Judging. | O7; O4 (reuse Claims); O3 and O6 (the Spec holds what was decided, and no more) | prose only | `standards.md` L140 | never read. This block names the checks for mistakes 1 and 6, and neither was caught. Details in section 8 | KEEP, with two SCRIPT helpers | (a) prep already requires graphify (`prep_review.py` L138-L143), so it can flag a plan that says graphify is missing. (b) `validate_spec.py` can require every `## Unchanged Behavior` criterion to cite a Decision ID that exists. The prose stays. |
| `L61-L67` Communication: record completeness (202w) | Guard the Grilling Record: trade-offs, bundled Decisions, options, Context, status. | Spec Reviewer | Judging. | none of O1-O9. The file says why it exists: "no script checks it" | prose only | `GRILLING-RECORD-FORMAT.md` L94-L104 (the author's copy of the same rules) | never read; not done. The record had bundled agent Decisions (D-...7, .9, .10) and a `## Review` placeholder | SCRIPT, prose to about 40w | Mechanical parts: five fields per Decision, a Trade-off that is not blank, Options, Recommended and Answer in each question block, a Purpose line, no placeholder in Consequences or Related, Status `active`, a row in `summary.md`. "Bundled Decision" and "thin Context" stay as judgment. |
| `L68` Problem Statement (37w) | The Problem Statement states the purpose and names the core. | Spec Reviewer | Judging. | O6 indirectly: the Simplicity check at L79 needs a named core | prose only | `specify.md` L97 | never read. The plan had both | KEEP (about 25w) | L79 depends on it. |
| `L69-L70` names against `CONTEXT.md` (68w) | Flag plan names that contradict the glossary, and settled entries missing from it. | Spec Reviewer | Judging. | none | prose only | `change-reviewer.md` L64; `domain-modeling/SKILL.md` L49-L53 | never read; not done | MOVE or SCRIPT (15w stay) | Serves no outcome and has no natural trigger. A script can grep the plan for the glossary's `_Avoid_` words. The owner decides whether the rest stays. |
| `L71-L75` Production Risk (100w) | Judge security, data and operations risk in the approach, with a concrete case. | Spec Reviewer | Judging. | O1, O8 | prose only | `finding-format.md` L78; `change-reviewer.md` L72-L76 | never read. "assessed, 0", which fits a local dummy API | SHRINK to about 55w | L75 (61w) is the failure-mode rule again. |
| `L76-L82` Simplicity (196w) | Flag anything no need asks for; coupling both ways; the recommendation removes. | Spec Reviewer | Judging. | O6; O2 (L80, 30 words) | prose only | `SKILL.md` L41; `CONTEXT.md` L79-L89, L175; `finding-format.md` L77; `change-reviewer.md` L77-L83 (near-identical text) | never read. "assessed, 0". KEEP-01 and its Task went through | SHRINK to about 150w | The need definition and the `SKILL.md` citation are copies. |
| `L84-L89` plan kinds (134w) | Native: every check applies. Legacy: skip the record checks. | Spec Reviewer | Only for a legacy plan. | none (prevents noise Findings) | `spec_is_native` (`scenarios_lib.py` L95-L97) decides the kind | `decisions.md` L104-L119; `CONTEXT.md` L51-L57 | not exercised | MOVE | Trigger: the spec has no `**Grilling Record**:` line. prep knows this (`prep_review.py` L306). |
| `L91-L98` a foreign plan (187w) | Judge a foreign plan's content only; never its format; never edit it. | Spec Reviewer | Only when the context says `foreign`. | none on a normal run | `prep_review.py` L333-L363 skips validators and writes nothing | `decisions.md` L112-L119; `SKILL.md` L38; `specify.md` L121-L129; `review.md` L46, L90; `finding-format.md` L86 | not exercised | MOVE | Trigger: the context's `Plan: ... · foreign` line (L353). |
| `L100-L111` searching (57w) | Search by concept words and synonyms; read candidates before calling a duplicate. | Spec Reviewer | During the Redundant Feature search. | O4 | `graph_queries.py` L101-L115 | `standards.md` L126-L132 (same commands, same money example) | never read. The reviewer ran one `symbols --match` query, which was enough for a 70-line API | KEEP | The commands are the useful part. |
| `L113-L115` output (75w) | Write the report in the format, with summary sections and pending Dispositions. | Spec Reviewer | End. | as `finding-format.md` | prose only | `finding-format.md` L82, L85, L90-L108 | never read. The report conformed from `finding-format.md` alone | SHRINK to about 30w | Restates the format file. |

### Totals

- Words now: 2,603.
- KEEP 1,010, SHRINK 453, SCRIPT 454, MOVE 683, DELETE 0 (3 words are headings).
- After treatment: about 1,445 words in the prompt (KEEP 1,010, SHRINK 290, SCRIPT 100, trigger lines 45). 683 words sit in on-demand pieces.

### Kernel

- With no Review context, or one that says `STOP:`, reply with that line and stop.
- Write only the report file. The shell is read-only. Never commit.
- Read the plan files and every record the context lists, in full, the Session path included.
- Functional Correctness is `not assessable (nothing built yet)`.
- Search the codebase by concept for the capability the plan adds and for each planned component. Quote both places before calling something a duplicate.
- Re-run every factual Claim the plan makes about the codebase or its tools. A Claim that fails is a Finding.
- Walk the Session path answer by answer. Every answer is in the Spec, and every criterion and row has an answer, an existing capability or a standard behind it.
- Each Scenario has concrete values, a state the public interface can produce and an outcome it can show. The Task that proves it has everything its steps call, built in that Task or an earlier one.
- A risk Finding needs a concrete case. An accepted risk is not raised, a handled risk with no Scenario is Major, an unaddressed risk is a question for the user.
- Simplicity: flag what no need asks for, and recommend the removal.

### Load points

A reviewer is one run, so step-by-step loading helps little. Loading by condition helps: prep knows every condition before the reviewer starts.

| Piece | Loaded when | Words (estimate) |
| --- | --- | --- |
| Core prompt: role, ground rules, read list, the dimension checks, searching, output | always | 1,400 |
| Changes to Earlier Specs | `spec.md` has that section | 220 |
| Legacy plan | `spec.md` lacks the `**Grilling Record**:` line | 104 |
| Foreign plan | the context says `foreign` | 187 |
| Previous run, Reviewer Lessons | the context has them | 74, or two lines printed by prep beside the data |
| Record and glossary audit | the record script reports a problem, or the human asks | 110 |

prep already works this way in two places: it prints the instruction for `--unverified` and for a missing Spec Review inside the context (`prep_review.py` L441, L475).

### Problems

1. **L41 and L42 disagree about confirmed defaults.** L41 says every agent Decision that changes behavior, data or cost "should have been decided by the human" and is a Finding. L42 says a default listed at the shared-understanding check is settled. In the trial, D-...6, .7 and .8 change behavior, were listed as defaults, and the user confirmed them. The file gives no rule for that case.
2. **"The context tells you which kind of plan you are reviewing" (L86) is true only for a foreign plan.** prep never prints "native" or "legacy". A legacy plan shows only through a `Decisions log:` line (`prep_review.py` L307).
3. **The read rule is written twice for the reviewer:** 252 words here and 1,844 in `decisions.md`, which L22 calls "the one source of the rule".
4. **L56 and L49-L55 send the reviewer into `specify.md`** (6,236 words) for 220 and 521 words. `SKILL.md` L23 teaches "read it completely (to EOF)".
5. **L76 cites "Critical Rule 13 in `SD/SKILL.md`"**, a file the reviewer is not told to read. The rule is restated in the same sentence. The number goes stale if `SKILL.md` is renumbered.
6. **L23 and L15 let the reviewer reply `STOP:`**, and `spec-review/SKILL.md` has no branch for that reply. `code-review/SKILL.md` L15 has one.
7. **L12 says "Your prompt starts with a Review context block".** omp prefixed the prompt with "Complete assignment thoroughly:". A literal reader could stop.
8. **Tools a harness may lack:** `graphify`, `fd`, `rg`, and the `spec-reviewer` agent type itself.
9. **The failure-mode rule appears twice in this one file** (L47, L75), and the reviewer meets it twice more in `finding-format.md` L78 and `standards.md` L105-L109. That is about 325 words for one rule.
10. **L61 states its own weakness:** "no script checks it, so you are its completeness guard". Nine of ten Communication lines are mechanical checks.

---

## 4. `agents/change-reviewer.md` (2,129 words)

Reader: the Change Reviewer, as its prompt. Trial: not exercised in any row, because the Change Review was not run. The Trial column says so once here and is left out of the table.

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L5` frontmatter (52w) | Names the agent; dispatch only from `/code-review`. | harness; main agent | Agent listing. | none (routing) | harness | `review.md` L8; `implement.md` L378 | KEEP | The harness needs it. |
| `L6-L8` role and skill path (87w) | You judge a built, verified Change you did not write. | Change Reviewer | Start. | O7 (independence) | prose only | context repeats the path (`prep_review.py` L233) | KEEP | Sets what the Verifier already covered. |
| `L12`, `L14-L16` ground rules (101w) | Need a Review context; write one file; read-only shell; no tests; no evidence, no Finding. | Change Reviewer | Start, and before any write. | O7, O8 | L12: the skill and prep stop first. The rest: prose, partial tool limits (`render-adapters.js` L31, L34), the later `git status` (`review.md` L116) | `spec-reviewer.md` L12-L16 | KEEP | As for the Spec Reviewer. |
| `L13` SonarQube is required (45w) | With no SonarQube tools, reply `STOP` and write nothing. | Change Reviewer | Start. | Evidence for O1 and O5; not an outcome itself | prose, checked twice: here and in `code-review/SKILL.md` L10 | `code-review/SKILL.md` L10 | SHRINK to about 25w | Second check of one fact. A harness without SonarQube can never run a Change Review. |
| `L20-L22` read first, 1-3 (50w) | Read the two references, the diff and log, and the Spec folder. | Change Reviewer | Start. | Precondition for every check | prose only | context gives the diff command (`prep_review.py` L469) | KEEP | See Problems 1 on the diff. |
| `L23-L27` read first, 4: the read rule (173w) | Read `decisions.md` completely; run discovery; open the active records for the changed paths. | Change Reviewer | Start. | O3 | prose only. The Change context has no `Grilling Records:` line at all: `prep_change` (L410-L500) never calls `feature_records` | `decisions.md` L11-L100; `spec-reviewer.md` L22-L27 | SCRIPT, prose to about 50w | prep holds the exact changed paths (`prep_review.py` L418). The record list is a string-prefix test against `summary.md`. |
| `L28-L29` previous run, Lessons, Scenario check (59w) | Report earlier Findings; skip what Lessons rule out; use the Scenario check. | Change Reviewer | Previous run and Lessons: only when the context has them. | O7 | prep prints all three (L482, L493-L499) | `spec-reviewer.md` L28-L29 | MOVE 45w, KEEP 14w | Triggers: `Previous run:` is not `none`; the Lessons block is not empty. |
| `L30` `CONTEXT.md` (30w) | Read the domain model. | Change Reviewer | Start. | none directly | prose only | `spec-reviewer.md` L30 | KEEP | Short. |
| `L32` `--no-spec` (59w) | Without a Spec, mark Spec-dependent dimensions not assessable. | Change Reviewer | Only with `--no-spec`. | none on a normal run | prep prints the gist (`prep_review.py` L467) | `review.md` L48 | MOVE | Trigger: the context says `Feature: none (--no-spec)`. |
| `L34-L39` SonarQube evidence (131w) | Identify the project, check freshness, pull issues, hotspots, duplications, coverage. | Change Reviewer | Start of judging. | O1 (issues, vulnerabilities); O5 (coverage); Textual Duplicates | prose only | the SonarQube server's own project-key rules, which differ | KEEP (about 110w) | Evidence the reviewer cannot produce itself. |
| `L41-L46` Functional Correctness (110w) | Trace two or three risky Scenarios; hunt bugs outside the criteria; need a concrete case. | Change Reviewer | Judging. | O1; O8 (boundaries, empty and null inputs, error paths, concrete cases only) | prose only. The Verifier covers what Scenarios state | `validate.md` | SHRINK to about 65w | L46 (65w) is the failure-mode rule, first of three copies in this file. |
| `L47-L48` Practical Judgment: scope and drift (28w) | Flag scope creep, unrequested behavior and drift from the reviewed plan. | Change Reviewer | Judging. | O9, O6, O3 | prose only | `coding-principles.md` L21, L51 | KEEP | The only line that checks O9. See Problems 2. |
| `L49-L53` Practical Judgment: active Decisions (185w) | Flag code that contradicts an active Decision that was not rewritten. | Change Reviewer | Judging. | O3 | prose only | `decisions.md` L57; `finding-format.md` L81 | SHRINK to about 100w | The worked example (about 50w) and the restated citation rules go. |
| `L54` Thought Partnership (59w) | Flag purpose-bearing ambiguity the implementer settled alone. | Change Reviewer | Judging. | none by name. Nearest: O7 (a deviation nobody confirmed) | prose only | `coding-principles.md` L10-L11 | KEEP | It points at a two-line rule in another file. Quoting the two lines is cheaper than the pointer. |
| `L55-L57` Verification: test quality (57w) | Judge each test: Behavior Test or Implementation-Coupled; would it pass when wrong. | Change Reviewer | Judging. | O5 | `validate_scenarios.py` covers IDs, drift and Unclaimed Tests; quality is prose only | `standards.md` L82-L99 | KEEP | The heart of O5. |
| `L58` Verification: failure modes (91w) | Failure modes follow the Grilling Records. | Change Reviewer | Judging. | O8 | prose only | seven other places (see `finding-format.md` L78) | KEEP as the one copy | Drop the copies at L46 and L76. |
| `L59` deleted tests (38w) | A deleted test was unclaimed or broke the rule, and has a `Removed test:` line. | Change Reviewer | Judging. | O5, O7 | prose only | `standards.md` L118-L120; `implement.md` L95-L96 | KEEP, with a SCRIPT helper | prep can list test functions deleted in the range and whether a commit body names each. |
| `L60` Legacy Paths (24w) | Run `graph_queries.py test-only` and look for old-beside-new code. | Change Reviewer | Judging. | O6, O9 | the command: `graph_queries.py` L182-L205; running it is prose | `standards.md` L45 | SCRIPT, prose to about 15w | prep can run it and paste the output, as it does for the Scenario check. |
| `L61-L63` Engineering Craft (53w) | Find Semantic Duplicates; check design fit, Repo Standards, smells, Sonar issues. | Change Reviewer | Judging. | O4 (L62); O3 (L63); O2 and O6 through the Smell Baseline | `graph_queries.py` L146-L179 supplies candidates; judgment is prose | `standards.md` L9-L46, L126-L132 | KEEP 27w; SCRIPT 26w to about 15w | prep can run `dup-candidates --since <base>`. |
| `L64` names against `CONTEXT.md` (47w) | Flag added names that contradict the glossary. | Change Reviewer | Judging. | none | prose only | `spec-reviewer.md` L69 | MOVE or SCRIPT (10w stay) | A grep for `_Avoid_` words over added lines. |
| `L65-L70` Truthful Reporting (195w) | Audit the Claims: done tasks, traceability, commit lines, user choices, Spec Review Findings. | Change Reviewer | Judging. | O7; O4 (`Searched:` lines); O3 (L69) | prose only. prep reports a missing or undisposed Spec Review (L473-L479) | `standards.md` L138-L140; `implement.md` L298-L302 | SHRINK to about 150w | L69 takes 105 words for one check. |
| `L71` Communication (15w) | Commit bodies explain why; choices are commented. | Change Reviewer | Judging. | none | prose only | `implement.md` | KEEP | Serves no outcome. It stays only while the nine-row table needs a meaning for the row. |
| `L72-L76` Production Risk (112w) | Judge security, data and operations risk in the code, with a concrete case. | Change Reviewer | Judging. | O1, O8 | prose; Sonar hotspots | `spec-reviewer.md` L71-L75 | SHRINK to about 55w | L76 (61w) is the failure-mode rule a third time. |
| `L77-L83` Simplicity (253w) | Flag what the Change adds that no need asks for; coupling both ways; remove. | Change Reviewer | Judging. | O6; O2 (L81, 38 words); O9 (L78) | prose only | `spec-reviewer.md` L76-L82 (near-identical); `SKILL.md` L41; `finding-format.md` L77 | SHRINK to about 180w | The need definition and the citation are copies. |
| `L85-L87` output (64w) | Write the report in the format, with the summary section and pending Dispositions. | Change Reviewer | End. | as `finding-format.md` | prose only | `finding-format.md` L82, L85, L90-L108 | SHRINK to about 30w | Restates the format file. |

### Totals

- Words now: 2,129.
- KEEP 781, SHRINK 964, SCRIPT 223, MOVE 151, DELETE 0 (10 words are headings).
- After treatment: about 1,500 words in the prompt (KEEP 781, SHRINK 605, SCRIPT 80, trigger lines 30).

### Kernel

- With no Review context or a `STOP:` one, stop. With no SonarQube tools, reply `STOP: SonarQube MCP is not available`.
- Write only the report. Do not run tests or builds.
- Read the code diff, the Spec folder and the records the context lists.
- Hunt bugs outside the criteria: boundaries, empty and null inputs, error paths. Trace two or three risky Scenarios through the code.
- For each test the Change adds or changes: does it assert the Scenario's exact outcome, would it pass under a plausible wrong implementation, would a behavior-preserving refactor break it.
- Search each new symbol by concept for an existing equivalent.
- Compare the Change with `design.md` and with every active Decision opened. A contradiction no `Changed` line covers is a Finding with the Decision ID and `file:line`.
- Audit the Claims: done Tasks have commits and meet their Done-when, `Searched:` and `Removed test:` lines are true, the user's choices are implemented, Spec Review Findings were addressed.
- Flag anything the Change adds or touches that the Spec and `tasks.md` do not ask for.
- A risk Finding needs a concrete failure case. An unaddressed risk is a question for the user.

### Load points

| Piece | Loaded when | Words (estimate) |
| --- | --- | --- |
| Core prompt | always | 1,450 |
| `--no-spec` | the context says so | 59 |
| Previous run, Reviewer Lessons | the context has them | 45, or two lines printed by prep |
| Glossary names | a script reports `_Avoid_` hits | 47 |

### Problems

1. **`git diff` over the range makes the reviewer read the plan twice.** On the trial's Change the full diff is 11,713 words and its code and tests are 1,183. The other 10,530 are `.specs/` files that step 3 (L22) has it read again.
2. **The drift check at L48 is noisy by construction and lacks its input.** The Change context does not give the spec-review commit. The diff is never empty on a normal run, because accepted Spec Review Findings, task ticks, traceability and `validation.md` all change `.specs/features/<feature>/` after the reviewed commit.
3. **The Change context names no Grilling Record.** The Spec context does (`prep_review.py` L302). The Change Reviewer must derive the list from `summary.md` by hand.
4. **SonarQube availability is checked twice** (`code-review/SKILL.md` L10 and L13 here), and the agent's project lookup (L36) differs from the lookup order in the SonarQube server's own instructions.
5. **The failure-mode rule appears three times in this file** (L46, L58, L76) and twice more in the two references: about 390 words for one rule.
6. **L54 points at "the doubt rule in `coding-principles.md`"**, two lines in a 642-word file.
7. **L77 cites `SD/SKILL.md` Rule 13**, as in the Spec Reviewer.
8. **Nothing here mentions `--unverified`.** Only prep's context line carries it (`prep_review.py` L441). That works, and it is the pattern the other conditional parts could follow.
9. **Tools a harness may lack:** the SonarQube MCP, `gh pr view`, `graphify`, `fd`, `rg`, and the `change-reviewer` agent type.
10. **No check asks whether the Change re-implements something an installed library or framework provides.** Neither reviewer, nor `finding-format.md`, `review.md` or `standards.md`, contains the words "library" or "framework" in that sense. The graph covers the repository's own code only.

---

## 5. `skills/spec-review/SKILL.md` (125 words)

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L6` frontmatter (35w) | Human-only trigger for a Spec Review. | harness | The user types `/spec-review`. | none (human control) | Claude Code: `disable-model-invocation`. opencode: rendered as a command and denied as a skill (`render-adapters.js` L84-L135). omp: nothing; GLM opened the file itself after the user typed the command as text | `docs/adr/0001` | read | KEEP | The harness needs it. |
| `L8` preamble (22w) | Defines `SD` and `<arguments>`. | main agent | Start. | none | rendered by `render-adapters.js` L62-L67 | none | followed | KEEP | Needed to run the script. |
| `L10-L12` step 1 (33w) | Run `prep_review.py spec`; on exit 1 show the `STOP` message and stop. | main agent | Start. | Preconditions: a fresh graph (O4 evidence) and a committed plan (the judge cannot silently change it) | script: `prep_review.py` L366-L395, L503-L525 | none | followed | KEEP | This is where a script carries the preconditions. |
| `L13` step 2 (24w) | Give the `spec-reviewer` subagent the context verbatim; add nothing. | main agent | After prep. | O7: the author does not frame its own review | prose only. A harness may lack the agent type | `code-review/SKILL.md` L14 | broken (mistake 2). omp answered `Unknown agent "spec-reviewer". Available: scout, reviewer, security-reviewer, task, sonic`. GLM retried with `reviewer` and appended 160 words of its own scope and criteria | KEEP, plus SCRIPT | Add one line for a missing agent type. Stronger: prep prints the reviewer's whole prompt (the agent file's body plus the context), so any generic sub-agent receives the real instructions and "verbatim" is the only rule left. |
| `L14` step 3 (11w) | Then follow `review.md` from "After a reviewer returns". | main agent | The reviewer returns. | as `review.md` | prose only | `code-review/SKILL.md` L15 | followed | KEEP | No branch for a reviewer reply that starts with `STOP:`. |

### Totals

Words now 125. KEEP 125. After treatment: about 150 (two added lines).

### Kernel

- Run `prep_review.py spec <arguments>` from the repository root. On exit 1, show the message and stop.
- Give the reviewer the Review context verbatim and add nothing.
- If the harness has no `spec-reviewer` agent, stop and tell the user. Do not write your own reviewer prompt.
- If the reviewer's reply starts with `STOP:`, show it and stop.
- Otherwise follow the after-review steps.

### Load points

The file is already one step-sized piece. Its step 3 is the load point for piece B of `review.md`.

### Problems

1. Step 2 names an agent type and has no rule for when it is missing.
2. Step 3 has no `STOP:` branch, although `spec-reviewer.md` L15 and L23 produce that reply.
3. In omp the file is not a command. The model can open it by itself, so "only the human starts a review" is prose only there.

---

## 6. `skills/code-review/SKILL.md` (213 words)

Trial: not exercised.

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L6` frontmatter (46w) | Human-only trigger for a Change Review, with its flags. | harness | The user types `/code-review`. | none (human control) | as for `spec-review` | `docs/adr/0001` | not exercised | KEEP | The harness needs it. |
| `L8` preamble (20w) | Defines `SD` and `<arguments>`. | main agent | Start. | none | rendered | none | not exercised | KEEP | Needed. |
| `L10` step 1 (49w) | With no SonarQube tools, tell the user and stop. | main agent | Start. | Evidence precondition for O1 and O5 | prose only: the model inspects its own tool list | `change-reviewer.md` L13 | not exercised | KEEP | A script cannot see MCP tools. It blocks every Change Review on a harness without SonarQube. |
| `L11-L13` step 2 (52w) | Run `prep_review.py change`; on exit 1 show the `STOP` message; append the Sonar project. | main agent | After step 1. | Preconditions: clean tree, a Verifier PASS, a fresh graph | script: `prep_review.py` L410-L500 | none | not exercised | KEEP | Script-carried. |
| `L14` step 3 (24w) | Give the `change-reviewer` subagent the context verbatim; add nothing. | main agent | After prep. | O7 | prose only | `spec-review/SKILL.md` L13 | not exercised | KEEP, plus the same fix | Same gap as the Spec Review skill. |
| `L15` step 4 (22w) | If the reply starts with `STOP:`, show it; otherwise follow `review.md`. | main agent | The reviewer returns. | as `review.md` | prose only | none | not exercised | KEEP | The branch `spec-review` lacks. |

### Totals

Words now 213. KEEP 213. After treatment: about 230.

### Kernel

- No SonarQube tools: tell the user and stop.
- Run `prep_review.py change <arguments>` without the `--sonar-project` pair. On exit 1, show the message and stop.
- Give the reviewer the Review context verbatim and add nothing.
- If the harness has no `change-reviewer` agent, stop and tell the user.
- If the reply starts with `STOP:`, show it and stop. Otherwise follow the after-review steps.

### Load points

One step-sized piece. Step 4 loads pieces B and C of `review.md`.

### Problems

1. Step 3 has the same missing-agent gap.
2. SonarQube is a hard stop. If the work harness has no SonarQube MCP, the Change Review never runs there. The trial's omp session did list SonarQube tools.

---

## 7. Extra duty 1: the reading load of one review run

### Spec Reviewer

| What it reads | Words | Told by | Every run? |
| --- | --- | --- | --- |
| `agents/spec-reviewer.md` (its prompt) | 2,603 | harness | yes |
| Review context from `prep_review.py` | 122 in the trial | `spec-review/SKILL.md` L13 | yes |
| `references/finding-format.md` | 1,361 | L20 | yes |
| `references/standards.md` | 2,011 | L20 | yes. It uses about 865: section 1 (294), Scenario quality (136), Behavior or Implementation-Coupled (193), section 4 (241) |
| `references/decisions.md`, "completely" | 1,844 | L22 | yes |
| `references/specify.md`, "Requirement-Set Checks" L32-L40 | 220 (the file has 6,236) | L56 | yes |
| `references/specify.md`, step 3.6 L196-L219 | 521 | L49, L51 | only with `## Changes to Earlier Specs` |
| `SKILL.md`, Critical Rule 13 (L41) | 89 (the file has 3,900) | L76, as a citation | no; the rule is restated inline |
| `skills/tdd/mocking.md` | 1,054 | `standards.md` L68 ("holds the full rule") | second level; a plan review does not need it |

- **Fixed skill text: 8,161 words.**
- If the model opens whole files where a section is cited: 18,077 words (plus the rest of `specify.md` and all of `SKILL.md`). With `mocking.md`: 19,131.
- Project text on the trial's plan: `spec.md` 1,820, `design.md` 664, `tasks.md` 1,214, the feature's record 2,009, `summary.md` 346, `chat-ui.md` 6,245 (it binds the project with Areas `*`), `CONTEXT.md` 319. Total 12,617.
- **A compliant run on the trial's plan reads about 20,800 words**, before the harness's own system prompt (omp's was 5,231 words) and any search output.

What the improvised reviewer read of the skill instead: `finding-format.md` 1,361, `standards.md` 1,938 and `SKILL.md` 3,748 as returned by the tool, plus a 282-word prompt. That is 7,329 words of instructions against 8,161 for the intended path. The volume is the same. More than half of it was `SKILL.md`, which is written for the main agent, and none of it was the reviewer's checklist.

### Change Reviewer

| What it reads | Words | Told by | Every run? |
| --- | --- | --- | --- |
| `agents/change-reviewer.md` | 2,129 | harness | yes |
| Review context | 206 (measured, see below) | `code-review/SKILL.md` L14 | yes |
| `references/finding-format.md` | 1,361 | L20 | yes |
| `references/standards.md` | 2,011 | L20 | yes; it uses most of it |
| `references/decisions.md`, "completely" | 1,844 | L23 | yes |
| `references/coding-principles.md`, the doubt rule L7-L13 | 77 (the file has 642) | L54 | yes |
| `SKILL.md`, Critical Rule 13 | 89 (3,900) | L77, as a citation | no |
| `skills/tdd/mocking.md` | 1,054 | `standards.md` L68 | likely, to judge fakes |

- **Fixed skill text: 7,628 words.** Whole-file worst case: 13,147.
- Project text on the trial's Change: `spec.md` 1,809, `design.md` 664, `tasks.md` 1,352, `validation.md` 1,216, `spec-review-1.md` 1,843, the feature's record 2,009, `chat-ui.md` 6,245, `summary.md` 346, `CONTEXT.md` 319. Total 15,803.
- The diff: 11,713 words as the context's command prints it, of which 1,183 are code and tests.
- **A compliant run on the trial's Change reads about 24,600 words if it diffs code only, and about 35,100 if it runs the diff as written**, before SonarQube output and the system prompt.

### What `prep_review.py` puts into the Review context

Spec mode (`prep_review.py` L375-L394). Trial: 122 words.

| Line or block | Source | Size |
| --- | --- | --- |
| Repository, skill path | L229-L233 | 2 lines |
| Feature and scope; plan files | L299-L300 | 2 lines |
| Reviewed commit | L283 | 1 line |
| Run, report path, ID pattern; previous run | L380-L381 | 2 lines |
| Grilling Records: only the feature's own, from the Specs cell of `summary.md` | L191-L204, L302 | 1 line |
| Legacy decision source, when `context.md` exists; Decisions log, for a legacy plan | L304-L307 | 0 to 2 lines |
| Repo Standard sources and lint configs, matched from fixed name lists | L48-L58, L383-L384 | 2 lines |
| Graph refresh line | L153-L159, L385 | 1 line |
| Reviewer Lessons: output of `lessons.py list --status confirmed --audience reviewer` | L170-L175 | unbounded; 1 line in the trial |
| Structural checks: `validate_spec.py` and `validate_tasks.py` output | L178-L184, L309-L311 | each cut to 25 lines |

Change mode (L464-L500). Measured: 206 words, by running the script on a scratch clone of the trial project with `--base 5708a9b`.

| Line or block | Source | Size |
| --- | --- | --- |
| Repository, skill path, feature | L229-L233, L467 | 3 lines |
| Base, head, shortstat; diff command | L468-L469 | 2 lines |
| Verifier verdict, or the `--unverified` instruction | L433-L450, L470 | 1 line |
| Spec Review status and the IDs without a Disposition | L112-L128, L472-L479 | 1 line |
| Run, report path; previous run | L481-L482 | 2 lines |
| Repo Standard sources, lint configs, graph | L483-L485 | 3 lines |
| Commits (`git log --oneline`) | L461 | one line per commit, not capped |
| Reviewer Lessons | L493-L495 | unbounded |
| Scenario check: `validate_scenarios.py <feature> --since <base>` | L498-L499 | cut to 25 lines |

The context is small and exact. The reading load is in what the agent files add on top of it. Things the agent files need and the context does not carry:

- which other records to open (project-binding, with overlapping Areas);
- any Grilling Record at all, in Change mode;
- whether `fd` exists, and the discovery listings;
- the words "native" or "legacy";
- the spec-review commit for the drift diff (`change-reviewer.md` L48);
- the output of `dup-candidates` and `test-only`, which `change-reviewer.md` L60 and L62 tell the reviewer to run with arguments prep already holds;
- whether the spec has `## Changes to Earlier Specs`;
- a code-only diff command.

---

## 8. Extra duty 2: the nine dimensions against the nine outcomes

The dimensions are not the outcomes under other names. They are a different list. Four outcomes have no dimension of their own, three dimensions have no outcome, and one dimension is empty in every Spec Review.

### `agents/change-reviewer.md`

| Dimension | Lines, words | Outcomes it checks | Part that checks no outcome |
| --- | --- | --- | --- |
| Functional Correctness | L43-L46, 106w | O1 (L44-L45); O8 (L45 boundaries, empty and null inputs, error paths; L46 concrete cases only) | none |
| Practical Judgment | L47-L53, 214w | O9 and O6 (L48 scope creep, unrequested behavior); O3 (L48 drift; L49-L53 active Decisions) | none |
| Thought Partnership | L54, 59w | none by name. Nearest: O7, a deviation nobody confirmed | the whole dimension is about whether the human was asked |
| Verification | L55-L60, 217w | O5 (L56-L57, L59); O8 (L58); O6 and O9 (L60 Legacy Paths) | none |
| Engineering Craft | L61-L64, 101w | O4 (L62); O3 (L63); O2 and O6 (L63, through the Smell Baseline) | L64, names against the glossary |
| Truthful Reporting | L65-L70, 195w | O7; O4 (L68 `Searched:` lines); O3 (L69) | none |
| Communication | L71, 15w | none | all of it |
| Production Risk | L72-L76, 112w | O1 (security, data and operations defects); O8 (L76) | none, though no outcome names security or operations |
| Simplicity | L77-L83, 253w | O6; O2 (L81); O9 (L78) | none |

### `agents/spec-reviewer.md`

| Dimension | Lines, words | Outcomes it checks | Part that checks no outcome |
| --- | --- | --- | --- |
| Functional Correctness | L34, 22w | none: always `not assessable` | all of it |
| Practical Judgment | L36-L39, 128w | O4 (L37 Redundant Feature); O6 (L38 a simpler path); O3 (L39) | none |
| Thought Partnership | L40-L43, 135w | none by name. Nearest: O7 (L41 agent choices surfaced); O1 (L43 ambiguous criteria); O8 (unaddressed risks arrive here as questions) | L42, branches never asked |
| Verification | L44-L56, 458w | O5 (L45, L46, L48, L49-L55); O8 (L47, L56 surprising behavior); O1 (L56 conflicting criteria) | none |
| Engineering Craft | L57, 28w | O3; O4 (planned Semantic Duplicates) | "is the task breakdown sane?" |
| Truthful Reporting | L58-L60, 152w | O7; O4 (reuse Claims); O3 (L59); O6 and O9 (L60, content nobody decided) | none |
| Communication | L61-L70, 307w | O6 weakly (L68, the core must be named) | L61-L67 record completeness (202w) and L69-L70 glossary (68w) |
| Production Risk | L71-L75, 100w | O1, O8 | none |
| Simplicity | L76-L82, 196w | O6; O2 (L80) | none |

### Outcomes no dimension checks, or barely

| Outcome | Change Reviewer | Spec Reviewer |
| --- | --- | --- |
| O1 No bugs | Functional Correctness, Production Risk | only indirectly: nothing is built |
| O2 Low coupling | one bullet, L81 (38 words), plus the Smell Baseline by reference | one bullet, L80 (30 words) |
| O3 Respects the design | three dimensions | three dimensions |
| O4 Reuse | repository code only (L62, L68). **Libraries and frameworks: nothing** | repository code only (L37, L57). **Libraries and frameworks: nothing** |
| O5 Useful tests | Verification | Verification, on Scenarios |
| O6 Simplicity | Simplicity | Simplicity |
| O7 Honesty | Truthful Reporting | Truthful Reporting |
| O8 True edge cases | L45, L46, L58, L76 | L47, L56, L75 |
| O9 Minimal change | half a line, L48, plus L78. The surgical-change rules of `coding-principles.md` L28-L35 are checked nowhere | **none**: no check asks whether a Task touches more than the criteria need |

- **Fully unchecked:** the "libraries and frameworks" half of O4, in both reviewers; O9 in the Spec Reviewer.
- **Checked by one bullet:** O2 in both reviewers; O9 in the Change Reviewer.
- **Dimensions that check no outcome:** Communication in both (15 and 307 words); Thought Partnership in both, except by stretching O7; Functional Correctness in the Spec Reviewer.
- Production Risk maps to O1 only if "no bugs" includes security and operations.

The draft Decision D-fit-smaller-models.3 says the nine outcomes "are the outcomes the reviewers' dimensions score". That holds for five of nine (O1, O3, O5, O6, O7). The owner should know this before the audit is used to protect "what the dimensions score".

---

## 9. Extra duty 3: what the trial's reviewer missed that `agents/spec-reviewer.md` names

The reviewer received prep's 122-word context plus 160 words the main agent wrote: a role line, three files to read (`finding-format.md`, `standards.md`, `SKILL.md` "Sub-Agent Delegation"), and seven things to judge. Its report has five Findings.

### Missed, and the agent file names the check

| # | What was in the plan | The check in `agents/spec-reviewer.md` | What the reviewer did |
| --- | --- | --- | --- |
| 1 | spec.md L13: "`graphify` is not installed in this environment" (trial mistake 1) | L58: re-run the plan's Claims; "a Claim that does not hold is a Finding" | It ran `which graphify` and `graph_queries.py` itself (session events 60, 63), then wrote that the graph "confirm[ed] the spec's Existing Capabilities claim" (report L6). Truthful Reporting: 0 Findings |
| 2 | spec.md L188-L201: an `## Unchanged Behavior` section saying "The grill settled" it, with criterion KEEP-01 (trial mistake 6) | L59 (walk the Session path against the Spec), L60 ("Spec content with nothing behind it"), L77 (a Scenario no need asks for) | The Session path has five questions and a list of defaults (record L32-L59). None mentions the Title behavior. The reviewer accepted KEEP-01, corrected its expected value (F1) and asked for its Task to run first (F4). The review made the unrequested criterion stronger |
| 3 | Seven of twelve Decisions are `Decided by: agent` (D-...6 to .12). D-...6, .7 and .8 change what a caller sees. D-...10 leaves a delete endpoint without authentication | L41: go through every agent Decision and ask whether it changes behavior, data or cost | No pass over them is visible in the session. Thought Partnership: "assessed, 0". Caveat: the user confirmed D-...6 to .10 as listed defaults, and L42 may make them settled. The file is unclear on that case |
| 4 | Bundled agent Decisions: D-...7 (shape, order, no pagination, no excerpts), D-...9 (test directory and gate command), D-...10 (authentication, rate limiting, locking). A `## Review` section still holding `_(written when the grill closes)_` in an `active` record (L143) | L61-L67: the reviewer is the record's completeness guard | No Finding on the record. Its one Communication Finding (F5) is a stale status column |
| 5 | `CONTEXT.md` has the rule "The Agent keeps every Conversation's history". D-...3 adds a hard delete. The record says no rule changed (L156) | "Read first" step 6 (L30); L69-L70 | It never opened `CONTEXT.md`, although the improvised prompt listed it. I have not judged whether this is a real Finding; it is what the check would have put in front of the reviewer |
| 6 | Other planning material and other records | "Read first" step 3 (L22-L27): `decisions.md`, the `fd` listings, `summary.md` | None of the three. The header says "Outside sources: none" with nothing behind it. It read the right two records because the main agent named them |
| 7 | Nothing is built | L34: Functional Correctness is `not assessable (nothing built yet)` | "assessed, 1 Finding", following `finding-format.md` L29. F1 is a Verification Finding by L45 |
| 8 | Six criteria read as a set | L56: the two requirement-set checks | Not run; `specify.md` was never opened. I cannot say they would have found something |
| 9 | The reviewer's own conduct | L13 (one file), L14 (read-only shell) | It was told neither. It had `bash`, `task` and IDE tools, and tried to create `.specs/tmp-probe.txt` through `mcp__pycharm_create_new_file` (events 72-77). The IDE refused because it had `/home/joaoareias/code-environment` open |
| 10 | The scope of the review | `spec-review/SKILL.md` L13: "Add nothing" | The main agent's seven concerns replaced the nine-dimension checklist. The author framed its own review |

### Missed, and the agent file would probably not have helped

- **Trial mistake 3** (the delete Task came before the search Task, though DEL-01.S1 ends with a search). L48 and L57 cover it only in general words. The improvised prompt also asked for "task granularity/coverage/dependencies", and the reviewer still missed it. It found a different ordering problem (F4), and applying F4 left mistake 3 in place.
- **Trial mistake 8** (the Core's modules were never confirmed with the user). No check exists. D-...11 and .12 are low-impact agent Decisions, which L41 says are not Findings.
- **Trial mistake 12** (Q3 says the feature "has" a UI where it means "lacks"; `design.md` says `Status: Draft`). No check exists. The walk at L59 passes over Q3 and might have noticed.

### Caught without the agent file

- Trial mistake 5 (F1, Major) and trial mistake 7 (F2, Minor).

### What the improvised review added that the agent file discourages

- F5 asks for a status column to be updated. `spec-reviewer.md` L16 says "Never pad". The trial report recommends deleting that column.
- Each of the five accepted Findings became a Lesson. One accepted Finding (F3) changed a Decision that nobody rewrote.

---

## Cross-file observations

1. **prep knows every condition, and the agent files re-derive them in prose.** `prep_review.py` knows the plan's kind, whether a previous run exists, whether Lessons exist, the changed paths, the base, and whether graphify is installed. It prints the instruction together with the fact in two cases already (L441 for `--unverified`, L475 for a missing Spec Review). The same pattern would carry: the records to open, the `fd` listings, "this plan is legacy, read X", "the spec changes earlier specs, read Y", the previous-run rule, the output of `dup-candidates` and `test-only`, a code-only diff command, and a flag for a plan that claims graphify is missing. That removes `decisions.md` (1,844 words) from both reviewers' load and about 830 words of conditional text from the two prompts.

2. **prep could emit the whole reviewer prompt.** Trial mistake 2 happened because the reviewer's instructions live in a harness registry that omp did not read. `install.sh` L3-L4 says "omp reads the Claude files"; omp 18.1.20 listed only its own agents. If prep printed the agent file's body followed by the context, any generic sub-agent would get the real instructions, on any harness. Tool limits would still differ per harness: Claude Code denies Edit, NotebookEdit and Agent, opencode denies only sub-agents (`render-adapters.js` L31, L34), omp denied nothing.

3. **One rule, many copies.**
   - The failure-mode rule: eight places (`finding-format.md` L78; `standards.md` L105-L109; `spec-reviewer.md` L47, L75; `change-reviewer.md` L46, L58, L76; `specify.md` L192). A Spec Reviewer reads it four times in one run, a Change Reviewer five.
   - The definition of a need: five places (`SKILL.md` L41; `CONTEXT.md` L80; `finding-format.md` L77; `spec-reviewer.md` L76; `change-reviewer.md` L77).
   - Changing a Decision: `review.md` L54-L90 (838 words), `GRILLING-RECORD-FORMAT.md` L117-L132 (308), `design.md` L130-L133 (214), with one shared example.
   - The fix Ticket: five files.
   - Execution Approval: at least ten places.
   - The two Simplicity blocks differ in about 60 of 250 words.
   - The read rule: `decisions.md`, restated in both agents.

4. **The reviews are where prose rules get enforced, and the reviewer's own rules are prose.** No script checks a reviewer's report beyond its file name, its `### <ID>` headings and its Disposition lines (`prep_review.py` L105-L128). The trial shows the consequence: a report in the right format, with a false "Outside sources: none", a dimension marked `assessed` that cannot be assessed, and "0 Findings" in Truthful Reporting next to a false Claim the reviewer had just disproved.

5. **The Spec Review was worth running even improvised, and its other four Findings cost more than they saved.** It caught the one real defect (mistake 5). Of the other four, F3 changed a gate and left a Decision stale, F4 reordered Tasks that Execute then reordered again (`704e1a4`), F5 was bookkeeping, and F2 wrote a seeding rule into the plan. All five became candidate Lessons.

6. **The dimension list and the owner's outcomes are different lists** (section 8). If the outcomes are what counts, three changes follow from the mapping: give O2, O4 (libraries and frameworks) and O9 a check of their own; drop or script Communication; mark Functional Correctness as absent from a Spec Review instead of carrying a dead row.

7. **`review.md` was mostly followed by the smaller model.** Steps 1, 2, 4, 6, 7 and 8, the `git status` check and Execution Approval all held. What broke was the one conditional judgment in the file (does this Finding change a Decision?), and the 838 words written for that case did not help. That supports the trial report's conclusion from a second direction: the numbered steps worked, the long conditional section did not.

8. **What a harness may lack, across these six files:** the two agent types; the SonarQube MCP (a hard stop for the Change Review); `graphify` (checked by prep); `fd` (required by both agents, checked by no script); `gh`; `rg`; a command system that keeps the model from opening a review skill itself (omp).
