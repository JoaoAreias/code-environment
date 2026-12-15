# Audit: what in the skills serves a staff engineer's outcomes

Date: 2026-12-12. Input for the `fit-smaller-models` feature (D-fit-smaller-models.3 and .4).

## Question

The workflow's prompts are 56,224 words in 28 files. Which parts contribute to the outcomes the owner wants from a coding agent, which only add reading, and what could a smaller model do without?

The nine outcomes, in the owner's words: no bugs (O1), low coupling (O2), respects the design (O3), reuse of libraries, frameworks and existing code (O4), useful tests (O5), simplicity (O6), honesty (O7), true edge cases (O8), minimal change (O9).

## Method and limits

- Four agents each read one group of files completely and classified every section: what it says, who reads it, when, which outcomes it serves, what enforces it, where else it is stated, what the trial showed, and a treatment (KEEP, SHRINK, MOVE behind a trigger, DELETE, or SCRIPT). Their briefs asked them to be strict and to open the scripts before calling a rule enforced.
- The evidence for "followed" or "broken" is one recorded run by GLM 5.3 Flash (`small-model-trial-glm.md`). One run is an observation, not a rate.
- The "words after" figures are the agents' estimates.
- I re-ran these claims myself and they hold: the completion gate's hole (finding 5), the 163 `inspect` Scenarios (finding 12), the Lessons count (finding 14), the unused `STATUS_VALUES`, the `{{SPEC_DRIVEN_DIR}}` token, and the 38,149 words of Grilling Records.

The section-by-section tables are in `skill-audit/`: `A-planning.md`, `B-design-tasks.md`, `C-execute-verify.md`, `D-reviews.md`, with the section inventory in `inventory.md`.

## Result in numbers

| Group | Files | Words now | Main path after | Behind a trigger after |
| --- | --- | ---: | ---: | ---: |
| Planning entry and the grill | `SKILL.md`, `specify.md`, `decisions.md`, `grilling`, `domain-modeling` (3 files) | 16,837 | about 7,800 | about 170 of trigger lines |
| Design, Tasks, standards | `design.md`, `tasks.md`, `tickets.md`, `standards.md` and five small references | 16,262 | about 3,300 | about 2,500 to 2,900 |
| Execute and verification | `implement.md`, `sub-agents.md`, `validate.md`, `tdd` (3 files) | 14,489 | about 2,100 for the author, 1,550 for the Verifier | about 2,200 in eight files |
| Reviews | `review.md`, `finding-format.md`, both agents, both review skills | 8,636 | about 4,500 | about 145 of trigger lines |
| **Total** | 28 | **56,224** | **about 19,300** | **about 5,000** |

Of today's words, about 7,900 were marked KEEP as they are, about 23,700 SHRINK, about 14,700 MOVE, about 6,300 SCRIPT, and about 3,500 DELETE.

## Findings

