# Audit A: planning files

Partition: seven files, 16,837 words (`wc -w`).

| File | Words now | After treatment (estimate) |
| --- | --- | --- |
| `skills/spec-driven/SKILL.md` | 3,900 | 1,614 |
| `skills/spec-driven/references/specify.md` | 6,236 | 2,796 (one run reads 2,346 at Small or 2,536 at Medium and above, because only one template applies) |
| `skills/spec-driven/references/decisions.md` | 1,844 | 324 |
| `skills/grilling/SKILL.md` | 1,310 | 1,081 |
| `skills/domain-modeling/SKILL.md` | 897 | 612 |
| `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` | 2,171 | 1,092 |
| `skills/domain-modeling/CONTEXT-FORMAT.md` | 479 | 273 |
| **Total** | **16,837** | **7,792** |

| Treatment | Words now | Words left |
| --- | --- | --- |
| KEEP | 2,909 | 2,909 |
| SHRINK | 8,509 | 3,910 |
| SCRIPT | 2,339 | 803 |
| MOVE | 2,856 | 170 (one trigger line each) |
| DELETE | 224 | 0 |

## How to read the tables

- Word counts are `wc -w` over the line range. "Words left" are my estimates, not measurements.
- **Reader**: MA = main agent, BW = batch worker, V = Verifier, SR = Spec Reviewer, CR = Change Reviewer.
- **SHRINK → 0** means the row is a restatement and nothing else. The instruction survives at the place named in "Also stated in". I did not use DELETE for these, because the rule itself is not being removed.
- **Trial** uses the brief's four values. I added a fifth, `not reported`: the section was read and its trigger occurred, but the trial report does not say whether it was followed.
- Script citations are to files under `skills/spec-driven/scripts/`, which I read in full: `validate_spec.py`, `validate_tasks.py`, `validate_scenarios.py`, `validate_state.py`, `check_commit.py`, `scenarios_lib.py`, `prep_review.py`.
- Restatement searches covered all of `skills/` and `agents/`, plus `CONTEXT.md`. Files outside the 28-file inventory (`diagnosing-bugs`, `prototype`, `grill-with-docs`, `improve-codebase-architecture`, `setup-spec-driven`, `codebase-design`) are named when they restate a rule.

---