1. **Only checks survive.** In the trial's Execute, 20 of 39 applicable steps were done, 12 partly and 7 not. Every pass-or-fail check ran. Every skipped or faked step was prose. The script-backed steps take about 400 words of `implement.md`; the prose-only self-review takes 1,163 and produced one sentence per Task.
2. **A pointer to another file is not followed.** The model read the reference named for the phase it was entering, and never a side reference (`standards.md`, `decisions.md`, `tickets.md`, `lessons.md`). Where a step holds a summary plus a pointer, the summary is the instruction, and the line that would have prevented the false graphify claim exists only in `standards.md:128`.
3. **Each rule is written many times.** The 13 Critical Rules (788 words) are restated in at least 286 places. The two that were broken and caught by nobody, search before adding and the Need rule, have 26 and 20 copies. The model gave the repetition as its reason for skipping `standards.md`.
4. **Scripts already compute for the reviewers what the author gets as prose.** `prep_review.py` finds graphify, the rule files, the feature's Grilling Records, the Dispositions and the skill directory. The author is told to work out the same things by reading. A context block for the author would replace about 1,400 words in the planning files alone.
5. **The completion gate has a hole.** `validate_state.py` takes its verdict from the sensor's `Result:` line. A report with a GAP row and "Overall: Not Ready" passes, and so does a report with no sensor (`skill-audit/validate-state-cases/`). It never runs `--all`.
6. **The Verifier has no fixed brief.** Both reviewers have an agent file and a script-built context. The Verifier's prompt is written by the agent it checks. In the trial that prompt listed the faults to inject and dropped `--since` and `--all`.
7. **Fields that are written and never read go stale or false.** These are the traceability Status, the `Status: Draft` lines, the "Test count" boxes, the adequacy tables, the Phase Execution Map and the three check tables of `tasks.md`. About a third of the `tasks.md` template has no reader: 502 of the trial plan's 1,352 words.
8. **The reviewers' dimensions are not the nine outcomes.** Five outcomes have a dimension (O1, O3, O5, O6, O7). Low coupling has one bullet, minimal change half a line, and "use libraries and frameworks" is checked nowhere. Communication and Thought Partnership map to no outcome, and Functional Correctness is empty in every Spec Review.
9. **Files address the wrong reader.** `validate.md` is the Verifier's checklist and holds the author's UAT, fix and Lessons steps. `sub-agents.md` holds the author's batching rules and is handed to the Verifier, who read 1,818 words meant for others.
10. **No file states a phase stop.** Three files say agreement is provisional; none says to end the turn.
11. **Templates show optional sections filled in.** A model completing a template fills what it shows, which is how an unrequested `## Unchanged Behavior` criterion appeared.
12. **This repository's own specs pin the text to be cut.** Its three features hold 220 Scenarios, and 163 of them are `inspect` Scenarios about what the skill files say. No script re-checks them, but a Scenario changes only through the spec that owns it. This is also how the text grew: each accepted Finding became a criterion that some sentence SHALL exist, and no criterion ever said a file SHALL stay short.
13. **The read rule selects 38,149 words of Grilling Records** for any work under `skills/`, and never says which part to read. An author needs the current Choice lines of the project-binding Decisions, about 7,650 words here.
14. **The Lessons store has 25 entries and none confirmed.** Nothing has ever loaded one.
15. **A missing tool or agent is improvised around.** The files name graphify, `fd`, a skill tool, sub-agents and named agent types, Context7, SonarQube, `gh` and ast-grep. Only the Verifier has a written rule for a capability being absent.
16. **Nine more defects in the trial**, beyond the 13 already reported. Three are false statements: `Searched:` lines with no search run, "Test count" boxes ticked with wrong numbers, and a Verifier report that says a script ran after a table it preceded. In each case a template supplied the sentence and the model kept it. A tenth is in the review: an accepted Finding changed a gate, the Decision that set it was never rewritten, and the model said no Decision had changed.

## What the smaller model did well

It obeyed every exit code, committed once per Task, saw red before green, repaired its own bad commit and reported it. As Verifier it built a working fault-injection harness and cited `file:line` for every Scenario. As reviewer, with an improvised prompt, it found the plan's one real defect. The numbered steps of `review.md` held; its one long conditional section did not. The mechanical core of the workflow fits this model. The text it could not carry is the text that asks it to audit itself in prose.

## The shape the audits converge on

- **Step-sized pieces by reader.** For example, Execute for the author becomes a 200-word start, three per-Task pieces of about 1,050 words together, and a 175-word close. No piece is above about 1,100 words.
- **Pieces follow the sequence.** Each one carries the few sentences its step needs, with no side pointers.
- **A script prints the facts.** One phase-start script reports graphify, the rule files, the binding Decisions' Choice lines and the skill's path, the way `prep_review.py` does for reviews.
- **One home per rule.**
- **A fixed brief for the Verifier**, built like the reviewers', and a stated stop when an agent type is missing.
- **Unread fields are deleted or computed.**
- **Trigger files** for what a normal run does not need: batch workers, a touched old test, a Task on an earlier spec, UAT, fakes, publishing Tickets, pause and resume, Lessons.

## Second pass: one independent agent per file (2026-12-15)

The owner asked for a second audit: one independent sub-agent per file, across every Markdown file under `skills/` and `agents/`, each reporting what is too verbose, what contradicts other files, and what other files already cover. 51 agents ran on Opus, one per file. Each wrote a report and a findings file under `skill-audit/per-file/`; the brief they followed is `per-file/BRIEF.md`. They were not shown the first pass.

| Group | Files | Words now | Saved by shortening | Covered elsewhere | No purpose | Estimated left | Contradictions (high confidence) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| The workflow: `spec-driven`, `grilling`, `domain-modeling`, `tdd`, both review skills, both agents | 28 | 56,224 | 10,399 | 15,227 | 1,044 | 29,626 | 148 (44) |
| Skills that hand their result to the workflow: `diagnosing-bugs`, `codebase-design`, `improve-codebase-architecture`, `grill-with-docs`, `prototype`, `setup-spec-driven` | 15 | 11,559 | 2,736 | 2,503 | 378 | 6,558 | 58 (7) |
| Unrelated skills: `caveman`, `escrita-natural`, `research`, `resolving-merge-conflicts` | 8 | 7,693 | 880 | 1,843 | 47 | 4,934 | 25 (10) |
| **Total** | 51 | 75,476 | 14,015 | 19,573 | 1,469 | 41,118 | 231 (61) |

The "estimated left" column counts only shortening, de-duplication and removal inside each file. It does not count moving parts behind triggers, which the first pass estimated separately.

What the 231 claimed contradictions are:

- **17 are a file against a script.** The prose says a script does something it does not do. Examples: `validate.md` says a duplicate row fails for any Scenario, and the script checks only `inspect` Scenarios; `lessons.md` says the script enforces grounding, and it accepts any non-empty source; the spec template's `## Unchanged Behavior` criterion has no traceability row, so a spec copied from the template fails `validate_spec.py`; `diagnosing-bugs` tells the agent to leave its repro uncommitted, and `prep_review.py` then refuses the Spec Review the same skill asks for.
- **50 are inside one file.** Examples: the `tasks.md` reference names three sections in one place and two in another; `sub-agents.md` gives three batching examples that no single rule produces; `implement.md` demands that the test count never drops and also demands removing certain tests.
- **164 are between two files.** Many are the same conflict reported from both sides.

I read the cited lines for a sample of the high-confidence claims (the agent-made Decision rule, the Verifier's fix round, the order of script and table in verification, the `lessons.py` default audience, the position of the `Plan:` line in the review context, the scope-tiered closure gate, the SonarQube stop). All of them hold as reported. The medium and low claims are not individually verified.

Most contradictions have one right side: the script, a defined glossary term, or an active Decision. The ones that are real choices between two rules, and so belong to the owner, are:

1. Who may change a Decision the agent made: Design on its own (`design.md` L132, the spec template), or only the user (`decisions.md` L57, `review.md` L88).
2. What happens after the Verifier finds gaps: the fix Tasks run at once (`SKILL.md` L111, `implement.md` L362), or the user approves the fix plan first (`validate.md` L191).
3. How many scopes and spec templates there are: `SKILL.md` describes four depths, `specify.md` has two templates, the closure gate is "skipped" at Small while `validate_spec.py` runs at every scope, and the Small template lacks sections other rules send content to.
4. Which independent check covers coupling, design fit, reuse, simplicity and minimal change when no Change Review runs: the Change Reviewer stops without a SonarQube MCP, and the Verifier's Code Quality table is thirteen ticks without evidence.
5. Whether the Lessons layer stays: `lessons.md` has nine contradictions, three different signal lists and a writer (the Verifier) that is elsewhere told to write nothing but its report.
6. What `diagnosing-bugs` does with its repro at hand-off.