## 1. `skills/spec-driven/SKILL.md` (3,900 words)

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L5` frontmatter (165w) | Describes the workflow and lists trigger phrases for loading the skill | The harness's skill listing; MA deciding to load | Every session, before the skill loads | none (routing) | The harness | L6-L19 | followed (the skill loaded) | SHRINK → 60 | A 150-word description recites the whole workflow and sits in every session's context. The router needs the trigger phrases only. |
| `L6-L20` title, pipeline, five bullets (134w) | Phase order; who runs each stage; Verifier automatic; reviews are the human's | MA | On load; again at every phase change | O3 (plan before build), O7 (no self-run review) | `prep_review.py` L294-297 (tasks.md at every scope, design.md at Medium and above, before a Spec Review); the rest prose only | L59-L73, L106-L112; `CONTEXT.md` L178 | followed, except that no stop between phases is stated (mistake 8) | KEEP | The best map in the file. It needs one addition: "after each planning artifact, present it and end your turn". L8 "Zero ceremony" is false and should go. |
| `L21-L24`, `L27-L28` heading, "Loading this skill's files", "Execution contract" line (91w) | Resolve references from the skill directory; read each reference to the end | MA | On load | none directly; every outcome depends on the references being read | prose only | - | broken (unnumbered: `decisions.md`, `standards.md`, `tickets.md` and `sub-agents.md` were never opened by the main agent although steps name them) | SHRINK → 30 | Path resolution disappears once paths are rendered (next row). "Holds even if you do not open the reference files" (L27) is contradicted by seven rules that defer to a reference for their content. |
| `L25-L26` Running scripts (76w) | Run scripts from the skill directory, never from the project root | MA, V, BW | Every gate | none directly (the gates serve O1, O5, O7) | prose only | `lessons.md` L19, L23; `tasks.md` L14, L212; `specify.md` L14; `design.md` L11; `standards.md` L5; `tickets.md` L13 | broken (mistake 13) | SCRIPT → 15 | `render-adapters.js` L26 and L62-67 already replace `{{SPEC_DRIVEN_DIR}}` in every installed skill file. The agents and the two review skills use the token; `SKILL.md` and the references write `<skill-dir>` and ask the model to resolve it. Use the token and the path is never guessed. |
| `L29` Rule 1 (35w) | Each test proves one Scenario, carries its text, asserts the spec's outcome | MA, BW, V | Execute, before a Task's first test | O5, O1 | `validate_scenarios.py` L124-125 (one Scenario per test), L127-136 (unknown ID, drifted text), L164-176 (Scenario with no proof). "Never mirror the implementation" is judged by V (`validate.md` L141-142) and CR (`change-reviewer.md` L57) | 20 places (section 8) | followed | KEEP | Script-backed and one line long. |
| `L30` Rule 2 (19w) | A Task is done only when its gate passes | MA, BW | Execute, step 5 of each Task | O1, O7 | `validate_tasks.py` L246-247 (every Task has a `Gate` field); running it is prose | 10 places (section 8) | followed (the gate caught mistake 3) | KEEP | The mechanism that caught the one planning error three readers missed. |
| `L31` Rule 3, first two sentences (29w) | One commit per Task, with the tasks.md tick in the same commit | MA, BW | Execute, step 7 of each Task | O7 (Claims match history), O9 | prose only. `check_commit.py` L36 and L64-86 check the message format, nothing else. CR audits afterwards (`change-reviewer.md` L66) | 15 places (section 8) | broken in part (mistake 4: code of one Task leaked into another's commit and was amended twice; mistake 12: traceability left stale) | SCRIPT (29 stay) | A script can walk `git log <base>..HEAD` and require each Task commit to tick exactly one box in `tasks.md`. "Update spec traceability" goes if the table goes (specify.md, row L503). |
| `L31` Rule 3, remainder (79w) | Never weaken or skip Scenario tests; touched unclaimed tests are claimed or dropped | MA, BW | Execute step 4, and only when a pre-existing test is touched or fails | O5 | `validate_scenarios.py` L141-144 (with `--since`, a touched test that claims no Scenario fails). Weakening and skipping: V's sensor and CR (`change-reviewer.md` L59-60) | 22 places (section 8) | followed ("no test weakened") | SHRINK → 25 | Three sentences on a case the script already fails. Keep "never weaken or skip a test that proves a Scenario; a touched test with no Scenario is claimed or dropped (standards.md section 3)". |
| `L32` Rule 4 (31w) | After the last Task, a fresh Verifier sub-agent always runs | MA | Execute, after the last commit | O1, O5, O7 | `validate_state.py` L102-107 (validation.md exists), L109-117 (PASS and a `file:line`), L118-120 (the line `**Verifier**: independent sub-agent`, which is typed by whoever writes the report) | 23 places (section 8) | followed; the Verifier then broke its own rules (mistakes 9, 10) | KEEP | - |
| `L33` Rule 5 (48w) | Build only after a dispositioned Spec Review and the human's go; never self-review | MA | End of planning; before Execute | O3, O7 | "Never run reviews": `disable-model-invocation: true` in `spec-review/SKILL.md` L4 and `code-review/SKILL.md` L4 (and `render-adapters.js` L11-15 for opencode). "Wait for the go": prose only. A missing review is only reported after the build, by `prep_review.py` L472-479 | 36 places (section 8) | followed for building; "provisional" was read as "continue" (mistake 8) | SCRIPT (48 stay) | `prep_review.py` `disposition_status` L112-128 already parses Dispositions, but it runs only in Change Review mode, after the code exists. Called from the pre-Execute gate, it would stop a build that has no review or has pending Findings. The human's "go" stays prose. |
| `L34` Rule 6 (35w) | Approval covers local commits only; push and deploy need their own go-ahead | MA, BW | End of Execute; any remote action | O9, O7 | prose only (a harness's permission prompts may also gate it) | 4 places (section 8) | not exercised (the clone had no remote) | KEEP | - |
| `L35` Rule 7 (28w) | Search for an existing equivalent with graphify before adding; record the search | MA (Specify 1.3, Design 3, Execute 3.5), BW | Three phases | O4, O6, O2 | `validate_spec.py` L177-182 only requires `## Existing Capabilities` to be non-empty, so the false sentence "graphify is not installed" passes. `prep_review.py` L138-150 checks graphify on PATH, for reviews only. SR re-runs searches (`spec-reviewer.md` L37, L58); CR (`change-reviewer.md` L62, L68) | 26 places (section 8) | broken (mistake 1), caught by nobody | SCRIPT (28 stay) | See specify.md row L62. |
| `L36` Rule 8 (72w) | Every Change, even one line, goes through the whole flow | MA | Any request to change code | O3, O7 | prose only | 17 places (section 8) | followed | SHRINK → 35 | Says it three ways ("no shortcut and no exception", "No other skill builds", "Never build straight from"). The pipeline at L11 is the rule. |
| `L37` Rule 9 (82w) | Create tracker issues only when the user says "publish tickets" | MA | Only when the user says "publish tickets" | none (tracker bookkeeping; no code outcome) | prose only | 20 places (section 8) | not exercised | MOVE → 15 | Trigger: the user says "publish tickets". `tickets.md` section 3 holds all of it already. |
| `L38` Rule 10 (67w) | Never edit or validate a plan written outside spec-driven | MA | Only when the input is a teammate's plan or another tool's spec folder | O9 (weak), O7 | `prep_review.py` L247-264 and L333-363 for the review path (the plan is never written, validators are skipped). The Specify path is prose only | 16 places (section 8) | not exercised | MOVE → 15 | Trigger: the input is a plan file or folder that is not under `.specs/features/`. |
| `L39` Rule 11 (103w) | Never delete graphify-out/; refresh it with graphify update | MA, BW, V | Any cleanup of the working tree | O4 (indirect: the search reads the graph) | prose only | L100; `standards.md` L142; `code-analysis.md` L7 | not exercised | SHRINK → 25 | 103 words and six "not ..." clauses for one prohibition. It is the second longest rule and the one least connected to an outcome: `graphify update .` rebuilds the graph. |
| `L40` Rule 12 (71w) | Decisions go in Grilling Records, rewritten in place; read applicable ones first | MA (every phase), V, SR, CR | Start of each phase | O3, O7 | SR checks the record (`spec-reviewer.md` L61-67). The scripts only test that the `**Grilling Record**:` line exists (`scenarios_lib.py` L95-97), not that the record does | 54 places (section 8) | followed (record written, prior Decisions found), although `decisions.md` was never opened | SHRINK → 40 | "Never write an ADR, an AD-NNN entry or a context.md" is history. A model that never saw those formats does not need to be told not to write them. That clause moves with the legacy sources. |
| `L41-L42` Rule 13 (89w) | Anything added names a stated need; a suspected need becomes a question | MA (all phases), BW, SR, CR | Every addition | O6, O9, O8 | SR and CR, Simplicity dimension (`spec-reviewer.md` L76-82; `change-reviewer.md` L77-83). Author side prose only | 20 places (section 8) | broken (mistake 6), caught by nobody | KEEP | The rule most tied to O6 and O9. The scriptable part is in specify.md row L170. |
| `L43-L52` deterministic gates (305w) | Run each validator at its step; non-zero exit means stop | MA, V | Before presenting the spec and the tasks; in each Task's gate; on each commit; before "done" | O1, O5, O7 | The scripts themselves. That they are run is prose | `specify.md` L168, L194, L236, L554; `tasks.md` L170; `implement.md` L480; `standards.md` L64; each script's docstring | followed ("ran every validator and obeyed it") | SHRINK → 120 | Keep five command lines and "non-zero means stop". Drop the per-script lists of checks (each is restated in the script's docstring and in a reference), the rationale sentence at L43, the git hook option, and the fallback for a harness without code execution (L51), which could not run tests or commit either. |
| `L53-L54` Before Execute (32w) | Confirm approval, read implement.md fully, run validate_tasks, offer sub-agents above 8 Tasks | MA | When the human says "execute" | O3, O7 | prose only | `implement.md` L13, L41 | followed | KEEP | It is the load trigger for `implement.md`. |
| `L55-L74` Auto-Sizing (477w) | Propose scope at the grill's end; scope sets each phase's depth | MA | The scope question in Specify; then the Design decision | O6 (depth fits size), O3 (design required) | `prep_review.py` L294-297; `validate_spec.py` L59-66 and L171 (Small has a shorter section list). "Never change the scope alone" is prose | L15-L19; `specify.md` L93, L224, L242; `design.md` L5-7; `tasks.md` L5 | followed (the user set Medium) | SHRINK → 180 | A paragraph, a table and six bullets state the same facts three times. The phrase "the core and the three structures (modules, components and connectors, allocation)" is in the table three times. |
| `L75-L99` `.specs` tree, "create lazily" (252w) | Where each artifact lives; write a file only when it has content | MA | When a phase writes its first artifact | none directly (O7, weak: an empty file claims a phase ran) | `prep_review.py` L294-297 for presence; the rest prose | `domain-modeling/SKILL.md` L12-23; each reference's template heading | followed | SHRINK → 100 | Keep a short tree. The list of scripts at L98 is the third in this file. |
| `L100-L101` the graph cache (40w) | Restates Rule 11 | MA | - | as Rule 11 | prose only | L39; `standards.md` L142 | not exercised | SHRINK → 0 | Restatement. |
| `L102-L103` older files (49w) | Legacy decision files are read, never extended | MA | Only when the repository has `docs/adr/`, a `## Decisions` log in `STATE.md`, or a feature `context.md` | O3 | prose only | `decisions.md` L79-100; L40 | not exercised | MOVE → 0 | Trigger as in "When". `decisions.md` section 3 holds it. |
| `L104-L113` Workflow, new feature (136w) | Second walk-through of the pipeline, with fix Tickets | MA | On load | O3 | prose only | L10-L19; `implement.md` L357-380; `review.md` L44-48 | followed | SHRINK → 60 | A second copy of the pipeline. The fix-Ticket detail belongs at the step that needs it (the Verifier's FAIL, a review's return). |
| `L114-L115` someone else's plan (41w) | A foreign plan is input to Specify | MA | Only when the input is a plan from outside | as Rule 10 | as Rule 10 | L38; `decisions.md` L118-119; `specify.md` L121-128 | not exercised | MOVE → 0 | Same trigger as Rule 10; its trigger line covers this. |
| `L116-L122` Resume work (50w) | Read Handoff, reconcile with git, re-read Decisions, propose the next step | MA | Only when the user says "resume" or "continue" | O7 | prose only | `memory.md` L77-90; L185 | not exercised | MOVE → 0 | The Commands row at L185 is already the trigger. |
| `L123-L138` Context loading, on-demand list (163w) | Which reference to load at which phase | MA | On load | none directly | prose only | L167-L187; each reference's own "read X" lines | broken in part (`standards.md` and `decisions.md` were never loaded by the main agent) | SHRINK → 40 | The same mapping as the Commands table, keyed by file instead of by phrase. Merge them into one "open when" table. L130-131 ask for `standards.md` and `coding-principles.md` (2,653 words) "before each task". |
| `L139-L148` never load together; token targets (39w) | Keep context under 40k tokens; show a status above that | MA | Never: the model cannot measure its context | none | prose only; nothing reads the footer | `context-limits.md` | not exercised | DELETE | It assumes a 200k window (`context-limits.md` L25, L30-31). The trial report puts the skill's own Specify text at about 25,000 tokens, and this repository's three active Grilling Records hold 38,149 words. |
| `L149-L156` batch workers (163w) | Offer one worker per ~7 Tasks; never auto-spawn | MA | Start of Execute, only when `tasks.md` has more than ~8 Tasks | none (throughput) | prose only | `implement.md` L29-41; `sub-agents.md` L5-86 | not exercised | MOVE → 20 | Trigger: more than ~8 Tasks. |
| `L157-L158` Verifier paragraph (212w) | Describes the Verifier's five steps to the agent that dispatches it | MA as dispatcher. The Verifier itself reads `validate.md` and `sub-agents.md` | Execute, after the last commit | O1, O5, O7 | `validate_state.py` (Rule 4 row) | `implement.md` L346-374; `sub-agents.md` L88-124; `validate.md` L9-18 | followed by the main agent. Mistakes 9 and 10 break rules that are not in this paragraph | SHRINK → 50 | The dispatcher needs four things: what to hand over, that it never verifies its own work, that gaps become one fix Ticket, and the limit of three rounds. The procedure is the Verifier's reading. |
| `L159-L160` model tier (99w) | Choose a cheaper or stronger model per sub-agent role | MA | Only when the harness lets a sub-agent's model be chosen | none (cost) | prose only | L211; `sub-agents.md` L128-146 | not exercised | MOVE → 0 | `sub-agents.md` holds the rubric. |
| `L161-L164` no sub-agent; pointer (52w) | If no sub-agent can start, stop; the feature stays not done | MA | End of Execute, on a harness without sub-agents | O7, O1 | `validate_state.py` L118-120 | `sub-agents.md` L124; `validate.md` L18 | not exercised | KEEP | The one stop rule for a missing harness capability. The review skills lack its twin, which is mistake 2. |
| `L165-L179` Commands table (114w) | Maps trigger phrases to reference files | MA | On load; each phase change | none directly | prose only | L125-L137 | followed in part | KEEP | The router. It should absorb the "when" column of L125-137. |
| `L180-L188` Memory table (87w) | Maps pause, resume and lessons phrases to memory.md and lessons.md | MA | On those phrases | none | prose only | L116-L121; L129 | not exercised | SHRINK → 45 | Row L183 is a 40-word explanation that something is not a memory entry. |
| `L189-L206` Knowledge Verification Chain (163w) | Look facts up in order: code, docs, Context7, web; never fabricate | MA (Specify, Design), BW | Any technical fact | O4 (real library APIs), O7 | prose only | `design.md` L40-43; `specify.md` L62, L86 | broken (mistake 1: a tool declared missing after a wrong check; mistake 5, on my reading: a 40-character limit written as 42 without checking the code) | SHRINK → 60 | Keep the order and "say you do not know". Steps 3 and 4 name tools a harness may lack. |
| `L207-L210` do not narrate (49w) | Produce the artifact; do not announce the phase | MA | Every reply | none (style) | prose only | `coding-principles.md` L70 | not reported | SHRINK → 0 | Restatement. |
| `L211-L212` match effort (69w) | Spend less reasoning on light steps; mention model tiers once | MA | - | none | prose only | L159 | not exercised | DELETE | Cost advice that tells the agent to talk to the user about model tiers. No step, script or person reads its result. |
| `L213-L214` plain voice (36w) | Write artifacts in a plain, decided voice | MA | When writing any artifact | none of the nine (readability for the human) | prose only | `coding-principles.md` L62-74 | not reported | SHRINK → 15 | A pointer to the Writing Voice section is enough. |
| `L215-L217` Code Analysis (18w) | Use graphify, ast-grep and ripgrep; see code-analysis.md | MA | Any code search | O4 | prose only | `code-analysis.md` | broken (mistake 1) | KEEP | One line. |

### Totals

| | Words now | Words left |
| --- | --- | --- |
| KEEP | 559 | 559 |
| SHRINK | 2,501 | 885 |
| SCRIPT | 181 | 120 |
| MOVE | 551 | 50 |
| DELETE | 108 | 0 |
| **File** | **3,900** | **1,614** |

### Kernel

- The order is Specify, Design (Medium and above), Tasks, the human's `/spec-review`, the human's "execute", Execute, the Verifier, the human's `/code-review` (L11-12).
- After each planning artifact, present it and end your turn. This line does not exist today (mistake 8).
- Build nothing until the human says to execute, after a Spec Review whose Findings all have Dispositions. Never start a review yourself (L33).
- Add nothing without a stated need. A need you only suspect is a question to the user (L41).
- Before adding anything, search for an existing equivalent and record the search (L35).
- Each test proves one Scenario and carries its ID and text (L29).
- A Task is done when its gate passes. One commit per Task, with its tick in `tasks.md` (L30-31).
- Never weaken or skip a test that proves a Scenario (L31).
- After the last Task, dispatch a separate Verifier. If none can start, stop and say so (L32, L161).
- Run each validator at its step; a non-zero exit means stop. Approval covers local commits only (L34, L45-51).

### Load points

| Piece | First needed | Words after treatment |
| --- | --- | --- |
| Always: pipeline, Rules 1 to 8, 12, 13 in short form, trigger lines for Rules 9 and 10, the "open when" table, the five gate commands, the lookup order | On skill load | about 1,105 |
| Scope table (Auto-Sizing) | The scope question at the end of the grill | about 180 |
| `.specs` tree | When the first artifact is written (the Grilling Record) | about 100 |
| Execute entry: Before Execute, the fix loop, the batch trigger, the Verifier dispatch, the no-sub-agent stop | When the human says "execute" | about 230 |
| Moved out: Rule 9 detail, Rule 10 detail, legacy files, resume, batch workers, model tier | Their triggers | 551 today, kept in `tickets.md`, `decisions.md`, `memory.md`, `sub-agents.md` |

Rules 1 to 4 are labelled "Execution contract - every task" (L27) and are first needed at Execute step 4. If the Execute piece carried them, the always-loaded piece would drop to about 970 words. They sit in `SKILL.md` today as a defence against the references not being read.

### Problems

1. **No phase stop.** L33 says agreement is provisional. No line says "end your turn after presenting the spec". The only related sentence in the planning files is the last Tips bullet of `specify.md` (L554), and it does not say stop either. This is mistake 8.
2. **L27 contradicts the rules under it.** "Holds even if you do not open the reference files", yet Rules 1, 3, 7 and 11 defer to `standards.md`, Rules 10 and 12 to `decisions.md`, Rule 9 to `tickets.md`. Those are three of the four references the trial's main agent never opened. Rule 7, whose "if graphify is missing, stop" lives only in `standards.md` L128, is the one that broke.
3. **The pipeline is written three times**: L10-L19, L59-L73, L106-L112.
4. **Two "what to open when" tables that disagree in coverage**: L125-L137 (by file) and L167-L187 (by phrase). `coding-principles.md` appears only in the first, `code-analysis.md` only at L217, `sub-agents.md` only at L163, `context-limits.md` only at L147.
5. **Stale numbers.** L145-L147 assume a 200k window. `context-limits.md` L7-9 caps `spec.md` at about 3,000 words and `tasks.md` at 6,000; this repository's own specs are 5,797, 10,199 and 14,032 words and its `tasks.md` files 7,353, 6,262 and 12,867.
6. **L8 "Zero ceremony"** above a 13-rule contract. L3 says "4 phases"; L11 shows eight stages.
7. **L139-L141 "Never load simultaneously: multiple feature specs"** conflicts with `specify.md` step 3.6 and `implement.md` step 4c, which open an earlier feature's spec.
8. **L157 is written for the wrong reader.** 212 words of Verifier procedure sit in the dispatcher's file. The number the trial's Verifier over-ran (1 to 3 faults, `validate.md` L121) is not in it, so a main agent that briefs the Verifier from this paragraph cannot pass it on.
9. **L49 and Rule 4: independence is checked by a sentence.** `validate_state.py` L41 and L118-120 pass when `validation.md` contains `**Verifier**: independent sub-agent`. Any author can type that line.
10. **Rule sizes do not follow importance.** Rule 11 (never delete a cache) has 103 words; Rule 2 (the gate) has 19. Rule 3 bundles six instructions.
11. **Harness dependencies**: sub-agents (L32, L149-L161), per-sub-agent models (L159, L211), a skill tool (L23), Context7 MCP (L196), web search (L197), the `/spec-review` and `/code-review` commands (L19; `render-adapters.js` renders them for Claude Code and opencode only, and the trial ran on omp).
12. **L129 lessons.** This repository's store holds 25 candidates and 0 confirmed lessons after three features (`lessons.py status`), so "load confirmed lessons" has never returned a line here.
13. **L71 against the Small template.** "Tasks are never ... listed inline in place of `tasks.md`", while the Small spec template requires a `## Steps` list (`specify.md` L308-310; `validate_spec.py` L65). `tasks.md` L5 calls it "only a first sketch". A change of three files or fewer gets two task lists.
14. **L183** is a table row whose "reference" cell is a 40-word sentence.
15. **L100 cites "Critical Rule 11" by number**, and both agents cite "Critical Rule 13" (`spec-reviewer.md` L76, `change-reviewer.md` L77). Renumbering breaks three references.

---

## 2. `skills/spec-driven/references/specify.md` (6,236 words)

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L15` intro (213w) | Specify is the grill, then the record, then spec.md | MA | Specify, on opening the file | none directly | prose only | `SKILL.md` L15, L69 | followed | SHRINK → 50 | It lists what the two sibling skills contain (L9-10), says what the file will not restate (L12), and names removed features ("no pace menu", "no separate discussion step", L5). |
| `L16-L31` Implicit-Requirement Dimensions (145w) | Nine risk dimensions to read the feature against, privately | MA; SR indirectly | Step 2, during the domain questions (used at L112) | O8, O1 | SR: failure modes follow the records (`spec-reviewer.md` L47, L71-75). Author side prose only | `standards.md` L105; `spec-reviewer.md` L47; `change-reviewer.md` L58 | not reported (five questions were asked; the report names none as a risk question) | KEEP | The checklist behind O8, and compact. It sits 96 lines before its use; put it beside L112. |
| `L32-L42` Requirement-Set Checks (221w) | Read the criteria as a set: find conflicts; surprising behavior becomes a question | MA at step 4; SR (`spec-reviewer.md` L56 reads it here) | Step 4, before presenting the spec; never at Small (L224) | O1, O8 | SR (`spec-reviewer.md` L56). Author side prose only | L232 | not reported | SHRINK → 120 | L34 and L39 only say where other things belong. The two checks with one example each fit in 120 words. |
| `L43-L48` step 1 intro (35w) | Do all the reading before asking anything | MA | Start of Specify | O4, O3 | prose only | - | followed | SHRINK → 15 | - |
| `L49-L50` 1.1 lessons (62w) | Run lessons.py for confirmed lessons and apply them | MA | Start of Specify | O1 (weak) | prose only | `SKILL.md` L129; `lessons.md` L92-110; `design.md` L30 | not reported | SCRIPT → 0 | A preflight script can print confirmed lessons with the rest of the Specify context. Here the store has 0 confirmed lessons after three features. |
| `L51-L61` 1.2 Decisions and plans (285w) | Check fd, list the repository, open the records that apply, read the glossary | MA | Start of Specify | O3, O4 | prose only on the author's side. SR re-reads the Decisions (`spec-reviewer.md` L22-27, L39) | all of `decisions.md` sections 0 to 3; `design.md` L21; `implement.md` L15; `tdd/SKILL.md` L19-26; both agents | followed in effect (prior Decisions were found), while `decisions.md` itself was never opened | SCRIPT → 60 | Everything except "what you find is given; a conflict is a grill question named by Decision ID" (L60) is mechanical: a listing, a table filter, a comparison of rows with headers, a probe for legacy folders. `prep_review.py` `feature_records` L191-204 already parses `summary.md`, for reviewers only. |
| `L62-L63` 1.3 existing capabilities (81w) | Search graph and code for what exists; keep the queries | MA | Start of Specify | O4, O6 | `validate_spec.py` L177-182 (the section is non-empty, whatever it says). `prep_review.py` L138-150 checks graphify on PATH for reviews only. SR re-runs searches (`spec-reviewer.md` L37, L58) | `SKILL.md` L35; `standards.md` L124-140 | broken (mistake 1), caught by nobody | SCRIPT → 60 | A script can test `shutil.which("graphify")`, run `graphify update .` and the symbols query, and print the result. `validate_spec.py` can fail a spec whose section holds no query line, or that says graphify is missing when it is on PATH. This paragraph does not carry "if graphify is missing, stop"; that sentence is in `standards.md` L128, which the main agent never opened. |
| `L64-L65` 1.4 Repo Standards (34w) | Discover Repo Standards and record them in `## Standards` | MA | Start of Specify | O3 | `validate_spec.py` L177-182 (non-empty). `prep_review.py` L162-167 lists the rule files, for reviewers only | `standards.md` L9-25 | not reported; `standards.md` was never opened by the main agent | SCRIPT → 30 | `standard_sources()` already computes the list. Print it to the author as well. |
| `L66-L67` 1.5 sibling skills (93w) | Load grilling and domain-modeling by skill tool, or read their files | MA | Before the first question | O8, O6 | prose only | `design.md` L32; `grill-with-docs/SKILL.md` L17 | followed | SHRINK → 40 | - |
| `L68-L73` 1.6 record to continue (139w) | Resume a draft record or continue a non-feature record | MA | Only when `.specs/decisions/` holds a draft that names this feature, or the user names a record | O7 | prose only | `GRILLING-RECORD-FORMAT.md` L112; `domain-modeling/SKILL.md` L79, L83; L130-L136 | not exercised | MOVE → 20 | Trigger as in "When". The preflight script can report the draft. |
| `L74-L80` your first message (140w) | Open with the fd request, outside material, the Redundant Feature question, or the first question | MA | First reply of Specify | O4 | prose only | `decisions.md` L30, L34; `grilling/SKILL.md` L18 | followed | SHRINK → 70 | Items 1 and 2 follow from the preflight output. Keep item 3 in full. |
| `L81-L87` step 2 intro (84w) | Grill by the grilling rules; use the Binds test; look facts up | MA | The grill | O3 | prose only | `grilling/SKILL.md` L10, L67-74; `decisions.md` L123-132 | followed | SHRINK → 30 | - |
| `L88-L100` order of the grill; what it settles (165w) | Order: Redundant Feature, purpose, domain, scope last; settle purpose, core, in and out | MA | The grill | O6, O3 (the core is named), O9 | SR (`spec-reviewer.md` L42, L68) | `SKILL.md` L57; `grilling/SKILL.md` L18 | followed | KEEP | - |
| `L101-L104` what, not how; after "decide the rest" (116w) | Raise only ideas that change what is built | MA | The grill | O6 | prose only | `grilling/SKILL.md` L40-44, L63 | followed; the escape was not exercised | SHRINK → 40 | - |
| `L105-L109` record as you go (105w) | Write the record during the grill; Specs names the feature; Context cites sources | MA | From the first answer | O7 | SR (`spec-reviewer.md` L61-66) | `domain-modeling/SKILL.md` L71-83; `GRILLING-RECORD-FORMAT.md` L106-113; `SKILL.md` L15, L69 | followed | SHRINK → 45 | Keep the two spec-specific points (L107-108). |
| `L110-L111` fixed boundary (80w) | Add no capability; other ideas become deferred rows | MA | The grill | O6, O9 | SR, Simplicity | `grilling/SKILL.md` L42; `SKILL.md` L41 | followed | KEEP | - |
| `L112-L118` private risk check (145w) | Ask about a risk only with a concrete case; handle it or accept it | MA | The grill, before the scope question | O8, O1 | SR (`spec-reviewer.md` L47, L75) | `standards.md` L105-109; L192 | not reported | KEEP | The mechanism for "true edge cases, not imagined ones". |
| `L119-L120` shared-understanding check (28w) | Close with the grilling check, after the scope question | MA | End of the grill | O7 | prose only | `grilling/SKILL.md` L76-78 | followed | KEEP | - |
| `L121-L129` starting from a foreign plan (234w) | Read the plan, ask only about its gaps, link it, never edit it | MA | Only when the user asks to build from a teammate's plan | O9, O7 | prose only on this path | `decisions.md` L116-119; `SKILL.md` L38, L114 | not exercised | MOVE → 15 | Trigger as in "When". |
| `L130-L137` continuing a non-feature record (118w) | Append to the existing record; set its Specs to the feature | MA | Only when the feature grows out of a record with `Specs: none` | O7 | prose only | L71; `grill-with-docs/SKILL.md` L33; `improve-codebase-architecture/SKILL.md` L79 | not exercised | MOVE → 0 | Same trigger line as row L68. |
| `L138-L152` 2.5 close the record, write the spec, user stories (256w) | Finish the record first; one row per Decision; answers become criteria | MA | After shared understanding | O3, O7 | `validate_spec.py` L197-223 (rows filled); `scenarios_lib.py` L95-97 (the link line exists, not the record). SR (`spec-reviewer.md` L59-60, L66) | `GRILLING-RECORD-FORMAT.md` L113; `domain-modeling/SKILL.md` L80 | followed, then no stop (mistake 8) | SHRINK → 170 | - |
| `L153-L169` step 3, EARS (277w) | Write each criterion in one EARS pattern with SHALL and concrete values | MA | Writing `spec.md` | O1, O5 | `validate_spec.py` L128-156 and L188-193 (no SHALL is an error, no pattern a warning); `scenarios_lib.py` L172 (ID). "One requirement" and "concrete values": SR | L546-547 | followed (the validator exits 0) | SHRINK → 150 | Drop L166 ("Why patterns beat one shape") and the mapping of patterns to dimensions. |
| `L170-L171` Unchanged Behavior (88w) | Write CONTINUE TO criteria only when the grill settled one | MA | Writing `spec.md`, only when the grill settled a behavior to keep | O6, O9 | prose only. `scenarios_lib.py` L151 parses the section; nothing checks where a criterion came from | templates L284-L297, L475-L488 | broken (mistake 6), caught by nobody | SCRIPT → 60 | `validate_spec.py` can require each criterion under `## Unchanged Behavior` to cite a Decision ID that exists in the linked record. |
| `L172-L195` step 3.5, Scenarios (342w) | Each criterion gets Given/When/Then Scenarios with concrete values and a proof type | MA | Writing `spec.md` | O5, O1, O8 | `scenarios_lib.py` L136-141 and L175-187, through `validate_spec.py` L185-187 (IDs, Given/When/Then, one Scenario per criterion, duplicates); `validate_tasks.py` L258-267 (each Scenario assigned). "Concrete" and "observable through the public interface": SR (`spec-reviewer.md` L45-46) | `standards.md` L101-109; `SKILL.md` L29 | broken on content (mistake 5, a wrong expected value; mistake 7, Givens no API call can produce); both caught by the Spec Reviewer | SHRINK → 240 | Move the `retired` half of L193 with step 3.6. L194 restates the script. |
| `L196-L219` step 3.6, Changes to Earlier Specs (521w) | Declare rows for earlier Scenarios this feature rewrites or retires | MA | Only when the grill settled a change to behavior an earlier spec promises | O1, O5 | SR (`spec-reviewer.md` L49-55); `validate_scenarios.py` L139-140 at Execute | `implement.md` L118-126; `tasks.md` L149; `CONTEXT.md` L177 | not exercised | MOVE → 20 | Trigger as in "When". |
| `L220-L237` step 4, closure gate (470w) | Before presenting: no ambiguous criterion, no open question, agent choices marked, run validate_spec | MA | Before presenting the spec, at Medium and above ("Small = skip entirely") | O1, O7, O8 | `validate_spec.py` L171-231 for structure. Judgment: SR (`spec-reviewer.md` L41-43, L56) | L32-L39; L551; `SKILL.md` L45 | followed (the validator ran) | SHRINK → 220 | Checks 2 and 3 overlap. L234 is a counterweight paragraph. L236 is the fourth description of what `validate_spec.py` checks. |
| `L238-L314` Small template (392w) | The shape of a Small spec.md | MA | Writing `spec.md` when the scope is Small | O3, O5 (the shape the scripts parse) | `validate_spec.py` L59-66, L171-176 | - | not exercised (the scope was Medium) | SHRINK → 260 | Its own file, opened only at Small. Drop the worked `Changes to Earlier Specs` block and `## Steps`, which duplicates `tasks.md` (`validate_spec.py` L65 would change with it). |
| `L315-L502`, `L523-L538` Medium and above template (973w) | The shape of a Medium, Large or Complex spec.md | MA | Writing `spec.md` when the scope is Medium or above | O3, O5 | `validate_spec.py` L50-58, L171-176 | - | followed (the validator exits 0); the optional `Unchanged Behavior` block was filled unasked (mistake 6) | SHRINK → 450 | The criterion, Scenario and Proof skeleton appears six times; once is enough. No file outside `specify.md` reads `Why Pn`, `Independent Test`, `Goals`, `Success Criteria` or `References`. |
| `L503-L522` Requirement Traceability (116w) | A table of every criterion ID with Story, Phase and Status | MA; CR reads "Verified" as a Claim (`change-reviewer.md` L67) | Writing `spec.md`; updated at every Task commit (`implement.md` L234) | O7, and only while it is kept true | `validate_spec.py` L236-263 (IDs well-formed, every criterion listed). Status and Phase are unchecked: `STATUS_VALUES` (L70) is defined and never used | `implement.md` L234; `validate.md` L354, L397 | broken (mistake 12: rows left at "Implementing" after the PASS) | DELETE | Scripts already enforce the chain it copies by hand: criterion to Scenario (`scenarios_lib.py` L180-182), Scenario to Task (`validate_tasks.py` L266-267), Scenario to test (`validate_scenarios.py` L175-176). Deleting it needs `validate_spec.py` L57 and L236-263 and `change-reviewer.md` L67 changed with it. |
| `L539-L542` the Decision link (38w) | How to build the anchor to a Decision's heading | MA | Writing the Decisions table | O7 | prose only | - | followed | SCRIPT (38 stay) | `validate_spec.py` could check that every `D-<slug>.k` row resolves to a heading in the linked record, and that every Decision in the record has a row (L145). That makes a spec row with nothing behind it visible to a script. |
| `L543-L555` Tips (240w) | Eleven bullets that restate the file; the last says agreement is provisional | MA | - | L554: O3, O7. The other ten: none | prose only | every bullet restates a section above | broken (mistake 8: L554 does not say to stop) | SHRINK → 30 | Keep L554, as a numbered step: "5. Present the spec and end your turn." |

### Totals

| | Words now | Words left |
| --- | --- | --- |
| KEEP | 563 | 563 |
| SHRINK | 3,957 | 1,930 |
| SCRIPT | 588 | 248 |
| MOVE | 1,012 | 55 |
| DELETE | 116 | 0 |
| **File** | **6,236** | **2,796** |

Only one template applies to a run, so a Small run reads about 2,346 of these words and a Medium run about 2,536.

### Kernel

- Before asking anything: read the Decisions that apply, search the codebase for what already exists, find the Repo Standards (L51-L64).
- If the capability already exists, the first question is what is needed beyond it (L78).
- Grill order: purpose, then the domain, then the scope as the last question. The scope is the user's (L88-L93).
- Ask about a risk only when you can name a concrete case. "Handle it" becomes a criterion; "accept the risk" becomes a Decision (L112-L115).
- Add no capability the user did not ask for. Other ideas are deferred rows (L110).
- Finish the Grilling Record before writing `spec.md`. Every Decision gets a row (L140-L145).
- Each criterion is one EARS sentence with SHALL, an ID and concrete values (L155-L168).
- Each criterion has at least one Scenario with concrete values and one outcome observable through the public interface. The state a Given names must be reachable, and expected values come from the code or the user, not from memory (L174-L193; mistakes 5 and 7).
- Write optional sections (`Unchanged Behavior`, P2, P3, Edge Cases) only when the grill settled their content (L151, L170; mistake 6).
- Run `validate_spec.py`, present the spec, and end your turn (L236, L554; mistake 8).

### Load points

| Piece | First needed | Words after treatment |
| --- | --- | --- |
| 1. Before the first question (rows L1 to L80, less the moved parts) | Start of Specify | about 360 |
| 2. The grill (dimensions table, order, what to settle, boundary, risk check, record as you go) | The first question | about 680 |
| 3. Write the spec (close the record, EARS, Scenarios, Unchanged Behavior, the Decision link) | After the user confirms shared understanding | about 680, plus one template: 260 (Small) or 450 (Medium and above) |
| 4. Gate and present (requirement-set checks, closure gate, present and stop) | Before presenting the spec | about 370 |
| Moved out: foreign plan (234), continuing a record (257), Changes to Earlier Specs (521) | Their triggers | 1,012 today |

The scope is known before piece 3 loads, so the template can be chosen by a file name (`spec-template-small.md`, `spec-template-medium.md`).

### Problems

1. **A summary that replaces its source, and drops the line that mattered.** L51 says "Follow `decisions.md` from top to bottom" and then gives six bullets that are enough to skip it; the trial's main agent never opened `decisions.md`. L62 and L64 do the same for `standards.md`, also never opened by the main agent. The instruction that would have prevented mistake 1 ("If graphify is missing, stop and tell the user", `standards.md` L128) is not in L62.
2. **The stop is in a Tips bullet.** L554 is the last line of the file and the only place that says what happens after the spec is presented. It says agreement is provisional; it does not say end the turn.
3. **"This file does not restate" (L12), and it does.** One question per turn (L5, L549), record as you go (L5, L105, L550), the shared-understanding check (L119), "decide the rest" (L103), ideas for improvement (L101), resuming a draft (L70), the read rule (L51-L60), foreign plans (L121-L128).
4. **Templates invite what the rules forbid.** L170 allows `## Unchanged Behavior` only when the grill settled one, and both templates carry the section with a filled example criterion (L284-L297, L475-L488). The same holds for P2, P3, Edge Cases, Goals, Success Criteria, References and Changes to Earlier Specs. Each optional section in a template is a prompt to add something, against Rule 13. Mistake 6 is this.
5. **Small scope and the validator.** L224 says "Small = skip entirely" and L242 says "No closure gate", while L236 calls `validate_spec.py` "the structural half of this gate" and `SKILL.md` L45 says to run it "before presenting a spec" at any scope. The script supports Small (`validate_spec.py` L59-66). The text does not say whether a Small spec is validated.
6. **"Hard" check with a soft tier.** L226 says no criterion proceeds readable two ways; L224 says Medium resolves only "obvious ambiguities".
7. **Checks 2 and 3 of the gate overlap** (L228 "Nothing proceeds unmarked", L230 "never silently dropped").
8. **Fields nobody enforces.** The traceability table's Status and Phase columns and its Coverage line (L507-L519); the constant line "Open questions: none" (L368), for which `validate_spec.py` L224-231 only warns.
9. **`## Steps` in the Small template** (L308-L310) is a second task list beside `tasks.md`.
10. **History in the instructions.** L5 "There is no pace menu and no separate discussion step, and Specify never writes a per-feature `context.md`"; L149 "Do not write `context.md`".
11. **A hard stop on one binary.** L53 and L76: without `fd`, the first message asks the user to install it "and contains nothing else".
12. **Harness dependency** at L66 (a skill tool). It has a fallback, which is good; the fallback list omits `CONTEXT-FORMAT.md`.
13. **L16-L18 and L112 are one instruction split 96 lines apart.**

---

## 3. `skills/spec-driven/references/decisions.md` (1,844 words)

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L10` intro (140w) | Every consumer runs this rule before doing anything else | MA, V, SR, CR, and four other skills | Each consumer's start | O3 | prose only | - | never read | SHRINK → 30 | A list of consumers and a rationale for not caching. |
| `L11-L31` section 0, discovery (242w) | Run two fd listings; judge relevance; name the outside planning material found | MA (every phase), V, SR, CR | Each start | O3, O4 | prose only | `specify.md` L54, L77; `spec-reviewer.md` L23; `change-reviewer.md` L24; `tdd/SKILL.md` L20; `design.md` L21; `standards.md` L19 | never read; whether the listings ran is not reported | SCRIPT → 60 | A script can produce the listing with the standard library (same depth, same excludes), so no `fd` is needed. Prose keeps "read what it lists and name what bears on the work". |
| `L32-L33` cite outside sources (40w) | Write the outside sources you used into the record's Context | MA (Specify, Design) | Writing the record's Context | O7 | SR (`spec-reviewer.md` L39) | `GRILLING-RECORD-FORMAT.md` L39-40, L102; `specify.md` L108 | never read | SHRINK → 0 | The record template states it at the place it applies. |
| `L34-L37` when fd is missing (66w) | Without fd, stop and ask the user to install it | all consumers | Each start | none (tooling) | prose only; `install.sh` L86-89 warns | `specify.md` L53, L76; `spec-reviewer.md` L23; `change-reviewer.md` L24; `tdd/SKILL.md` L20; `design.md` L21 | never read; not exercised | SCRIPT → 0 | The dependency goes away when a script does the listing. |
| `L38-L56` section 1, the filter (280w) | Open exactly the active records that bind your paths or name your feature | all consumers | Each start | O3 | prose only. `prep_review.py` L191-204 lists the feature's records, for reviewers | `specify.md` L55; `tdd/SKILL.md` L21, L30; `change-reviewer.md` L25; `spec-reviewer.md` L24-25; `GRILLING-RECORD-FORMAT.md` L141; `standards.md` L17 | never read; followed in effect through `specify.md` L55 | SCRIPT → 40 | The filter is a table lookup and a path-overlap test. A worked example is needed only because a model does it by hand. |
| `L57-L60` what the opened Decisions mean (84w) | Project-binding Decisions are rules; surface a conflict by ID; only the user changes one | all consumers | Each start | O3, O7 | SR (`spec-reviewer.md` L39); CR (`change-reviewer.md` L49-53) | `design.md` L23-28; `tdd/SKILL.md` L26; `implement.md` L15; `standards.md` L17 | followed (the plan was built around D-chat-ui.12) | KEEP | The only judgment in the file. |
| `L61-L78` section 2, broken index (252w) | When summary.md disagrees with the folder, warn and decide from the headers | all consumers | Only when a row cannot be parsed, names a missing file, or an active record has no row | O3 | prose only | `specify.md` L56; `spec-reviewer.md` L25; `change-reviewer.md` L25; `GRILLING-RECORD-FORMAT.md` L136, L141 | not exercised | SCRIPT → 15 | An index kept by hand (L63), then 252 words for when it breaks. A script can read the headers directly and print the warning. |
| `L79-L103` section 3, legacy sources (288w) | Also read ADRs, an old STATE.md log and context.md where they exist | all consumers | Only when the repository has `docs/adr/`, a `## Decisions` section in `STATE.md`, or the feature has `context.md` | O3 | prose only | `specify.md` L57; `tdd/SKILL.md` L22-25, L31-33; both agents; `SKILL.md` L102; `memory.md` L9; `GRILLING-RECORD-FORMAT.md` L148-151, L161-164 | not exercised | MOVE → 20 | Trigger as in "When". The listing script can report which of the three exist. |
| `L104-L122` section 4, three kinds of plan (305w) | Native, legacy and foreign plans get different checks | MA, SR | Only when `spec.md` lacks the Grilling Record line, or the input is someone else's plan | O9 (weak) | `scenarios_lib.py` L95-97; `validate_spec.py` L173-174, L201-203; `validate_tasks.py` L229; `prep_review.py` L247-264 | `spec-reviewer.md` L84-98; `CONTEXT.md` L51-61; `specify.md` L121-128; `SKILL.md` L38 | not exercised | MOVE → 15 | The scripts already apply the distinction. |
| `L123-L133` section 5, the Binds test (147w) | A Decision binds the project if the next feature could break it unknowingly | MA | Each grill recommendation; each Design Decision | O3 | SR (`spec-reviewer.md` L67) | `grilling/SKILL.md` L67-74; `GRILLING-RECORD-FORMAT.md` L100; `design.md` L67, L126 | followed ("what each choice binds"), from `grilling/SKILL.md` L67-74 alone | SHRINK → 60 | Move the one-question test (L130) into `grilling/SKILL.md` L67-74, the copy that was read. |

### Totals

| | Words now | Words left |
| --- | --- | --- |
| KEEP | 84 | 84 |
| SHRINK | 327 | 90 |
| SCRIPT | 840 | 115 |
| MOVE | 593 | 35 |
| DELETE | 0 | 0 |
| **File** | **1,844** | **324** |

### Kernel

- Before planning, building or judging, read `.specs/decisions/summary.md` (L40).
- Open the `active` records that bind the project in the paths you touch, or that name your feature (L46-L49).
- Skip `draft` records (L53).
- A Decision that binds the project is a rule. Follow it (L57).
- If the work has to contradict one, stop and name it by its ID. Only the user changes a Decision (L57).
- A Decision binds the project when someone building the next feature without knowing it could break it (L130).

### Load points

After the script treatments, the main path needs 84 words from this file (L57) and the 60-word Binds test. Both fit elsewhere: L57 as the header of the script's output ("these Decisions bind you ..."), the Binds test in `grilling`. What remains is three triggered pieces:

| Piece | Trigger | Words today |
| --- | --- | --- |
| Legacy decision sources (section 3) | The repository has `docs/adr/`, an old `STATE.md` log, or the feature has `context.md` | 288 |
| Three kinds of plan (section 4) | `spec.md` has no Grilling Record line, or the input is a plan from outside | 305 |
| Broken index (section 2) | Only if no script takes it over | 252 |

### Problems

1. **The most-cited file was never read.** L3 names nine consumers and L7 says "every time you start". At least twelve files restate or point to the rule. The trial's main agent went through Specify, Design, Tasks and Execute without opening it.
2. **The rule's cost is not stated, and here it is larger than the workflow's own budget.** L46 says "Open exactly the records"; it does not say how much of a record to read. `spec-reviewer.md` L24 says "in full" for the feature's own records. In this repository all three active records bind `skills/`: 38,149 words, of which 17,345 are Session path and 7,650 are the `Choice` lines. `tdd/SKILL.md` L14-26 runs the rule before the first test of every Task. `SKILL.md` L145 targets less than 40k tokens of total context. `GRILLING-RECORD-FORMAT.md` L104 says "Do not compress a record to save space". These cannot all hold.
3. **A workflow-wide stop for a directory listing.** L34 forbids `find`, `ls -R` and `git ls-files` and stops all work until `fd` is installed.
4. **A duplicate store by design.** L63: "`summary.md` is an index kept by hand; each record's header is the source of truth." Section 2 and its four restatements exist to handle the two copies disagreeing.
5. **L22 "Read both listings yourself ... Do not filter them by name."** A three-level listing of a large shared repository is read in full by every consumer at every start.
6. **Three files say project-binding Decisions are Repo Standards**: L57, `standards.md` L17, `specify.md` L64.
7. **L132 restates `grilling/SKILL.md` L69-74.**

---

## 4. `skills/grilling/SKILL.md` (1,310 words)

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L5` frontmatter (40w) | When to load the grilling skill | The harness; MA | Session start | none (routing) | The harness | - | followed | KEEP | Short. |
| `L6-L13` opening (111w) | Interview one question at a time; look facts up; wait for confirmation | MA | Start of the grill | O8, O7, O3 | SR reads the record afterwards (`spec-reviewer.md` L41-42, L64) | L46-L48; `specify.md` L5 | followed | KEEP | The skill in four sentences. |
| `L14-L19` glossary and purpose (140w) | Read CONTEXT.md first; make the purpose clear before any other question | MA | Before the first question | O3, O6 | SR (`spec-reviewer.md` L68-69) | `specify.md` L58, L91; `tdd/SKILL.md` L18 | followed | SHRINK → 100 | The Redundant Feature exception is spec-driven's own and is at `specify.md` L78 and L90. |
| `L20-L25` model the domain (111w) | Ask about concepts, relations, invariants, lifecycles; no patterns without a need | MA | The grill | O6, O2 | SR, Simplicity | `SKILL.md` L41; `domain-modeling/SKILL.md` L47 | followed | SHRINK → 75 | One example is enough. |
| `L26-L39` ask only what matters; recommend the simplest (193w) | Ask about purpose, hard-to-reverse choices, improvements; settle the rest; recommend the simplest | MA | Every question | O6, O8 | SR (`spec-reviewer.md` L42, L78) | `SKILL.md` L41; `CONTEXT.md` L80 | followed (five questions, then stop) | KEEP | This is what kept the trial's grill short. |
| `L40-L45` ideas for improvement (142w) | Propose only ideas that cost the same or less; patterns only if they remove something | MA | The grill | O6, O4 | prose only | `specify.md` L101 | not reported | SHRINK → 95 | - |
| `L46-L57` one question per turn (202w) | One question per turn, last in the turn, with labelled options and one recommendation | MA | Every turn | O8, O7 | SR (`spec-reviewer.md` L64: options recorded) | L8; `SKILL.md` L15, L69; `specify.md` L5, L549; `grill-with-docs/SKILL.md` L19 | followed | KEEP | - |
| `L58-L66` two escapes (206w) | "You decide" takes the recommendation; "decide the rest" lists defaults and waits | MA | Only when the user answers "you decide" or "decide the rest" | O7 (the choice is marked as the agent's) | SR (`spec-reviewer.md` L41) | `GRILLING-RECORD-FORMAT.md` L97; `specify.md` L103, L230 | not exercised | SHRINK → 100 | Too small to be worth a separate file, and the trigger arrives in the middle of a turn. |
| `L67-L75` what each decision binds (97w) | State in each recommendation whether it binds the project or the feature | MA | Every question, when a record is written | O3 | SR (`spec-reviewer.md` L67) | `decisions.md` L123-132; `GRILLING-RECORD-FORMAT.md` L100 | followed | KEEP | - |
| `L76-L79` shared understanding (68w) | Summarise decisions and defaults; ask for confirmation; do not act before it | MA | End of the grill | O7, O3 | prose only | L12; `specify.md` L119 | followed | KEEP | - |

### Totals

| | Words now | Words left |
| --- | --- | --- |
| KEEP | 711 | 711 |
| SHRINK | 599 | 370 |
| SCRIPT, MOVE, DELETE | 0 | 0 |
| **File** | **1,310** | **1,081** |

### Kernel

- Make the purpose clear first, and judge every later question against it (L18).
- One question per turn, and it is the last thing in the turn (L48).
- Each question has labelled, concrete options and exactly one recommendation with its reason (L50-L54).
- Look facts up. Put decisions to the user (L10).
- Ask only about the purpose, hard-to-reverse choices, and cheaper ways to the same result. Settle everything else yourself and list those defaults at the end (L28-L34).
- Recommend the simplest option. "More robust" is not a reason (L38).
- An idea that adds a capability is noted as deferred, not grilled (L42).
- Say what each answer binds: the project or the feature (L69-L74).
- Do not act until the user confirms shared understanding (L12, L78).

### Load points

One piece of about 1,080 words, loaded before the first question. This is the file in the partition that least needs splitting. It is also the part of the trial that went best.

### Problems

1. **The one-question rule is stated twice with different wording**: L8 ("one at a time, waiting for feedback") and L48 ("exactly one question, and it is the last thing in the turn").
2. **History**: L48 "There is no faster pace and no menu of paces".
3. **L18 carries a spec-driven exception** inside a general skill.
4. **L44 asks for a number before any design exists** ("about 40 lines and 2 functions fewer"). An estimate made at that point is a guess presented as a fact, which works against O7.
5. **Person switches across files.** This file calls the user "I" and "me"; `specify.md` calls the same person "the user". Rules quoted between the two change person.
6. **Nothing here is checked while it happens.** The only check is the Spec Reviewer reading the record afterwards.

---

## 5. `skills/domain-modeling/SKILL.md` (897 words)

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L9` frontmatter, intro (98w) | Build the domain model actively while designing | The harness; MA | On load | none directly | prose only | - | followed | SHRINK → 45 | L8 spends a parenthesis on what the skill is not. |
| `L10-L24` single-context tree (45w) | Where CONTEXT.md and the records live | MA | First write | none directly | prose only | `SKILL.md` L77-84 | followed | SHRINK → 15 | One sentence says it. |
| `L25-L40` multi-context tree (83w) | A CONTEXT-MAP.md points to several glossaries | MA | Only when `CONTEXT-MAP.md` exists | O3 | prose only | `CONTEXT-FORMAT.md` L45-73 | not exercised | MOVE → 0 | `CONTEXT-FORMAT.md` holds it. |
| `L41-L44` create lazily; formats; read-rule pointer (88w) | Create files when there is something to write; follow the read rule first | MA | First write; before the first question | O3 | prose only | `decisions.md`; `specify.md` L51 | followed in part (the pointer to `decisions.md` was not followed) | SHRINK → 45 | - |
| `L45-L64` challenge, sharpen, test boundaries, cross-reference (214w) | Call out conflicting terms; test boundaries that matter with concrete cases; check claims against code | MA | During the grill | O8 (concrete boundary cases, only where they matter), O1 (code against claim), O3 | SR (`spec-reviewer.md` L69-70) | `grilling/SKILL.md` L34 | not reported | KEEP | The clearest statement of "true edge cases" in the partition (L59). |
| `L65-L70` update CONTEXT.md inline (93w) | Write a term, relationship or rule the moment it is settled; no implementation details | MA | During the grill | O3 (names in design and code are judged against it) | SR (`spec-reviewer.md` L69-70); CR (`change-reviewer.md` L64) | `CONTEXT-FORMAT.md` L41-43 | not reported | KEEP | - |
| `L71-L84` write the record as the session goes (276w) | Create the record at the first answer; append after every answer; finish at shared understanding | MA | From the first answer | O7, O3 | SR (`spec-reviewer.md` L61-66) | `GRILLING-RECORD-FORMAT.md` L106-113, L121; `specify.md` L105; `SKILL.md` L15 | followed | SHRINK → 200 | Keep this copy of the timing rules and cut the copy in the format file. Drop the rationale at L73. |

### Totals

| | Words now | Words left |
| --- | --- | --- |
| KEEP | 307 | 307 |
| SHRINK | 507 | 305 |
| MOVE | 83 | 0 |
| **File** | **897** | **612** |

### Kernel

- Call out a term that conflicts with `CONTEXT.md` (L51).
- Test a concept's boundary with a concrete case only when it bears on the purpose or a hard-to-reverse decision (L59).
- Check what the user says against the code, and surface a contradiction (L63).
- Update `CONTEXT.md` when a term, relationship or rule is settled. No implementation details (L67-L69).
- Create the Grilling Record at the first answer (L77).
- Append each question, its options, the recommendation and the answer before asking the next question (L78).
- At shared understanding, complete every Decision, set `Status: active`, and add the row to `summary.md` (L80).

### Load points

One piece of about 610 words before the first question. The record bullets (L77-L81, about 200 words after treatment) are first needed at the first answer and could travel with the record template instead.

### Problems

1. **L75-L83 "In short" restates `GRILLING-RECORD-FORMAT.md` L106-L129**, and `specify.md` L66 loads both files together.
2. **L41 and L80 disagree on when `summary.md` is created.** L41: "create it, with its `summary.md`, when the first Grilling Record is written" (a draft). L80: the row is added at shared understanding, "when that creates `summary.md`".
3. **L43 is the third file that points at `decisions.md`**, the file that was not opened.
4. **L73 lists callers** (`/grill-with-docs`, an architecture review) that do not concern a spec-driven run.
5. **L67 links `CONTEXT-FORMAT.md`**, which the fallback list in `specify.md` L66 does not name and the trial never read.

---

## 6. `skills/domain-modeling/GRILLING-RECORD-FORMAT.md` (2,171 words)

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L8` intro (120w) | A record is the complete account of one session | MA | First answer | O7 | SR only; L5 says "No script checks this" | `CONTEXT.md` L47-48 | followed | SHRINK → 40 | - |
| `L9-L14` file name and IDs (143w) | Unique slug; Decision IDs D-slug.k, never renumbered | MA | First answer | O7 (stable references) | prose only | `domain-modeling/SKILL.md` L77; `specify.md` L107, L145 | followed | SHRINK → 90 | Drop the git-conflict rationale. |
| `L15-L93` record template (496w) | The record's layout: header, Context, Session path, Decisions, Design, Review, Consequences, Related | MA | First answer (header, Context, first block); the rest at close | O7, O3 | SR (`spec-reviewer.md` L61-66). `prep_review.py` L191-204 reads the summary row only | - | followed | KEEP | A template, needed when the file is written. |
| `L94-L105` completeness rules (323w) | Record every question, option and field; one choice per Decision; trade-off never blank | MA; SR checks | Each append; at close | O7 | SR only (`spec-reviewer.md` L61-67) | `spec-reviewer.md` L61-66 restates six of the nine | followed in structure; one content error (mistake 12: Q3 says "has" for "lacks") | SCRIPT → 200 | A record validator can check the required headings, five fields per Decision, Options, Recommended and Answer in each block, no `_(written when the grill closes)_` left in an active record, and the header against its `summary.md` row. `spec.md` and `tasks.md` have validators; the record has about 2,400 words of format prose and none. |
| `L106-L111` first answer; later answers (152w) | Create the file at the first answer; append before the next question | MA | First answer | O7 | prose only | `domain-modeling/SKILL.md` L77-78; `specify.md` L72, L105 | followed | SHRINK → 60 | Keep what the first write contains; the timing is in the skill file. |
| `L112` resuming (67w) | Continue a draft record; never re-ask | MA | Only when a draft record exists for the subject | O7 | prose only | `specify.md` L70; `domain-modeling/SKILL.md` L79 | not exercised | MOVE → 0 | Same trigger as `specify.md` step 1.6. |
| `L113-L116` finish; status (71w) | At shared understanding complete the record and set it active | MA | Close of the grill | O7, O3 | SR (`spec-reviewer.md` L66) | `domain-modeling/SKILL.md` L80; `specify.md` L140 | followed | KEEP | - |
| `L117-L133` changing a Decision later (308w) | Rewrite in place with a Changed line; no replacement markers | MA | Only when a Disposition, the Design phase or a later feature changes a recorded Decision | O7, O3 | CR (`change-reviewer.md` L50-51) | `review.md` L54-92; `design.md` L128-134; `domain-modeling/SKILL.md` L81; `SKILL.md` L40; `CONTEXT.md` L44 | not exercised during Specify, where it was read | MOVE → 15 | Trigger as in "When". |
| `L134-L160` `summary.md` format and table rules (407w) | The index: one row per finished record, sorted by date | MA | Close of the grill, when the row is added | O3 (consumers find the Decisions) | SR (`spec-reviewer.md` L66: a missing row) | `decisions.md` L40-51, L63; `domain-modeling/SKILL.md` L80 | followed | SCRIPT → 120 | Four of the seven columns repeat the record's header (L157). A script can write and repair the row; the agent writes only the Summary sentence. |
| `L161-L165` legacy lines (84w) | When creating summary.md, list the legacy decision sources | MA | Only when `summary.md` is first created in a repository that has `docs/adr/` or an old `STATE.md` log | O3 | prose only | `decisions.md` L81 | not exercised | MOVE → 0 | Trigger as in "When"; a script that writes the index can add the lines. |

### Totals

| | Words now | Words left |
| --- | --- | --- |
| KEEP | 567 | 567 |
| SHRINK | 415 | 190 |
| SCRIPT | 730 | 320 |
| MOVE | 459 | 15 |
| **File** | **2,171** | **1,092** |

### Kernel

- One record per session, at `.specs/decisions/<slug>.md`, with a slug no other file has (L11-L12).
- Decision IDs are `D-<slug>.k` and are never renumbered (L13).
- The Session path holds every question, every option offered, the recommendation and the answer (L96).
- Each Decision has Choice, Reason, Trade-off, Binds and Decided by (L99).
- "You decide" is recorded as the answer, and the Decision is marked `Decided by: agent` (L97).
- The record is `draft` until the user confirms shared understanding; then it is `active` and gets its row in `summary.md` (L113, L156).
- A changed Decision is rewritten in place with a `Changed` line (L121).

### Load points

| Piece | First needed | Words after treatment |
| --- | --- | --- |
| Start a record: file name and IDs, the header, Context and Session-path block of the template, what the first write contains | The first answer | about 440 |
| Close a record: the Decisions, Design, Review, Consequences and Related parts of the template, the completeness rules, finishing, the `summary.md` row | The user confirms shared understanding | about 640 |
| Moved out: changing a Decision later (308), resuming (67), legacy lines (84) | Their triggers | 459 today |

### Problems

1. **L5 admits the gap**: "No script checks this: the wording below is the only guard."
2. **L117-L132 is read at Specify and needed only on a later change.** `review.md` L54-92 restates it in 838 words for the step that does need it.
3. **L141 puts the read rule inside every repository's index.** The fixed opening paragraph of `summary.md` restates `decisions.md` section 1. When the rule changes, every `summary.md` already written is stale.
4. **L157: four columns copied from the header by hand.**
5. **L96 "Nothing is summarised away" and L104 "Do not compress a record" produce records of 9,745 to 18,369 words here**, which every consumer in the area is then told to open (`decisions.md` L46).
6. **L101 asks for the purpose twice**: the record's `Purpose` line "repeats the purpose in the spec's Problem Statement".
7. **The placeholder at L110** (`_(written when the grill closes)_`) has no check that it was replaced.
8. **Mistake 12 shows the limit of format rules.** The record said "has" where it meant "lacks". No completeness rule catches a wrong word; only the user reading the answer back does.

---

## 7. `skills/domain-modeling/CONTEXT-FORMAT.md` (479 words)

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L34` structure (118w) | The layout of CONTEXT.md: Language, Relationships, Rules | MA | When the first term is settled; when an entry is added | O3 | SR (`spec-reviewer.md` L69-70); CR (`change-reviewer.md` L64) | - | never read | KEEP | A template. |
| `L35-L44` rules (203w) | Pick one word per concept; project-specific terms only; write only what the grill settled | MA | When an entry is added | O3, O6 (L42: never invent an entry) | SR (`spec-reviewer.md` L69-70) | `domain-modeling/SKILL.md` L67-69 | never read | SHRINK → 140 | L39 says the same thing three times. |
| `L45-L74` single or multi-context (158w) | A CONTEXT-MAP.md lists several contexts | MA | Only when `CONTEXT-MAP.md` exists, or a second context is being created | O3 | prose only | `domain-modeling/SKILL.md` L12-41 | never read | MOVE → 15 | Trigger as in "When". |

### Totals

| | Words now | Words left |
| --- | --- | --- |
| KEEP | 118 | 118 |
| SHRINK | 203 | 140 |
| MOVE | 158 | 15 |
| **File** | **479** | **273** |

### Kernel

- An entry is a bold term, a definition of one or two sentences, and an `_Avoid_` list (L12-L14).
- Only terms specific to this project (L39).
- Write an entry only when the grill settles it (L42).
- No implementation details (L43).

### Load points

One piece of about 260 words, when the first term, relationship or rule is settled. The multi-context part opens on its trigger.

### Problems

1. **Reachable only through a link the fallback omits.** `specify.md` L66 names three files to read when no skill tool exists; this is not one of them. The trial never read it.
2. **L45-L73 duplicates `domain-modeling/SKILL.md` L10-L41.**
3. **Two headings named "Rules"**: L29 inside the template and L35 for the file's own rules.

---

## 8. The 13 Critical Rules: where each is written again

Counts are places outside the rule's own line in `SKILL.md`. A place is one line or one contiguous block that states the instruction, not a bare mention of the term. Counts are a floor: a different reader could count a few more. The two ADRs under `docs/adr/` and the mentions in `setup-spec-driven` are named and not counted.

| Rule (`SKILL.md` line, words) | Skill files, with lines | Agents | Outside the inventory | Places | Enforced by | Trial |
| --- | --- | --- | --- | --- | --- | --- |
| 1. Scenarios are the contract (`L29`, 35w) | `SKILL.md` L3; `specify.md` L174, L552; `standards.md` L52, L77-79, L84; `implement.md` L85-87, L108, L408, L447-449; `coding-principles.md` L39; `tdd/SKILL.md` L39, L64; `validate.md` L141-142, L317; `CONTEXT.md` L112, L120, L171 | `change-reviewer.md` L57 (as a check) | `validate_scenarios.py` L5-6 (docstring); `docs/adr/0002` | 20 | `validate_scenarios.py` L124-136, L164-176 | followed |
| 2. The gate decides (`L30`, 19w) | `SKILL.md` L155; `implement.md` L34, L128-133, L146-147, L232; `sub-agents.md` L60; `validate.md` L76-81; `tdd/SKILL.md` L67; `tasks.md` L301-307, L509 | none | - | 10 | `validate_tasks.py` L246-247 (the field exists) | followed |
| 3. Commit and test integrity (`L31`, 108w) | Commit per Task, status in the same commit: `SKILL.md` L3, L155; `implement.md` L3, L34, L230-237, L311, L466, L468; `tasks.md` L10, L503; `sub-agents.md` L60; `memory.md` L88; `CONTEXT.md` L20, L169 (14). Never weaken or skip: `implement.md` L92-94, L98, L108-109, L218; `coding-principles.md` L40-43, L45 (6). Claim or drop, no Legacy Path: `implement.md` L95, L205; `coding-principles.md` L44; `standards.md` L45, L111-118; `CONTEXT.md` L132, L135-136; `validate.md` L317 (8). Rule-breaking tests removed: `implement.md` L88, L96; `standards.md` L70-71, L120; `tdd/mocking.md` L85-86 (5) | `change-reviewer.md` L59, L60, L66 | `codebase-design/DEEPENING.md` L34 | 37 | Commit rules: prose only (`check_commit.py` checks the message format). Claim or drop: `validate_scenarios.py` L141-144 | broken in part (mistakes 4, 12) |
| 4. The Verifier always runs (`L32`, 31w) | `SKILL.md` L3, L11-12, L19, L111, L157, L161; `implement.md` L7, L336-344, L355, L475; `validate.md` L9, L18, L249, L384; `sub-agents.md` L90, L92, L124, L145; `tasks.md` L212; `lessons.md` L29; `CONTEXT.md` L155-156, L178 | none (mentions at `change-reviewer.md` L6, L15) | `validate_state.py` L5-15 (docstring) | 23 | `validate_state.py` L102-120 | followed |
| 5. Execution Approval (`L33`, 48w) | `SKILL.md` L3, L11-12, L18, L19, L57, L72, L109, L111, L112; `specify.md` L554; `design.md` L232; `tasks.md` L214; `implement.md` L13, L47, L378, L396, L470, L477; `review.md` L8, L16-19, L45, L47, L104; `validate.md` L17; `tickets.md` L99, L105; `tdd/SKILL.md` L10; `CONTEXT.md` L39-40, L178; `spec-review/SKILL.md` L3; `code-review/SKILL.md` L3 | `spec-reviewer.md` L3; `change-reviewer.md` L3 | `diagnosing-bugs/SKILL.md` L118, L172; `prototype/SKILL.md` L32; `docs/adr/0001` | 36 | `disable-model-invocation` for the reviews; the wait for "go" is prose | followed for building; misread as "continue" (mistake 8) |
| 6. Blast radius (`L34`, 35w) | `implement.md` L334, L380, L472; `review.md` L21 | none | - | 4 | prose only | not exercised |
| 7. Search before you add (`L35`, 28w) | `SKILL.md` L3, L178, L194; `standards.md` L46, L124-140; `specify.md` L62, L78, L90, L257, L332, L553; `design.md` L80, L195-197, L231; `implement.md` L69-71, L401, L471; `coding-principles.md` L26; `code-analysis.md` L7; `CONTEXT.md` L93-99 | `spec-reviewer.md` L37, L57, L58, L100-111; `change-reviewer.md` L62, L68 | - | 26 | `validate_spec.py` L177-182 (non-empty section); `prep_review.py` L138-150 (reviews only) | broken (mistake 1), caught by nobody |
| 8. Only through spec-driven (`L36`, 72w) | `SKILL.md` L57, L68, L72; `tdd/SKILL.md` L3, L10; `implement.md` L43-47; `tickets.md` L159; `decisions.md` L119; `specify.md` L123; `CONTEXT.md` L178 | none | `diagnosing-bugs/SKILL.md` L118, L172; `prototype/SKILL.md` L26, L32; `grill-with-docs/SKILL.md` L11-13, L33; `improve-codebase-architecture/SKILL.md` L79 | 17 | prose only | followed |
| 9. Publish tickets on a go-ahead (`L37`, 82w) | `SKILL.md` L18, L110, L137, L173; `tickets.md` L3, L11, L87, L95-99, L101-108, L116-128, L130-134, L142-152, L217, L219, L220; `tasks.md` L195, L262, L502; `review.md` L108-110; `implement.md` L380 | none | `setup-spec-driven/SKILL.md` L3, L38, L99 (mentions of the trigger) | 20 | prose only | not exercised |
| 10. Foreign plans are never edited (`L38`, 67w) | `SKILL.md` L85, L114, L174; `decisions.md` L112, L116, L118, L119; `specify.md` L123, L127, L216, L324; `review.md` L46, L90; `finding-format.md` L86; `CONTEXT.md` L59-60 | `spec-reviewer.md` L91-98 | - | 16 | `prep_review.py` L247-264, L333-363 (review path) | not exercised |
| 11. graphify-out is never deleted (`L39`, 103w) | `SKILL.md` L100; `standards.md` L142; `code-analysis.md` L7 (partly) | none | - | 3 | prose only | not exercised |
| 12. Decisions live in Grilling Records (`L40`, 71w) | `SKILL.md` L3, L15, L69-70, L79, L82-84, L102, L109, L120, L128, L183; `specify.md` L5, L51, L140-145, L149; `design.md` L9, L21, L108, L126, L132-134, L209, L225; `implement.md` L15, L491; `memory.md` L7, L9, L56, L80; `review.md` L38, L56, L70-75, L87, L89; `domain-modeling/SKILL.md` L43, L73, L81; `GRILLING-RECORD-FORMAT.md` L119-129, L136-141; `decisions.md` L3-7, L57, L81; `standards.md` L17; `tdd/SKILL.md` L19-26; `CONTEXT.md` L43-44, L47-48 | `spec-reviewer.md` L22-27, L66-67; `change-reviewer.md` L23-27, L50-52 | `diagnosing-bugs/SKILL.md` L12; `improve-codebase-architecture/SKILL.md` L27, L73; `grill-with-docs/SKILL.md` L20, L24; `setup-spec-driven/domain.md` L9 | 54 | SR reads the record; scripts test only the link line | followed |
| 13. Every addition names its need (`L41`, 89w) | `CONTEXT.md` L79-81, L175; `grilling/SKILL.md` L24, L38; `finding-format.md` L77; `coding-principles.md` L21-24, L51; `specify.md` L37, L110, L151, L170, L232, L234; `design.md` L98; `standards.md` L41; `implement.md` L205, L324-332; `tdd/SKILL.md` L63 | `spec-reviewer.md` L76-82; `change-reviewer.md` L77-83 (both cite "Critical Rule 13" by number) | - | 20 | SR and CR, Simplicity; author side prose | broken (mistake 6), caught by nobody |

The thirteen rules take 788 words in `SKILL.md` and are written again in at least 286 other places.

What the counts show:

- **Repetition did not buy compliance.** The two rules the trial broke with nobody catching it, Rule 7 and Rule 13, are written 26 and 20 more times. Rule 3 is written 37 more times and its commit part was bent. The rules that held (1, 2, 4) each have a script or a gate behind them.
- **The least-restated rules are the ones with no outcome behind them or no trigger in a normal run**: Rule 11 (3 places) and Rule 6 (4 places). Rule 11 still takes 103 words in the always-loaded file.
- **Seven of the thirteen rules defer to a reference for their content** (`standards.md` for 1, 3, 7, 11; `decisions.md` for 10, 12; `tickets.md` for 9). The trial's main agent opened none of those three files.
- **Rules 9 and 10 serve none of the nine outcomes directly** and were not exercised. Together they are 149 words in the always-loaded file and are restated in 36 places.

---

## Cross-file observations

1. **Summaries let the model skip the source, and the summary is where the important line gets lost.** `specify.md` L51-L60 summarises `decisions.md`; L62 and L64 point to `standards.md`. Neither file was opened by the trial's main agent. The sentence that would have prevented mistake 1 is in `standards.md` L128 and in no summary. A step should either carry the whole instruction or name a script. "Follow X from top to bottom" followed by a paraphrase of X gets the paraphrase.

2. **The scripts already do for the reviewers what prose asks of the author.** `prep_review.py` computes four things and prints them in a "Review context" block: whether graphify is on PATH (`ensure_graphify`, L138-150), which rule files the repository has (`standard_sources`, L162-167), which Grilling Records belong to the feature (`feature_records`, L191-204), and whether every Finding has a Disposition (`disposition_status`, L112-128). The author is told to work out the same four things by reading `standards.md` section 4, `standards.md` section 1, `decisions.md` section 1 and `review.md`. A "Specify context" block and an "Execute context" block from the same functions would replace about 1,400 words in this partition (the SCRIPT and MOVE rows of `specify.md` step 1 and of `decisions.md` sections 0 to 2) and would have prevented mistake 1.

3. **The path token exists and the main skill does not use it.** `render-adapters.js` L26 and L62-67 substitute `{{SPEC_DRIVEN_DIR}}` in every installed skill file. Only the two agents and the two review skills contain the token. `SKILL.md` and eleven references write `<skill-dir>` instead (53 occurrences in 12 files) and ask the model to resolve it (mistake 13).

4. **The read rule is the workflow's most repeated instruction and its most expensive one.** It is restated or pointed to in at least twelve files, runs at every phase and before the first test of every Task, and in this repository selects 38,149 words of records for any work under `skills/`. Nothing says which part of a record a consumer reads. A consumer that plans, builds or tests needs the current `Choice` lines of project-binding Decisions (7,650 words here, and a script can print only those whose Areas overlap). Only the Spec Reviewer needs Session paths.

5. **Hand-kept copies are where the stale data is.** In this partition: the `summary.md` row (four header fields copied by hand; `decisions.md` section 2 exists for when they disagree), the traceability table's Status column (mistake 12), the record's `Purpose` line repeating the spec's Problem Statement (`GRILLING-RECORD-FORMAT.md` L101), the spec's Decisions table repeating the record's Decisions (`specify.md` L145), and the `## Steps` list of a Small spec repeating `tasks.md`. Each copy has prose to keep it in step and no script that does.

6. **The Grilling Record is the only planning artifact without a validator.** `spec.md`, `tasks.md`, tests, commits and `validation.md` each have a script. The record has `GRILLING-RECORD-FORMAT.md` (2,171 words), the "In short" list in `domain-modeling/SKILL.md` (276), and six bullets in `spec-reviewer.md` L61-66, and the format file says itself that nothing checks it.

7. **No file states a phase stop.** `SKILL.md` L33, `specify.md` L554 and `design.md` L232 all say agreement is provisional. None says "end your turn". Mistake 8 follows from the text as written.

8. **Templates with filled optional sections work against Rule 13.** Both spec templates show `Unchanged Behavior`, `Changes to Earlier Specs`, P2, P3 and Edge Cases as complete example blocks, each under a bracketed "only when" note. A model completing a template fills what the template shows.

9. **History is written as instruction.** "No pace menu", "no separate discussion step", "never write an ADR, an AD-NNN entry or a per-feature `context.md`", "there is no separate discuss step". These tell a reader not to do things only an earlier version of the skill did.

10. **Harness assumptions in this partition**: a skill-loading tool (`specify.md` L66, with a fallback), sub-agents and named agent types (`SKILL.md` L32, L149-L161), per-sub-agent models (L159), Context7 and web search (L196-197), `fd` (a hard stop), `graphify` (a hard stop that is stated only in `standards.md`). Only the Verifier has a written rule for the capability being absent (`SKILL.md` L161).

11. **This repository's own specs pin the text being shrunk.** Its three feature specs hold 220 Scenarios, 163 of them `inspect` Scenarios about what the skill files say (for example SPC-01: "`SKILL.md` SHALL hold a Critical Rule stating the need test"; FIX-06 on the wording of the Auto-Sizing table). 195 lines of those specs name files in this partition. No script re-checks an `inspect` Scenario (`validate_scenarios.py` L38-40), so removing text will not fail a gate, but `CONTEXT.md` L177 says a Scenario changes only through its owning spec. The shrink therefore needs a `## Changes to Earlier Specs` section with many rows, or a Decision that retires those Scenarios in bulk. This is also how the text grew: each review Finding became a criterion that some sentence SHALL exist, and no criterion ever said a file SHALL stay short.

12. **What Specify costs to read.** As the trial read it: `SKILL.md`, `specify.md`, `grilling`, `domain-modeling` and the record format, 14,514 words. As written, adding `decisions.md`, `CONTEXT-FORMAT.md`, `standards.md` and `lessons.md`: about 20,000. After the treatments above and with step-sized pieces: about 7,300 words for a Medium run through Specify, and no single piece above about 1,100 words.
