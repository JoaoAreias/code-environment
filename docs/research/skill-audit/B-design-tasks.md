# Audit B: design, tasks and the supporting references

Files audited, all under `skills/spec-driven/references/`: `design.md`, `tasks.md`, `tickets.md`, `standards.md`, `coding-principles.md`, `code-analysis.md`, `context-limits.md`, `memory.md`, `lessons.md`. Together 16,262 words (`wc -w`).

## How to read the tables

- **Reader**: MA = main agent, BW = batch worker, SR = Spec Reviewer, CR = Change Reviewer, V = Verifier.
- **Outcomes**: O1 to O9 from the brief. `none` means the section contributes to none of them.
- **File short names**: SKILL = `skills/spec-driven/SKILL.md`; impl = `references/implement.md`; val = `references/validate.md`; rev = `references/review.md`; dec = `references/decisions.md`; spec = `references/specify.md`; sub = `references/sub-agents.md`; fmt = `skills/domain-modeling/GRILLING-RECORD-FORMAT.md`; SRa = `agents/spec-reviewer.md`; CRa = `agents/change-reviewer.md`; CTX = `CONTEXT.md`. Scripts are under `skills/spec-driven/scripts/`.
- **Trial**: what the GLM run did with the section. "never read" means no agent opened the file. Where the same rule reached the model through another file, the row says so. The trial evidence is the transcripts and the clone under `~/Documents/sdd-trials/2026-12-11-glm-5.3-flash-omp/`.
- Word counts are `wc -w` over the line range. "→ Nw" is my estimate of the words left after the treatment.

## Totals for the nine files

| File | Now | KEEP | SHRINK | SCRIPT | MOVE | DELETE | Main path after | Loaded on a trigger after |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| design.md | 3,243 | 28 | 1,956 | 713 | 340 | 206 | ~1,290 | 0 new (targets exist elsewhere) |
| tasks.md | 5,056 | 316 | 2,983 | 436 | 198 | 1,123 | ~1,250 | ~100 |
| tickets.md | 2,880 | 0 | 160 | 797 | 1,379 | 544 | ~40 | ~910 with a publish script, ~1,300 without |
| standards.md | 2,011 | 92 | 646 | 383 | 890 | 0 | ~460 | ~640 (most of it for the reviewers) |
| coding-principles.md | 642 | 175 | 248 | 0 | 219 | 0 | ~290 | ~200 |
| code-analysis.md | 420 | 0 | 0 | 52 | 0 | 368 | 0 | 0 |
| context-limits.md | 121 | 0 | 0 | 0 | 0 | 121 | 0 | 0 |
| memory.md | 716 | 0 | 0 | 0 | 625 | 91 | 0 | ~330 |
| lessons.md | 1,173 | 0 | 0 | 0 | 1,043 | 130 | 0 | ~350 |
| **Total** | **16,262** | **611** | **5,993** | **2,381** | **4,694** | **2,583** | **~3,330** | **~2,500 to 2,900** |

The columns KEEP to DELETE count today's words by the treatment their row received. A normal Medium run with one Ticket loads about 3,300 words from these files after the treatments. Today such a run is told to read `design.md`, `tasks.md`, `coding-principles.md`, `standards.md` and `tickets.md`: 13,832 words.

---

## 1. `design.md` (3,243 words)

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L8` Goal, when Design is required, what `design.md` holds · 128w | Medium and above always write `design.md`; Small only for an architectural choice. | MA | Design, on entry | O3: a design exists for the Change to follow | `prep_review.py` `feature_target` L296-297 stops `/spec-review` when `design.md` is missing at Medium+. Content: prose only | SKILL L16, L62-64, L70, L72 | followed | SHRINK → 45w | Restates SKILL's scope table. L7 only forward-references steps 1.6 and 2. |
| `L9-L12` Decisions go into the Grilling Record · 76w | Write each design choice under `## Design` in the record; never an ADR. | MA | Design, at the first choice | O3, O7: agent choices stay visible | SR (SRa L67); no script | SKILL L40; L106-128; L126 (same ban again); L224 | followed | SHRINK → 25w | The ban on ADRs and `AD-NNN` is stated at L9, L126 and SKILL L40. |
| `L13-L20` Step 1.1 read spec and record · 89w | Read the spec and its record; `Decided by: user` rows are locked. | MA | Design, before the first choice | O3 | SR (Session path against Spec, SRa L59); CR (CRa L69) | L223 | followed (same session as Specify) | SHRINK → 50w | One instruction and one rule. |
| `L21-L29` Step 1.2 Decisions that bind the design · 209w | Re-run the read rule for the paths the design adds; conform or ask to change. | MA | Design, before the first choice | O3: existing architecture and conventions | SR (SRa L39); CR (CRa L49-52); no script | dec (whole file); spec L51-60; tasks L51; impl L15; `tdd/SKILL.md` L19-26; SKILL L40, L128 | skipped: `dec` never opened, no read rule run at Design. Not among the 13 mistakes | SHRINK → 60w | L21 re-lists the steps of `dec` in 100 words, which let the model feel it knew the rule without opening the file. |
| `L30-L31` Step 1.3 load confirmed lessons · 43w | Run `lessons.py list --status confirmed`. | MA | Design, on entry | none so far: this repo has 25 lessons and 0 confirmed | prose only | SKILL L129; spec L49; lessons L92-110 | skipped at Design (run once at Specify, returned nothing) | MOVE | Trigger: a phase starts in a new session and the store holds a confirmed lesson. Better done by a script (see cross-file 3). |
| `L32-L33` Step 1.4 load `grilling` and `domain-modeling` · 50w | Load the two sibling skills, or read their files. | MA | Design, before the first question | O7 (indirect: Decisions recorded in one format) | prose only | spec L66 | followed in effect (loaded at Specify) | SHRINK → 20w | Needed only when Design starts in a fresh session. |
| `L34-L35` Step 1.5 read the Simplicity rules · 28w | Read the Simplicity section of `coding-principles.md`. | MA | Design, before the first choice | O6 | SR Simplicity dimension (SRa L76-82) | SKILL L131; coding-principles L3 | followed | KEEP (inline the text) | The pointer loads a 642-word file to obtain 58 words. Inlining the bullets costs the same 30 words. |
| `L36-L49` Step 1.6 research · 140w | Unfamiliar technology: look it up in a fixed order; never invent an API. | MA | Trigger: the design uses a library, API or pattern this codebase does not use yet | O1, O7, O4 | prose only | SKILL L189-205 (the same chain and the same "never fabricate" paragraph) | not exercised | SHRINK → 25w | A second copy of SKILL L189-205. One line with the trigger is enough. |
| `L50-L62` Concerns found while reading code · 156w | Raise a concern only with a concrete case; one question: handle or accept. | MA | Design, while reading the code the feature touches | O8: real cases only; O6 | SR (SRa L75 asks for a concrete failure case) | spec L114; L84; L199-205; L230; standards L105-109 | not exercised | SHRINK → 60w | The five-category list (L52-56) invites concern-hunting, which works against O8. The concrete-case rule is the part that matters. |
| `L63-L69` Step 2 preamble · 78w | Ask design questions by the `grilling` rules. | MA | Design, when a choice is the user's | O7 (indirect) | prose only | `grilling/SKILL.md`; dec L123-130 | not exercised (no question was asked) | SHRINK → 20w | Two of its three sentences are pointers to other files. |
| `L70-L71` Map the core to modules and ask the user · 67w | Map the core to modules; put the mapping to the user as one question. | MA | Design, the first question | O2, O3: the hard-to-reverse placement is the user's | prose only. SR checks that the Problem Statement names the core (SRa L68), not that the mapping was confirmed | template L152 ("as confirmed with the user"); CTX L83-85 | **broken (mistake 8)**: "No design question went to the user" | SCRIPT | See Problems 1 and 2. A check can require that `## Core` cites a Decision whose record line says `Decided by: user`. The prose stays (~60w) and gains "ask, then end your turn". |
| `L72-L73` Ideas about how to build · 33w | Raise how-to-build ideas in Design, not in Specify. | MA | Design | O4, O6 (weak) | prose only | `grilling/SKILL.md` L40-45 | not exercised | SHRINK → 10w | A routing note; `grilling` owns the rule. |
| `L74-L77` The approach question · 85w | Ask about the approach only when real alternatives exist; otherwise decide and record. | MA | Design, after the core mapping | O6, O7 | SR (agent-decided high-impact Decisions, SRa L41) | L7; L124 | followed (D-.11 recorded as `agent`) | SHRINK → 45w | |
| `L78-L85` Step 3 code reuse · 96w | Search for an equivalent of every planned component; fill the reuse table. | MA | Design, before a component is designed as new | O4 | SR re-runs the searches (SRa L57-58). `prep_review.py` `ensure_graphify` L138-143 guarantees graphify for the reviewer only. No script reads the table | standards L126-140; SKILL L35; spec L62; impl L71; coding-principles L26; L227, L231 | **broken (mistake 1)**: the reuse table cites `grep` over `src/`; graphify was never run | SCRIPT | One command that checks graphify on PATH, runs the query and prints the row to paste. A check that every reuse row has a filled "Searched" cell. Prose → 40w with the command inline. |
| `L86-L99` Step 4 three structures, Middle Out · 209w | Core gets typed interfaces; periphery one typed line; public side only. | MA | Design, after the mapping is confirmed | O2, O6, O3 | SR (periphery with core-level structure, SRa L79; names against CTX, SRa L69) | template L150-189 (same `load_rates` example at L90 and L169); CTX L83-89 | followed | SHRINK → 110w | The template shows the same structures. "Type annotations are never overengineering" is also SKILL L41, SRa L81, CRa L82. |
| `L100-L103` Step 5 coupling · 115w | Periphery depends on core; add an abstraction only in two named cases. | MA | Design, per connector that touches the core | O2, O6, O5 (a seam a test can fake) | SR and CR Simplicity "coupling, both ways" (SRa L80, CRa L81) | `tdd/mocking.md` L7, L12-43; standards L68; impl L88; template L181-183 | followed | SHRINK → 70w | Keep the direction and the two-case rule. The four coupling kinds are a label nobody acts on: no reviewer check names them. |
| `L104-L105` Postel's law · 67w | Outputs follow the contract; design no handling for inputs nobody has seen. | MA | Design, per outside connector | O6, O8, O1 | SR Simplicity; prose | template L185; coding-principles L24 | followed | SHRINK → 40w | |
| `L106-L129` Step 6 record every Design Decision · 550w | Add each Decision to the record with the next ID; link from `design.md` and the spec. | MA | Design, as each choice is made | O3, O7 | SR as "completeness guard" (SRa L61-67, which says no script checks the record). `validate_spec.py` L197-222 checks only that spec table rows are filled | fmt L15-93, L94-115; `domain-modeling/SKILL.md` L71; rev L54-90; L224 | followed (D-.11 and D-.12, Session path note, spec rows, `validate_spec.py` re-run) | SCRIPT | Mechanical checks the SR does by reading: every `D-<slug>.k` linked from `design.md` exists in the record; a record has `## Design` when `design.md` exists; each Decision has its five fields. Prose → 180w: drop the example (L112-123), the third ADR ban (L126) and the index upkeep (L127, already fmt L133). |
| `L130-L136` Changing an existing Decision · 297w | Rewrite a Decision where it lives, with a `Changed` line; three cases. | MA | Trigger: the design must depart from an existing Decision (its own agent Decision, another record's, or a legacy one) | O3, O7 | CR (CRa L50-51) | fmt L117-133 (the owner of the rule); rev L56-90 (same `billing-retries` example at rev L75); SKILL L40; L225 | not exercised | MOVE | Third copy of the same procedure. Main path keeps one line (~25w) that names the trigger and points at fmt. |
| `L137-L220` Template and the Decision link rule · 521w | The shape of `design.md`. | MA | Design, at the moment `design.md` is written | O2, O3, O4 | `prep_review.py` L296-297 (existence only) | steps 2 to 6 | followed; `**Status**: Draft` went stale (mistake 12); Risks section written as "None" although L201 says leave it out | SHRINK → 330w | Delete `**Status**` (L146: no step sets it, nothing reads it). Make the mermaid block and `## Allocation` optional (no later file names Allocation). Delete `## Tech Decisions` and the hand-computed anchor rule (L207-217): the header line L145 already names the Decisions, and the spec table repeats them. |
| `L221-L233` Tips · 206w | Ten reminders. | MA | never needed on its own | O6 and O7 for two bullets; none for the rest | prose only | eight bullets restate L19-21, L36-48, L58, L76, L80, L106-128, L130 | read | DELETE (relocate two bullets, ~60w) | L229 ("split a part only when...") and L232 ("agreement is provisional") are real rules that exist only here. Move L229 into step 4 and L232 to a closing step. |

### Totals

- Now: 3,243 words.
- KEEP 28 · SHRINK 1,956 · SCRIPT 713 · MOVE 340 · DELETE 206.
- After: about 1,290 words in the main path, of which about 330 are the template. The moved text needs no new words: its targets already exist (fmt L117-133 for changing a Decision; a phase-start script for lessons).

### Kernel

- Medium and above: write `design.md` before Tasks. Small skips Design unless the change holds an architectural choice.
- Before choosing anything, check the Decisions that bind the paths you will touch. A `Decided by: user` Decision is locked. On a conflict, conform or ask the user, naming the Decision ID.
- Name the core from the Problem Statement, map it to modules, and ask the user to confirm the mapping. One question, then end your turn.
- Ask an approach question only when real alternatives exist. Otherwise take the plain approach and record it as `Decided by: agent`.
- Search for an existing equivalent of every planned component and write the query you ran into the reuse table. If graphify is missing, stop and say so.
- The core gets typed public interfaces. Each peripheral part gets one typed line. Private details are not designed.
- Dependencies point from periphery to core. Add an abstraction only where the core would depend on an outside system, or where a Scenario's test must fake the dependency.
- Split a part only when it is reused, tested alone by a Scenario, or changes for unrelated reasons. Design no handling for inputs nobody has seen.
- Write every choice as a Decision under `## Design` in the feature's Grilling Record, as you make it. `design.md` only links.
- Present `design.md` and stop. Agreement means "continue to Tasks", never "build".

### Load points

| Piece | First needed | Holds (today's lines) | Words |
| --- | --- | --- | ---: |
| design/1-context | Design starts, before any choice | L1-12, 1.1, 1.2, 1.4, Simplicity bullets inline | ~230 |
| design/2-choose-and-record | the first design choice | L63-77 (core mapping question with the stop, approach question) and step 6 | ~315 |
| design/3-structures | after the user confirmed the mapping | steps 3, 4, 5, the split rule from L229, the concern rule from L58-61 | ~350 |
| design/4-template | the moment `design.md` is written | L139-205 | ~330 |
| design/5-finish | after `design.md` is written | present and stop (L232) | ~30 |
| trigger: research | the design uses technology the codebase does not use yet | SKILL L189-205 already holds it | 0 new |
| trigger: changing a Decision | the design must depart from an existing Decision | fmt L117-133 already holds it | 0 new |

### Problems

1. **The core-mapping question contradicts its neighbours.** L70 says to put the mapping to the user unconditionally. L74 says to take a plainly right approach without asking, and L7 says the approach question is asked "only when real alternatives exist". The model merged the two and asked nothing (mistake 8). The template's "as confirmed with the user" (L152) is the only other mention.
2. **No step ends the phase.** The process stops at step 6. "Present and stop" exists only as the last Tip (L232). The model wrote the spec, the design and the tasks in one turn (mistake 8).
3. **`design.md` has no validator.** `validate_spec.py` and `validate_tasks.py` cover the other two plan files. For `design.md`, `prep_review.py` L296-297 checks only that the file exists. Both mistakes made inside Design (1 and 8) were prose-only rules.
4. **Pointers to files the model never opened.** L21 (`decisions.md`), L80 (`standards.md` section 4, which holds "if graphify is missing, stop") and L30 (`lessons.md`). In the trial the main agent opened none of the three.
5. **A Decision is written in three artifacts.** The record holds the text, `design.md` `## Tech Decisions` holds a link row (L207-214), and L128 adds the same row to the spec's table. In the trial, adding the spec rows caused a failed multi-hunk edit and a whole-file rewrite of `spec.md`. The anchor rule at L217 is computed by hand and no script checks that a link resolves.
6. **`**Status**: Draft | Approved` (L146) has no writer.** No file says when to change it. It was stale in the trial (mistake 12). It is also stale in this repository: all three finished features (each with a PASS `validation.md`) have a `design.md` that still says "Draft".
7. **Two rules live only in Tips**: L229 (when to split a part) and L232 (agreement is provisional).
8. **Harness dependencies**: the skill tool to load `grilling` and `domain-modeling` (L32), the Context7 MCP and web search (L43, with "never skip steps" in SKILL L203), the `spec-reviewer` agent that "will check every new row" (L80). In the trial the reviewer was improvised (mistake 2), and it did not flag the false graphify claim.
9. **Template and text disagree on the diagram.** L76 says "use mermaid diagrams when helpful"; the template always has one (L174-179). The model drew a three-node diagram for two endpoints.
10. **`## Allocation` has no reader.** No other file names it. Test locations and commands are in `tasks.md`; deployment is outside this workflow.
11. **"Tech Decisions" scope is unclear.** L209 says "every Decision this design depends on", then narrows it to the `## Design` section. The model also listed three Specify Decisions.
12. **Research is "Optional but Recommended" in its heading (L36)** while SKILL L64 lists research as required at Complex scope.

---

## 2. `tasks.md` (5,056 words)

The inventory lists `L205` as one 2,073-word row. I split it. The template's code fence is broken (Problems 1), so where the template ends is not defined; the rows below follow the content.

### Process sections

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L14` Goal, Tasks at every scope, Ticket and Task · 200w | Every Spec gets `tasks.md`; slice into Tickets, then Tasks. | MA | Tasks, on entry | O9 (the work is laid out before it is built) | `prep_review.py` L294-295 (no `tasks.md`, no Spec Review); impl L47 | SKILL L17, L68, L71-72; CTX L15-21; L130-140; tickets L5, L19 | followed | SHRINK → 50w | "Tickets first" is stated six times (L3, L12, L130, L140, L492, tickets L19). The two definitions repeat CTX and L132-140. |
| `L16-L45` Why granular tasks · 163w | One task is one component, function, endpoint or file change. | MA | Tasks, when cutting Tasks | O9 | `validate_tasks.py` L248-250: WARN when `Where` names several files | L142-145; L420-435; sub L84 | followed | SHRINK → 25w | Rationale plus an example that decomposes by UI component with no Scenario, the layer-by-layer cut the rest of the file forbids. See Problems 6. |
| `L47-L51` Step 1 load the plan · 68w | Read the spec, record and design; re-run the Decisions read rule. | MA | Tasks, on entry | O3 | SR (SRa L39) | design L19-21; dec | partly: `dec` never opened. The Spec Reviewer then found a project-binding Decision missing from the gates (SR1-F3) | SHRINK → 30w | |
| `L53-L76` Step 1.5 find test types and commands · 377w | Read the repo's testing rules, sample tests, take commands from the repo, never invent. | MA | Tasks, before the two tables are written | O5, O1 (the gate runs the real commands), O4 | `validate_tasks.py` L46, L231-233: the two headings must exist; nothing reads their content. The gate itself at Execute. SR (SRa L48) | standards L11-19 (same list of rule files as L61-63); impl L207 | partly: one test file sampled, not 5 to 10; commands taken from the Makefile; the quick gate left out the project's bound checks, caught by SR (SR1-F3) | SHRINK → 120w | Drop the ecosystem enumeration at L75 (about 80 words of "illustrative" file names), the duplicate rule-file list, three "ALWAYS", and "decide which of two paths". |
| `L77-L106` Test Coverage Matrix: table, proof types, example · 391w | Write one row per code layer: test type, location, command. | MA | Tasks, when the matrix is written | O5 | heading presence only. Proof types are enforced from `spec.md` by `validate_scenarios.py` L163-176, never from this table | spec step 3.5; CTX L115-116; standards L52; impl L85, L100; "the Scenarios set the tests" in CTX L171, impl L179, L209, val L143 | followed | SHRINK → 120w | L89-93 (195w) re-explains proof types. The "Proof type" column "repeats" the spec (L89) and no script reads it. Keep the header and two example rows. |
| `L107-L117` Gate Check Commands table · 84w | Three gate levels with their commands. | MA; later BW, V | Tasks, when the table is written; read at every Task's gate | O1, O5 | heading presence; impl step 5 (L132) and val L78 run the commands | impl L137-144 | followed (see SR1-F3 above) | KEEP | The commands are what every later gate runs. |
| `L119-L126` Co-located tests · 171w | A Task writes the tests of the `test` Scenarios it names; tests are never separate Tasks. | MA | Tasks, when cutting Tasks | O5 | `validate_tasks.py` L254-257 (tests need named Scenarios) and L258-267 (every Scenario assigned); the Task gate's `validate_scenarios.py --only` (impl L134) | L147; L193; L457-486; impl L85 | followed | SHRINK → 50w | The four-row "Done when must include" table is derivable from `Tests` and `Gate`. |
| `L128-L139` Step 2.1 slice into Tickets · 255w | Day-sized vertical Tickets with blocked-by edges; Small gets one Ticket. | MA | Tasks, before the first Task | none directly. Tickets serve the product team's view (tickets L3). Vertical slicing helps O1 and O5 only when a feature has more than one Ticket | `validate_tasks.py` `ticket_problems` L153-168 and `REQUIRED_SECTIONS` L46 | tickets L21-29 (the same bullets, longer); CTX L15-17; L255-264 | followed (one Ticket, K1) | SHRINK → 90w | Main path: "up to about a day of work is one Ticket K1 that lists every Task" plus the markup. The multi-Ticket rules open on a trigger: the work is more than about a day or about ten Tasks. |
| `L140-L146` Step 2.2 cut Tickets into Tasks · 103w | Number Tasks across the file; each belongs to one Ticket; one deliverable each. | MA | Tasks, when cutting Tasks | O9 | `validate_tasks.py` L156-161 | L10; L38-43; CTX L19-21 | followed | SHRINK → 50w | |
| `L147-L148` Each Task claims only the Scenarios its change delivers · 64w | Name in `Scenarios` what this Task's change delivers. | MA | Tasks, per Task | O5, O1 | `validate_tasks.py` L254-267 checks naming and complete assignment. It does not check "Scenarios its Ticket covers" (it never reads `Covers`) nor that the Scenario can run at that Task | L119; L193; L461-465 | **broken (mistake 3)**: the delete Task claimed DEL-01.S1, whose Then calls a search built by a later Task | KEEP | This is the rule mistake 3 broke. It needs the closure check of L479-486 beside it. |
| `L149-L150` One Task per changed earlier spec · 97w | One Task applies all rows for one earlier spec, in one commit. | MA | Trigger: `spec.md` has a `## Changes to Earlier Specs` section | O1, O5 | SR (SRa L53); `validate_scenarios.py --all` | spec L196-218; impl L118-126 | not exercised | MOVE | Main path keeps one line with the trigger (~20w). |
| `L151-L153` Step 3 define dependencies · 13w | "What MUST be done before this task can start?" | MA | Tasks, per Task | O1 | `validate_tasks.py` L273-282 (no dependency on a later phase) and L284-308 (diagram equals `Depends on`). Neither tests whether the order is right | none | **broken (mistake 3)**; a second order error was found by SR (SR1-F4) | KEEP (rewrite, with L479-488: ~80w) | Thirteen words carry the step that went most wrong, while about 600 words elsewhere check that two drawings of the order agree. |
| `L155-L164` Step 4 execution plan and phase size · 218w | One phase per Ticket; keep a phase under about ten Tasks. | MA | Tasks, after the Tasks are cut | none (worker logistics) | `validate_tasks.py` `parse_phase_membership` L171-189 | sub L16-32; SKILL L151-155; impl L41; tickets L23; L394-416 | followed (3 Tasks, inline) | SHRINK → 30w | The batching rationale is in `sub-agents.md`, which is loaded at Execute when it applies. |
| `L166-L171` Step 5 run `validate_tasks.py` · 161w | Run the script before presenting; non-zero means restructure. | MA | Tasks, after `tasks.md` is written | O1, O5, O7 | the script; `prep_review.py` L309-311 re-runs it for the reviewer | SKILL L46, L53 | followed: it failed once and the model fixed the file | SHRINK → 45w | The list of what the script checks is the script's own output. |
| `L172-L177` Checks 1 to 3: build three tables · 89w | Build the granularity, cross-check and co-location tables and show them. | MA | Tasks, before presenting | none beyond the script | Check 2: script L284-308. Check 1: script WARN L248-250. Check 3: script L242-267 in part | L420-486 | followed in form. All rows said "Match" or "OK". One cross-check row said "Match" for an edge the script then rejected. No table saw mistake 3 | DELETE | Author self-attestation. The script computes two of them and can compute the third. |
| `L178-L186` Check 4: Tickets · 197w | What the script fails on, and what you check by reading. | MA | Tasks, before presenting | none (Ticket bookkeeping) | `ticket_problems` L153-168 | L130-138; L255-264; tickets L27-29, L56-60 | followed | SCRIPT | L185 says the script "cannot check" that `Covers` names every criterion and Scenario. It can: the IDs are machine-readable. Add: union of `Covers` equals the spec's IDs; a Task's Scenarios sit in its Ticket's `Covers`. Prose → 0. |
| `L187-L188` Legacy plan · 47w | For a legacy plan the Ticket rules only warn. | MA | Trigger: the `spec.md` beside `tasks.md` has no `**Grilling Record**:` line | none for new work | `validate_tasks.py` L229 (`ticket_sink`) | dec L104-112; SRa L89 | not exercised | MOVE | The script already prints WARN instead of ERROR; the agent needs no prose on a normal run. |
| `L189-L192` Show the tables; the plan is provisional · 89w | A failing row means restructure; agreement never starts Execute. | MA | Tasks, when presenting | O7, O3 (no build before approval) | the human (Execution Approval) | SKILL L33; rev L16; impl L13; L214 | followed (nothing was built early). No stop between phases (mistake 8) | SHRINK → 30w | Becomes "present `tasks.md` and stop". |
| `L193-L194` Scenario assignment · 41w | Every Task with tests names Scenarios; every Scenario is assigned. | MA | (restatement) | O5 | `validate_tasks.py` L254-267 | L147 | followed | DELETE | Restates L147; the script enforces both halves. |
| `L195-L198` No publishing here; fix Tickets come later · 101w | Never publish or add a `Tracker` line in Tasks. | MA | Tasks, when presenting | none of O1 to O9; guards an external side effect | the human | SKILL L37; tickets L95-99, L64-87; rev L108-110; impl L357-362, L380 | followed | SHRINK → 20w | The fix-Ticket sentence belongs where a fix round happens (impl step 9, rev). |
| `L199-L203` Step 6 pick each Task's tools · 54w | Name an MCP or skill in a Task only when it needs one. | MA | Trigger: a Task cannot be done without a named MCP server or skill | none | prose only; nothing reads `**Tools**` | L362-365; L497 | not exercised | MOVE | Ten words inline cover it. |

### Template sections: who reads each one

"Script" means `validate_tasks.py`. "Later reader" is a step, script or person that reads the section once `tasks.md` exists.

| Template part | Script reads it? | Later reader | Trial | Treatment |
| --- | --- | --- | --- | --- |
| `L208` title | no | the human | written | KEEP |
| `L210-L216` `## Execution Protocol (MANDATORY)` · ~90w | no | No step refers to it (no other file contains the words "Execution Protocol"). Its intended reader is a fresh session told to "implement `tasks.md`". SKILL L53 and impl L13, L43-47 say the same | copied verbatim into the artifact; not re-read at Execute (turn 10 read only the Task lines) | SHRINK → 25w: one sentence. Also drop "Do not search for skill files by filesystem path", which contradicts SKILL L25 (Problems 8) |
| `L220-L222` `**Spec**`, `**Design**`, `**Grilling Record**` | no. The script finds `spec.md` by directory (`check` L226) and reads nativeness from `spec.md` itself (L229) | `prep_review.py` L298-303 builds the same list on its own. A human | written | SHRINK → 15w (keep Spec and Grilling Record) |
| `L223` `**Status**: Draft \| Approved \| In Progress \| Done` | no | nobody. No step ever sets it | stale "Draft" after PASS (mistake 12) | DELETE |
| `L227` HTML comment ("do not manually populate") | no | nobody; it addresses the agent that is doing the populating | dropped | DELETE |
| `L229-L231` `## Test Coverage Matrix` | heading presence only (`REQUIRED_SECTIONS` L46, `section_present` L85-86, L231-233). Content is never parsed | Execute step 4 (impl L83); BW payload (sub L54); SR (SRa L48); Check D (impl L207) | filled and used | KEEP. Drop the "Proof type" column |
| `L233-L235` `## Gate Check Commands` | heading presence only | Execute step 5 (impl L132, L137-144); V build gate (val L78, L110); BW (sub L54) | filled and used | KEEP |
| `## Tickets` heading | presence. Missing is an ERROR for a native plan and a WARN for a legacy one (L229, L233) | | written | KEEP while the script requires it |
| `### K<n>:` heading | yes (`TICKET_RE` L48, `parse_tickets` L138-141) | publishing | written | KEEP |
| `**Delivers**` | no | publishing only (issue body, tickets L168); the human | written | KEEP (one line) |
| `**Covers**` | no | publishing only (tickets L176-179); "yours to check by reading" (L185) | written | SCRIPT (see Check 4 row) |
| `**Blocked by**` | yes (`parse_tickets` L147-149, `ticket_problems` L162-167) | Execute step 2 (impl L55); publish order | `none` | KEEP |
| `**Tasks**` | yes (`parse_tickets` L144-146, `ticket_problems` L156-161) | sub-agent batching | written | KEEP |
| `**Tracker**` | no | written and read by publishing only (tickets L114, L121, L132) | absent | KEEP in the publish piece only |
| `L255-L264` field-rules comment · 164w | no | nobody. Restates L130-138 and tickets L56-60 | dropped | DELETE |
| `L268-L282` `## Execution Plan` | heading presence. Its fenced arrow lines are parsed (`parse_diagram_edges` L192-219, which reads every fenced block in the file). Its `### Phase N` headings match L177 but assign no Task, because no Task heading follows them | Execute counts Tasks here for batching (impl L41); fix rounds "add a phase" here (tickets L85, impl L361, rev L100) | written | SHRINK. It holds nothing that `Depends on` and the Tickets' `Tasks` lists do not hold. Removing it needs a script change (Problems 5) |
| `### Phase N:` headings inside `## Task Breakdown` (L288, L352) | yes: the only source of phase membership (`parse_phase_membership` L171-189). If they are missing, the forward-phase check silently does nothing (L277 `continue`) | batching | written | KEEP, and say in the template that they are required |
| `#### T<n>:` heading | yes (`TASK_RE` L47); also `validate_state.py` `_appears_complete` L91 | Execute | written | KEEP |
| `**What**` | no | the implementer; reviewers | written | KEEP |
| `**Where**` | yes (L108-110; several files give a WARN, L248-250) | Execute "files to touch" (impl L20, L309) | written | KEEP |
| `**Depends on**` | yes (L102-107; L273-308) | Execute step 2 (impl L55) | written; wrong (mistake 3) | KEEP |
| `**Reuses**` | no | the implementer, loosely (impl L465). Not enforced | written | KEEP (one line, only when something is reused) |
| `**Requirement**` | no | the traceability update (impl L234). The value is derivable from the Scenario IDs (`DEL-01.S1` contains `DEL-01`) | written | DELETE for Tasks that name Scenarios |
| `**Tools**` | no | the implementer | absent | MOVE (only when needed) |
| `**Done when**` checklist | not by `validate_tasks.py`. `validate_state.py` `_appears_complete` L93 looks for any unchecked `- [ ]`, in cross-check mode only | Execute (impl L171-187, L330); CR (CRa L66); val L7 | ticked per Task. Three of the four lines per Task are boilerplate derivable from `Gate` and `Scenarios`: 9 lines and 87 words for 3 Tasks. "Test count: [N]" is guessed before the code exists and checked against nothing | SHRINK: one tick line per Task, plus free text only for what `Scenarios` and `Gate` do not say |
| `**Tests**` | yes (L111-113; missing is an ERROR L242-243; `none` is a WARN L244-245) | Execute step 4 | written | KEEP |
| `**Scenarios**` | yes (L114-116; L254-267) | the Task gate's `--only` IDs | written | KEEP |
| `**Gate**` | yes (L117-119; missing is an ERROR L246-247) | Execute step 5 | written (`quick` on all three) | KEEP |
| `**Commit**` (only on T4, L377) | no | Execute step 7; the model wrote one per Task and used each verbatim | written | KEEP or DELETE, but make it consistent: today one of four example Tasks has it |
| `L381-L392` `## Phase Execution Map` | not required. Its fenced lines are parsed as extra edges, so a typo here raises a parity error | nobody. A second drawing of the same order | copied | DELETE |
| `L394-L416` "How phase-based execution works" and the orchestrator's role · 250w | no | nobody. The same text is sub L14-32 and L73-80 | copied in a shortened form | DELETE |
| `L420-L435` `## Task Granularity Check` · 113w | no | nobody. No other file names it | written, three rows, all "Granular" | DELETE |
| `L439-L453` `## Diagram-Definition Cross-Check` · 143w | no. The script computes the same comparison from the source (L284-308) | nobody | written by hand, with a wrong "Match" | DELETE |
| `L457-L477` `## Test Co-location Validation` table and rules · 239w | no. The script covers part of it (L242-267) | nobody reads the table. SR reads the fields themselves (SRa L48) | written, all "OK" | SCRIPT: `none` if and only if no Scenario is named; `inspect` only when every named Scenario is `inspect`; otherwise at least one `test` Scenario. Then DELETE the table |
| `L479-L488` Resolving compilation dependencies · 130w | no | the author, while ordering Tasks | **broken (mistake 3)**: this is the rule, 430 lines below the step that needs it | KEEP: move it up to step 3 as the closure check |
| `L490-L505` `## Tips` · 205w | no | nobody; twelve restatements | not copied | DELETE |
| `L507-L510` `## Task Verification Standards` · 54w | no | nobody; restates the template | not copied | DELETE |

In the trial's `tasks.md` (1,352 words for a 19-line Change), 502 words sat in parts that no script, step or person reads or that repeat another field: the Execution Protocol, the Phase Execution Map, the three check tables and the Done-when boilerplate.

### Totals

- Now: 5,056 words.
- KEEP 316 · SHRINK 2,983 · SCRIPT 436 · MOVE 198 · DELETE 1,123.
- After: about 1,250 words in the main path: about 930 of process and about 320 of template. About 100 words wait behind triggers.

### Kernel

- Every Spec gets a `tasks.md`, written from the template. Nothing is built from a plan in chat.
- Take the test, lint and build commands from the repo's own files and write them into Gate Check Commands. Never invent a command. No tests in the repo: ask the user.
- Up to about a day of work is one Ticket, `K1`, listing every Task. More than that: slice into day-sized vertical Tickets.
- One Task is one deliverable and one commit. It states `Where`, `Depends on`, `Scenarios`, `Tests` and `Gate`.
- A Task writes the tests of the `test` Scenarios it names. Tests are never a separate later Task. Every Scenario is named by some Task.
- Closure check: for each Scenario a Task names, everything its Given, When and Then steps call must exist already or be built by this Task or an earlier one. If not, reorder or merge.
- `Tests: none` only when the Task names no Scenario. `Tests: inspect` only when all its Scenarios are `inspect`.
- Run `validate_tasks.py` and fix every error before you show the file.
- Present `tasks.md` and stop. Never publish Tickets and never start Execute from here.

### Load points

| Piece | First needed | Holds (today's lines) | Words |
| --- | --- | --- | ---: |
| tasks/1-start | Tasks starts | L1-14, L49-51 | ~80 |
| tasks/2-gates | before the two tables are written | L53-126 | ~360 |
| tasks/3-slice-and-order | when Tickets and Tasks are cut | L128-148, L151-164, L479-488 | ~360 |
| tasks/4-template | the moment `tasks.md` is written | L207-377 without the parts marked DELETE | ~320 |
| tasks/5-validate-and-present | after `tasks.md` is written | L166-171, L189-195 | ~125 |
| trigger: many Tickets | the work is more than about a day | tickets section 1 | (in tickets) |
| trigger: earlier specs | `spec.md` has `## Changes to Earlier Specs` | L149-150, or impl step 4c | ~100 |
| trigger: legacy plan | `spec.md` has no `**Grilling Record**:` line | the script's WARN; no prose needed | 0 |
| trigger: batching | Execute, more than about 8 Tasks | `sub-agents.md` | (in sub) |

### Problems

1. **The template's code fence is broken.** It opens with three backticks at L207 and is closed by the first inner fence at L274. The file has seven fence lines (L207, L274, L276, L280, L282, L385, L390), so no line closes the template. `design.md` nests correctly with four backticks (L141, L215). The result: L381-L510 mix an artifact section, three self-check tables, a process rule, Tips and a restatement, with no boundary. The repo's own artifacts copied different subsets: `integrate-skills/tasks.md` has the three tables and no map; `prevent-overengineering/tasks.md` has the map and no tables; `adopt-sdd-ideas/tasks.md` and the trial have all four.
2. **Two template sections sit inside the process as real headings.** `## Test Coverage Matrix` (L81) and `## Gate Check Commands` (L107) are H2 headings inside step 1.5 (H3). In the outline, step 2 (L128) becomes a child of "Gate Check Commands". The template then holds only placeholders for them (L231, L235).
3. **Step 5 points 250 to 290 lines down** for its three checks (L172-176: "see Granularity Check section" and so on), into what looks like the template.
4. **The prose overstates the script.** L170 says the script flags "a `Tests: none` task to confirm names no Scenario". The script prints a WARN for every `Tests: none` Task (L244-245) and never compares it with the Task's `Scenarios`, which it has parsed. L185 says the script "cannot check" `Covers`; it can. The script's docstring says "three pre-approval checks" (L5); L168 says four.
5. **The order of work is written five ways** in one artifact: the Ticket's `Tasks` list, the Execution Plan diagram, each `Depends on`, the listing order of the Task Breakdown, and the Phase Execution Map. The script checks that two of them agree. The trial's one script failure was such a disagreement. The real order error (mistake 3) passed the script, the three tables and the reviewer, and so did a second one the reviewer did catch (SR1-F4). Since execution is strictly sequential (L392), one encoding is enough.
6. **Three wordings of granularity that disagree with the test rule.** L38-43 allows "one file change"; L433-435 says "multiple components or files = MUST split"; the script warns when `Where` names several files (L248-250). L119 requires the Task to write its tests, so a Task with a `test` Scenario always changes at least two files. The example at L18-29 cuts by UI component ("Create submit button") with no Scenario.
7. **The rule that prevents mistake 3 is at L479-L486**, after the Tips-like material and far from step 3 (L151-153), which is 13 words.
8. **L212 contradicts SKILL L25.** The template says "Do not search for skill files by filesystem path". SKILL says to resolve the skill directory and run `python3 <skill-dir>/scripts/...`. The model guessed the path and needed three extra calls (mistake 13).
9. **`**Status**` (L223) lists four states and no step sets any.** In this repository two of the three finished features still say "Draft" in `tasks.md` (`integrate-skills`, `prevent-overengineering`), so the field goes stale for a stronger model too.
10. **`**Commit**` is half-specified**: one example Task has it (L377), Tips L503 says to plan the message in advance, and no step says to write or use it.
11. **Gate levels are inconsistent.** L307 lists `quick/full` as the values of `Gate`; T3 uses `build` (L348). impl L143 says the last Task of a phase runs the Build gate; the template's last Task of phase 2 says `full` (L375). In the trial all three Tasks said `quick`, so no Task's gate was the Build gate.
12. **Batching logistics are pasted into every feature's artifact** (L394-416), including "the benchmarked sweet spot is ~20 tasks → ~3 workers". They name sub-agents a harness may lack.
13. **Pointers the model did not follow**: L51 (`decisions.md`), L59 (`standards.md`), L130 (`tickets.md`). For `tickets.md` the "in short" summary was enough, which shows the summary is the instruction and the pointer is not needed for one Ticket.
14. **`**Requirement**` duplicates `**Scenarios**`** for every Task that names a Scenario, and no script reads it.
15. **The script's phase logic depends on headings the template does not call required.** Phase membership comes only from `### Phase N:` headings in the Task Breakdown. The docstring of `parse_phase_membership` (L172) says it reads the Execution Plan, which is not what the code does.

---

## 3. `tickets.md` (2,880 words)

SKILL L137 says to load this file at Tasks (slicing), when fix tasks are added, and on "publish tickets". In the trial nobody opened it. The one-Ticket plan was written from the summary in `tasks.md` L130-138 and its template.

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L16` Goal, definition, three parts · 160w | `tasks.md` is the source of truth; an issue is a published copy. | MA | whenever the file is opened | none | prose only | tasks L7-12; CTX L15-17 | never read | SHRINK → 40w | A table of contents and two definitions that CTX already holds. |
| `L17-L30` Section 1 slicing: one-day vertical slices · 315w | Day-sized, vertical, demoable Tickets; prefactoring first; edges point back. | MA | Trigger: the work is more than about a day (more than about ten Tasks), so it needs several Tickets | O1, O5 (weak: each slice can be verified end to end); O9 (prefactoring is its own slice) | `validate_tasks.py` `ticket_problems` L153-168 checks membership and edge order. Size, vertical and demoable: prose, plus SR's "Is the task breakdown sane?" (SRa L57) | tasks L130-138 (five of the seven bullets); CTX L15-17, L169 | never read. The summary in `tasks.md` was enough for one Ticket | MOVE (→ ~200w) | Unique here: the demo test (L25) and prefactoring first (L26). The rest repeats `tasks.md`. |
| `L31-L40` Wide refactors: expand-contract · 186w | Sequence a codebase-wide mechanical change as expand, migrate, contract Tickets. | MA | Trigger: one mechanical change (a rename, a retype) breaks call sites across the codebase, so no vertical slice can land green | O1 (the build stays green), O9 | prose only | tasks L133; L215 | never read; not exercised | MOVE (→ ~150w) | A rare case with a clear trigger. |
| `L41-L62` What a Ticket holds · 154w | The Ticket markup and its five fields. | MA | Tasks, when `## Tickets` is written | none (format) | `validate_tasks.py` `parse_tickets` L123-150 | tasks L138, L243-264 | never read; the template in `tasks.md` was used | DELETE | Third copy of the markup. The artifact is written from the template in `tasks.md`. The `Tracker` line belongs in the publish piece. |
| `L64-L90` Section 2 fix Tickets · 299w | One new fix Ticket per Verifier round or Change Review; never reopen a Ticket. | MA | Trigger: the Verifier returned FAIL, or a Change Review's accepted Findings need fix tasks | O7 (each fix names what it fixes), O1 (each fix runs the normal cycle) | `validate_tasks.py` L156-161: a fix task outside a Ticket fails | impl L357-374; val L195-203; rev L94-104; SKILL L111-112, L157; tasks L197, L263 | never read; not exercised | MOVE (→ ~150w) | The procedure is written out in four files with four worked examples. Keep one copy, at the trigger. |
| `L91-L100` Section 3 intro; only on "publish tickets" · 149w | Publish only on the user's explicit words; publishing and Execution Approval are independent. | MA | Trigger: the user says "publish tickets" | none of O1 to O9; guards an external side effect | the human | SKILL L18, L37, L110; tasks L195; rev L108-110; impl L380 | never read; the ban was followed through SKILL L37 | MOVE (→ ~80w) | The one-line ban stays in SKILL. |
| `L101-L109` Rule 1: a Spec Review with every Disposition first · 178w | Refuse to publish unless the latest Spec Review has all Dispositions. | MA | on "publish tickets", before anything else | none of O1 to O9 (process gate) | prose only. `prep_review.py` holds the same check in code (`latest` L131-135, `disposition_status` L112-128), called only on the Change Review path (L473-479) | SKILL L37; rev L108-110 | not exercised | SCRIPT | A publish precheck that calls those two functions. Prose → ~40w. |
| `L110-L115` Before the first issue · 125w | Find the tracker in `docs/agents/issue-tracker.md`; validate; sort published from unpublished. | MA | on "publish tickets" | none | prose only | none | not exercised | MOVE (→ ~70w) | |
| `L116-L153` Rules 2, 3 and 4 · 619w | Create issues in order; write each ID back at once; never create twice; stop at the first failure. | MA | on "publish tickets" | none (tracker hygiene) | prose only | SKILL L37; L218-220 | not exercised | SCRIPT | It is a deterministic loop: for each Ticket without `Tracker`, create, write back, stop on error. A script cannot create a duplicate issue; a small model following 600 words can. Prose → ~40w. |
| `L154-L187` What an issue says · 305w | The issue body; link the Spec; no label that invites an agent. | MA | on "publish tickets", per issue | none of O1 to O9; O3 weakly (nobody builds from the tracker) | prose only | SKILL L36 | not exercised | MOVE (→ ~180w) | L160 carries history ("the older ticket flow applied such a label"). |
| `L188-L209` The shape per tracker · 258w | Commands and ID format for GitHub, GitLab, local files and others. | MA | on "publish tickets" | none | prose only | `setup-spec-driven/issue-tracker-github.md`, `-gitlab.md`, `-local.md`: the same commands and file layout, which become `docs/agents/issue-tracker.md` | not exercised | DELETE | L190 says that file "has the exact commands". Keep the blocking-edge rule as one line in the issue piece. |
| `L210-L221` Tips · 132w | Seven restatements. | MA | never needed | none | prose only | L21-29, L33-37, L66-71, L97, L121, L132, L146 | never read | DELETE | |

### Totals

- Now: 2,880 words.
- KEEP 0 · SHRINK 160 · SCRIPT 797 · MOVE 1,379 · DELETE 544.
- After: about 40 words in the main path. Behind triggers: slicing about 350, fix round about 150, publishing about 410 with a script or about 800 without.

### Kernel

- A Ticket is a day-sized, demoable, vertical slice. It is never "the backend" or "the tests".
- `Blocked by` names only earlier Tickets. Every Task is in exactly one Ticket.
- Fix work after a Verifier FAIL or a Change Review goes into one new fix Ticket. A finished Ticket is not reopened. Fix Tasks run the normal per-Task cycle.
- Publish only when the user says "publish tickets", and only after a Spec Review whose Findings all have Dispositions.
- One issue per unpublished Ticket, in listing order. Write the Tracker ID into `tasks.md` right after each one. A Ticket with a Tracker ID is never created again. Stop at the first failure.
- An issue links the Spec and says the work is built through spec-driven. It carries no "ready for agent" label.

### Load points

| Piece | First needed | Holds (today's lines) | Words |
| --- | --- | --- | ---: |
| (main path) | Tasks | one sentence: `tasks.md` is the source of truth | ~40 |
| tickets/slice-many | the work is more than about a day | L21-39 | ~350 |
| tickets/fix-round | Verifier FAIL, or accepted Change Review Findings | L66-87 | ~150 |
| tickets/publish | the user says "publish tickets" | L93-186 | ~410 with a script |

### Problems

1. **Three copies of the Ticket markup**: L45-60, tasks L138 and tasks L243-264.
2. **The fix-Ticket procedure is written out four times**, each with its own example: L64-87 (K4), impl L357-374 (K3), val L195-203 (K3), rev L94-104 (K4).
3. **A check that exists in code is done by reading.** Rule 1 (L101-108) asks the agent to open the latest review and read every `**Disposition**` line. `prep_review.py` `disposition_status` (L112-128) does exactly that, for another caller.
4. **Harness and tool dependencies**: the `/spec-review` command (L105; missing agent in the trial, mistake 2), the `setup-spec-driven` skill and its `docs/agents/issue-tracker.md` (L112), the `gh` and `glab` CLIs (L194-195).
5. **Drift detection is manual** (L136): compare every published Ticket's text with its tracker issue, on every "publish tickets".
6. **The ten-Task limit is stated three times** with different detail: L23, tasks L161 (with an exception at L162 that is missing here) and sub L32.
7. **History in a prompt**: L160.
8. **The file is declared a Tasks-phase read (SKILL L137) but is not needed there** for a one-Ticket feature, and the model did not open it.

---

## 4. `standards.md` (2,011 words)

L3 calls this "one rule list, read by everyone". In the trial the main agent never opened it, although five pointers in four files told it to (spec L62 and L64, design L80, tasks L59, impl L17). The improvised reviewer sub-agent did read it. Every rule from this file that the main agent followed reached it through a restatement in SKILL or `implement.md`.

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L8` Purpose · 45w | One list for authors and reviewers. | all | on opening | none | none | rev L10 | reviewer read | SHRINK → 20w | |
| `L9-L20` Section 1: where Repo Standards are found · 210w | Look in agent rule files, contributor docs, tool config and binding Decisions. | MA; SR, CR | Specify, before the first question (spec L64) | O3 | `validate_spec.py` L177-182 fails an empty or placeholder `## Standards`. `prep_review.py` `standard_sources` L162-167 lists the rule files, for reviewers only | spec L64; tasks L59-63 (a third list of the same files); dec L57 | MA never read it; the spec's `## Standards` was filled from spec L64 | SCRIPT | Give the author the list the reviewer already gets: one command that prints the rule files and lint configs present. Prose → 60w. Two prose lists and one code list must agree today (L13-16, tasks L61-63, `STANDARD_SOURCES` L48-58). |
| `L21-L26` Tool-enforced rules, recording, precedence · 84w | Do not re-check what a tool enforces; record the rules in the spec; a Repo Standard beats the baseline. | MA; SR, CR | Specify, when `## Standards` is written | O3, O6 | `validate_spec.py` L177-182 | CTX L69-75 | followed through spec L64 | SHRINK → 60w | |
| `L27-L48` Section 2: Smell Baseline · 429w | Fourteen design smells, each a judgment call with its fix. | CR mainly (CRa L63); SR for two of them (SRa L57, L77); MA and BW in "Check D" (impl L207); V (val L146) | Change Review. Today also after every Task's gate | O2 (five smells), O6 (Speculative Generality), O4 (duplicates), O5 (Legacy Path) | CR, which stops when no SonarQube MCP is available (CRa L13) | CTX L73-75, L93-103, L135-137 | reviewer read at Spec Review; Change Review was not run, so not exercised | MOVE (→ ~330w in the reviewers' piece) | A 14-item judgment list after every Task is noise for a small model. Main path keeps three lines for the author: no Speculative Generality, no Semantic Duplicate, no Legacy Path. L36 and L37 end with the same 31-word sentence. |
| `L50-L65` Section 3 intro: one test, one Scenario, text verbatim · 92w | Each test proves one Scenario and carries its ID and text. | MA, BW; V; CR | Execute, when a test is written | O5 | `validate_scenarios.py`: unknown ID L127-129, missing or drifted text L131-136, several Scenarios L124-125, missing proof L164-176, touched Unclaimed Test L141-144 | SKILL L29; impl L85-86; spec L174; `tdd/SKILL.md` L39 | MA never read it; followed through impl L86 | KEEP | Short, and a script enforces it. |
| `L66-L72` What a test runs and asserts · 256w | Run what the Scenario's behaviour includes; fake the rest through parameters; assert outcomes, not calls. | MA, BW; CR | Execute, when a test needs a fake | O5, O2 | CR (CRa L55-57); the Verifier's sensor indirectly | `tdd/mocking.md` L3-9 (the "full rule"); impl L88 (the same paragraph, almost word for word); SKILL L31; coding-principles L44; design L102 | MA never read it; impl L88 carried it | SHRINK → 60w | The rule is written in full three times with small differences ("local stand-in database" here, "such as in-memory SQLite" in impl, "in-memory SQLite, PGLite or similar" in mocking). Keep a three-clause core; `mocking.md` is the long form, opened when a test needs a fake. |
| `L73-L81` Property-based tests · 141w | A property test may prove a Scenario under four conditions. | MA, BW; CR | Trigger: a Scenario's Given ranges over many inputs ("Given any...") | O5, O8 (weak) | prose only | `tdd/SKILL.md` L41 | not exercised | MOVE | |
| `L82-L100` Behavior Test or Implementation-Coupled Test · 193w | Two questions decide whether a test is useful; red flags. | MA, BW; CR; V | Execute, after a test is written; Change Review | O5 | CR (CRa L57); impl Check B (L183-197, which restates the first question at L197); the Verifier's sensor is the empirical form of question 1 | CTX L119-129; `tdd/SKILL.md` L55-59; val L141-145 | MA never read it; outcome fine (no weakened test, mutants killed) | SHRINK → 90w | The two questions (L84-89) are the most compact statement of O5 in the repository. The red-flag lists repeat impl L183-187 and the tdd anti-patterns. |
| `L101-L110` Scenario quality; failure modes follow the record · 136w | Judge Scenarios as proposed tests; raise a failure mode only as the grill decided. | SR mainly; CR | Spec Review; Change Review | O8 (no imagined edge cases), O5 | SR, CR | SRa L45-47; CRa L58; `finding-format.md` L78 (three more full statements); spec L114 for the author | reviewer read; it raised the two Scenario defects (mistakes 5 and 7) | MOVE (→ ~100w in the reviewers' piece) | Its readers are the reviewers, and their own files already hold it. Keep one statement. |
| `L111-L122` Touch it, claim it or drop it · 184w | A touched old test is claimed by a Scenario or removed, with a `Removed test:` line. | MA, BW; CR | Trigger: the Task modifies, breaks or deletes a test that existed before this feature | O5, O7, O9 | `validate_scenarios.py --since` L141-144 (its message already says "back-fill a Scenario in the spec or drop the test"). The `Removed test:` line: CR only (CRa L59) | SKILL L31; impl L95-96; coding-principles L44; CTX L131-133; `codebase-design/DEEPENING.md` L34 | not exercised | MOVE (→ ~90w) | Five statements. The script's error is the natural trigger. A commit check could require a `Removed test:` line when the diff deletes a test. |
| `L124-L141` Section 4: search before you add · 173w | Run graphify, search by concept, read candidates, reuse; record the search. Stop if graphify is missing. | MA, BW; SR, CR | Specify 1.3, Design step 3, Execute 3.5 | O4, O7 (the search is a Claim) | SR and CR re-run the searches (SRa L37, L58; CRa L62, L68). `prep_review.py` `ensure_graphify` L138-143 covers reviews only. `validate_spec.py` L177-182 checks that `## Existing Capabilities` is not empty. Nothing checks that the author ran graphify | SKILL L35; spec L62; design L80; impl L71; coding-principles L26; code-analysis L7, L87 | **broken (mistake 1)** at Specify and Design: the model decided graphify was missing with `importlib`, did not stop, and searched with `grep`. At Execute it wrote `Searched:` lines from impl L71 | SCRIPT | One command that tests `graphify` on PATH (as `ensure_graphify` does), refreshes the graph, runs the symbol query and prints the `Searched:` line; non-zero exit with the stop message when graphify is absent. Prose → 50w, inline at the three steps. L128 says "if graphify is missing" and no file says how to test that. |
| `L142-L143` Keep the graph cache · 68w | Never delete `graphify-out/`. | MA, BW | any phase | none of O1 to O9; protects the evidence for O4 | prose only. `prep_review.py` L144-149 keeps it out of git | SKILL L39 (103 words), L100; code-analysis L7 | followed | SHRINK → 20w | Four statements. SKILL rule 11 is the one the main agent reads. |

### Totals

- Now: 2,011 words.
- KEEP 92 · SHRINK 646 · SCRIPT 383 · MOVE 890 · DELETE 0.
- After: about 460 words for the author's main path. About 640 behind triggers, of which about 430 are read only by the reviewers.

### Kernel

- Read the repo's own rule files and lint configuration. List the rules that touch the feature in the spec's `## Standards`. A Repo Standard beats the Smell Baseline.
- Each test proves exactly one Scenario and carries its ID and Given/When/Then text, copied from the spec.
- Run for real everything the Scenario's behaviour includes. Fake only what lies outside it, passed in as a parameter. Assert outcomes, not calls, except for a message sent outside the system.
- A useful test fails under a plausible wrong implementation and still passes after a refactor that keeps the behaviour.
- A test from before this feature that you touch is claimed by a back-filled Scenario or removed, with a `Removed test:` line. Never keep old code alive for it.
- Before adding a capability, a component or an exported symbol: refresh the graph, search by concept words, read the candidates, reuse or extend. Record the search. If graphify is missing, stop and tell the user.
- Never delete `graphify-out/`.
- For reviewers: a smell is a judgment call with a reason. A failure-mode Finding follows what the Grilling Record decided.

### Load points

| Piece | First needed | Holds (today's lines) | Words |
| --- | --- | --- | ---: |
| standards/repo-standards | Specify, before the first question | L11-25 (or a script's output plus L21-25) | ~120 |
| standards/search | Specify 1.3, Design step 3, Execute 3.5 | L126-140 | ~50 inline |
| standards/tests-core | Execute, before the first test | L52-64, the core of L68-71, L84-89 | ~220 |
| standards/author-smells | Execute, after a Task's gate | three lines from L41, L45, L46 | ~30 |
| trigger: property tests | a Scenario's Given ranges over many inputs | L75-80 | ~120 |
| trigger: old test touched | `validate_scenarios.py --since` reports an Unclaimed Test, or the Task edits a test it did not write | L113-120 | ~90 |
| reviewers' piece | Spec Review and Change Review | L31-46, L103-109, L91-99 | ~430 |

### Problems

1. **The "shared list" is not shared in practice.** Five pointers, zero reads by the main agent. The rules arrived through copies.
2. **"If graphify is missing" has no test.** L128 gives the consequence and no command. `code-analysis.md` has a "Detection" section that checks `sg` and `rg` and omits graphify. The model invented a check (`importlib`) and got it wrong (mistake 1).
3. **Rules stated many times with different wording**: the mocking rule (three full copies), touch-claim-drop (five), failure modes (four), search before adding (seven), the graph cache (four). The table in the cross-file section lists them.
4. **Three lists of rule-file names** must agree: L13-16, tasks L61-63 and `prep_review.py` L48-58.
5. **L17 embeds a summary of the Decisions read rule**, a sixth place where that rule is paraphrased.
6. **Much of this file's enforcement rests on the Change Reviewer**, which refuses to run without a SonarQube MCP (CRa L13). On a harness without it, the Smell Baseline, the `Removed test:` Claims and the re-check of `Searched:` lines have no enforcer. The trial ran no Change Review.
7. **Harness dependencies**: graphify (L128), a property-testing library (L80).

---

## 5. `coding-principles.md` (642 words)

The main agent read this file once, at Design (turn 7). It did not re-read it at Execute, although impl L17 says to.

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L6` Title and when to read · 18w | A bias, not a checklist; read at Design and before implementing. | MA, BW | Design; Execute, before the first Task | none by itself | none | SKILL L131; impl L17 | followed at Design | KEEP | |
| `L7-L16` Before coding · 78w | State assumptions; ask on a purpose-level doubt; otherwise take the simplest reading and note it; disagree honestly. | MA, BW | Execute, before each Task | O7, O6, O3 | CR (CRa L54 judges "by the doubt rule in coding-principles.md"; CRa L69) | impl L17-21, L154-159 | followed: assumptions stated per Task; the model reported its own amend and plan change | KEEP | Dense, and the trial shows it works. |
| `L17-L27` Simplicity · 61w | Nothing beyond what was asked; no single-use abstraction; search before adding. | MA, BW | Design, before the first choice; Execute | O6, O4 | SR and CR Simplicity (SRa L76-82, CRa L77-83); val L134-136 | SKILL L41; CTX L79-81; impl L114-116, L161 | followed (19 lines of code, no new layer) | KEEP | |
| `L28-L36` Surgical changes · 51w | Touch only what the change needs; match the existing style; leave unrelated code alone. | MA, BW | Execute, during each Task | O9 | CR (scope creep, CRa L48); impl L309-310, L324-332 | val L137-139 | followed in intent; mistake 4 (a leaked edit, a deleted function) came from the harness's edit tool and the model caught it | SHRINK → 40w | L33 and L35 say the same thing. |
| `L37-L46` Test integrity · 168w | Never weaken, delete, skip or rewrite a Scenario-proving test to get green. | MA, BW | Execute, when a test fails | O5, O7 | the Verifier's sensor; CR. No script can see a weakened assertion | SKILL L31; impl L90-98, L106-110; standards L113-120 | followed ("no test weakened to pass") | SHRINK → 60w | Four "NEVER" lines (L40-43) are one rule and are also impl L92-94. L44 is a 74-word copy of standards L113-120. |
| `L47-L54` Goal-driven · 29w | Turn vague tasks into verifiable goals; every changed line traces to the request. | MA, BW | Execute | O9 (the last bullet only) | prose only | impl L59-67 | followed | SHRINK → 12w | Keep L51 and move it under Surgical changes. The other two bullets are what `tasks.md` already does. |
| `L55-L61` After each change · 18w | Ask whether a senior engineer would call this overcomplicated. | MA, BW | Execute, after each Task's gate | O6 | prose only | impl L161; val L140 | followed | KEEP | |
| `L62-L75` Writing voice · 219w | Seven style rules for specs, records, reports and commits. | MA, V | Trigger: writing a report or summary for the human | none of O1 to O9 (prose style) | none | SKILL L207-213; impl L479 | read at Design | MOVE | Style, in a file that is loaded for coding. Includes a rule for writing in Portuguese and one about the em dash. |

### Totals

- Now: 642 words.
- KEEP 175 · SHRINK 248 · MOVE 219.
- After: about 290 words in the main path; about 200 in a separate writing piece.

### Kernel

- State your assumptions. A doubt about the purpose, or about something hard to reverse: stop and ask. Any other doubt: take the simplest reading and note it in the commit body, or as a `SPEC_DEVIATION` when it departs from the spec.
- Disagree honestly. Say so when a simpler approach exists.
- Nothing beyond what was asked: no single-use abstraction, no unrequested configurability, no handling for impossible cases.
- Search for an existing equivalent before adding a function, class or module.
- Touch only what the Task needs. Match the existing style. Do not tidy neighbours. Mention unrelated dead code; do not delete it.
- Never weaken, delete, skip or rewrite a Scenario-proving test to get green. If the test looks wrong, stop and ask.
- Every changed line traces to the Task.
- After each change, ask whether a senior engineer would call it overcomplicated. If yes, simplify first.

### Load points

| Piece | First needed | Holds (today's lines) | Words |
| --- | --- | --- | ---: |
| Simplicity bullets | Design, before the first choice | L21-26, inline in the Design piece | ~60 |
| coding-principles | Execute, before the first Task (and in every batch worker's payload, sub L55) | L7-58 | ~290 |
| writing-voice | before a report or summary for the human | L62-74 | ~200 |

### Problems

1. **"Not a checklist" (L3) against val L130-140**, which turns the bullets into a pass/fail table.
2. **L33 and L35 are one rule twice.** L44 repeats standards L113-120.
3. **L51 is filed under the wrong heading** and speaks of the "user's request"; in this workflow a line traces to its Task and Scenario.
4. **Writing voice is unrelated to coding** and is restated in SKILL L207-213.
5. **"Senior engineer" (L57)** where the owner's standard is a staff engineer. A small point, but it is the file's one test of quality.
6. **impl L17 says to read this file and `standards.md` before implementing.** At Execute the model read neither.

---

## 6. `code-analysis.md` (420 words)

One link leads here (SKILL L217), and no step says when to read it. Nobody opened it in the trial.

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L13` Tool priority · 124w | Use graphify, then ast-grep, ripgrep, grep; search by concept and read before calling things equivalent. | MA | no step names a moment | O4 | none | standards L128-131 (the same commands); SKILL L194; SRa L100-111 | never read | DELETE (keep L12's sentence in the search step, ~20w) | A copy of standards section 4 plus a tool nothing else uses. |
| `L14-L28` Detection · 47w | A shell skeleton that tests for `sg` and `rg`. | MA | none | none as written | none | none | never read. Mistake 1 was a wrong detection of graphify | DELETE | It detects the two tools that do not matter and omits the one whose absence must stop the work. The branches hold only comments. |
| `L29-L69` Usage examples · 104w | ast-grep, ripgrep and grep patterns for JavaScript functions, imports and classes. | MA | none | none | none | none | never read | DELETE | Generic tool usage, for one language, in a skill that calls itself stack-agnostic. |
| `L70-L84` Search scope · 59w | Limit extensions, exclude vendored folders, cache results. | MA | none | none | none | none | never read | DELETE | Generic advice. |
| `L85-L95` Fallback notice · 52w | Without graphify, stop and tell the user; show a notice when ast-grep is missing. | MA | before any search-before-adding step | O4, O7 (do not pretend a search ran) | prose only. `prep_review.py` L140-143 prints the same stop for reviews | standards L128 | never read; **broken (mistake 1)**: the model did not stop | SCRIPT | The search command proposed under standards L124-141 prints this stop. Drop the ast-grep notice: `install.sh` installs graphify (L76-81) and not ast-grep. |
| `L96-L104` When to use · 34w | A list of generic uses. | MA | none | none | none | none | never read | DELETE | |

### Totals

- Now: 420 words. SCRIPT 52 · DELETE 368. After: 0 words; about 40 survive inside the search step.

### Kernel

- graphify finds candidates by names and structure, not by meaning. Search by concept words and synonyms, then read the code before calling two things equivalent.
- If `graphify` is not on PATH, stop and tell the user. Do not replace the search with `grep` and carry on.

### Load points

None. Both kernel lines belong in the search step (standards section 4 or its script).

### Problems

1. **The Detection section omits graphify**, the tool mistake 1 was about.
2. **ast-grep appears nowhere else** in the skills, agents or installer.
3. **`<skill-dir>` is used at L7 and not defined in this file.**
4. **"Display once per session" (L89)** asks for state the agent does not keep.
5. **No trigger**: SKILL L215-217 links the file without saying when to open it.

---

## 7. `context-limits.md` (121 words)

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L10` File size limits · 54w | `spec.md` up to 5,000 tokens, `design.md` 8,000, `tasks.md` 10,000. | MA | none named | O6 (weak: plan size) | none | none | never read | DELETE | The limits are broken by this repository's own plans: `tasks.md` files of 6,262, 7,353 and 12,867 words against a limit of about 6,000; `spec.md` files of 10,199 and 14,032 words against about 3,000. If the owner wants a cap, a WARN in the validators does it. |
| `L11-L32` Zones, monitoring footer, principles · 67w | Stay under 40k tokens; show a context footer above that. | MA | SKILL L147: "when >40k" | none | none | SKILL L145-147 | never read | DELETE | An agent cannot measure its context. The skill's own files break the target: by the end of Tasks one session has been told to read about 23,500 words of references (about 31k tokens) before any project file. |

### Totals

- Now: 121 words. DELETE 121. After: 0.

### Kernel

None.

### Load points

None. No step needs this file.

### Problems

1. **The file contradicts itself.** L9 sets 10,000 tokens as the maximum for `tasks.md`; the example footer at L23 shows "tasks.md: 11k (ok)".
2. **It assumes a 200k window** (L25, L30-31). The trial notes say a local model had 32k to 64k.
3. **Unmeasurable instruction**: nothing gives the agent its token count.

---

## 8. `memory.md` (716 words)

Already loaded on a trigger (SKILL L184-185: "pause work", "resume work"). Nobody opened it in the trial, and no pause happened.

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L12` What `STATE.md` holds · 104w | Only the Handoff; Decisions never go here; leave a legacy `## Decisions` alone. | MA | Trigger: the user says "pause work" or "resume work" | none of O1 to O9 (protects legacy data) | prose only | SKILL L79, L102; impl L491; dec section 3 | never read | MOVE (→ ~40w) | |
| `L13-L35` Handoff format · 128w | Eight fields of the pause snapshot. | MA | on pause | O7 (an honest account of unfinished work) | prose only | impl L490 | not exercised | MOVE (→ ~110w) | A template, needed only when the snapshot is written. |
| `L36-L49` File shape · 41w | The file is a title and `## Handoff`. | MA | on the first pause | none | prose only | none | not exercised | MOVE (→ ~20w) | |
| `L50-L59` Read and write triggers · 91w | A table of the two triggers. | MA | never | none | none | L5, L7, L62, L79 | not exercised | DELETE | Restates the lines around it. |
| `L60-L76` Section-scoped write and the pause steps · 131w | Replace only the body of `## Handoff`; never rewrite the file. | MA | on pause | none of O1 to O9 (data preservation) | prose only | L5; impl L484-493 (the full procedure again, 147 words) | not exercised | MOVE (→ ~30w) | One rule, said three times in this file and once more in impl. |
| `L77-L93` Resume · 221w | Treat the Handoff as a hypothesis; reconcile with git; unexplained changes mean stop and ask. | MA | on resume | O7 (evidence over narrative), O9 (finished work is not redone, unknown changes are not discarded), O1 | prose only | SKILL L116-121 | not exercised | MOVE (→ ~170w) | The one part of this file with outcome value. L79 and L81 are the same step. |

### Totals

- Now: 716 words. MOVE 625 · DELETE 91. After: 0 words in the main path; about 330 behind the two triggers.

### Kernel

- Pause: replace only the body of `## Handoff` in `.specs/STATE.md`. Never rewrite the whole file.
- Resume: the Handoff is a hypothesis. Check the branch, `git status`, the recent commits and the marks in `tasks.md` before you touch anything.
- A Task with a commit and a green gate is not redone. Partial work is kept and its gate re-run.
- Local changes you cannot explain: stop and ask.
- Propose the next step before writing code.

### Load points

| Piece | First needed | Holds (today's lines) | Words |
| --- | --- | --- | ---: |
| memory/pause | the user says "pause work", or the session must end mid-feature | L5, L21-32, L62 | ~150 |
| memory/resume | the user says "resume work" | L79-92 | ~180 |

### Problems

1. **The pause procedure exists twice**: here and in impl L484-493.
2. **L79 and L81 repeat each other** inside one numbered list.
3. **L75 ("commit or stash outstanding changes as appropriate") fits badly with the Handoff's own fields** "Uncommitted files" and "In-progress ... mid-write" (L27-30) and with Resume's "partial unverified work in the working tree → preserve it" (L89). A stash leaves nothing in the working tree and the Handoff has no field for it.
4. **Nothing says when a Handoff stops being current.** In the trial's clone, `STATE.md` still held the snapshot of a different, earlier feature, and the model read it at the start of the new one.

---

## 9. `lessons.md` (1,173 words)

Nobody opened this file in the trial. The model still used the script twice: `lessons.py list` at Specify (nothing came back) and `lessons.py add` after the Dispositions, guided by rev L40-43 and `lessons.py add --help`.

Evidence from this repository's own store (`.specs/lessons.json`, read without the script): 25 lessons from three features between 2026-11-14 and 2026-12-11; highest recurrence 1; 0 confirmed. The READ half has never returned a lesson here. Promotion needs two features to produce the same sentence after normalization, under the same signal (`lessons.py` `_key` L158-159), and that has not happened once in 25 tries. Candidates older than 45 days are dropped on the next `add` or `list` (`_auto_prune` L162-177); for the oldest ones that is 2026-12-29.

| Section | Says | Reader | When | Outcomes | Enforced by | Also stated in | Trial | Treatment | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `L1-L12` Purpose, split of work, grounding, scope · 202w | Lessons come only from verification signals and Dispositions; the script does the bookkeeping. | MA, V | Trigger: a lesson is about to be written | none shown so far | `lessons.py` `cmd_add` L261-273 refuses an unknown signal, a missing feature or source, or a text under 12 characters | SKILL L157; val L218; rev L40-43 | never read | MOVE (→ ~40w) | Mostly rationale ("hand-kept bookkeeping is exactly what rots"). |
| `L13-L26` Files, statuses, invocation · 132w | Two machine-owned files; only confirmed lessons are trusted. | MA, V | at the same trigger | none | the script | SKILL L25, L80-81 | never read | MOVE (→ ~40w) | |
| `L27-L54` WRITE: when · 258w | One lesson per grounded signal; a clean PASS writes nothing. | V (val step 10, L216-218); MA after Dispositions (rev L40-43) | Trigger: `validation.md` holds a FAIL, a surviving mutant, a spec-precision gap or a `SPEC_DEVIATION`; or a review's Dispositions were just recorded | O1, O5 in intent (learn from failures) | `cmd_add` checks the signal name against `SIGNALS` (L43-52, L261-263) | val L218; rev L40-43; SKILL L157 | MA wrote one lesson from rev L40-43 without this file | MOVE (→ ~90w) | The two signal tables repeat the script's `SIGNALS` and its `--help`. |
| `L55-L75` WRITE: how · 182w | Phrase one general, terse, canonical sentence; call `lessons.py add`. | V, MA | at the same trigger | as above | the script checks the arguments. It cannot check that the phrasing is canonical, which is what promotion depends on | rev L40-43 | followed in effect (the model read `--help`) | MOVE (→ ~120w) | The only part a writer needs: the command and the phrasing rules. |
| `L76-L79` Self-check · 53w | Say so in chat if there was a signal and no lesson. | V, MA | after distilling | O7 | prose only | val L218 | not exercised | MOVE (→ ~25w) | |
| `L80-L91` Demotion · 44w | Penalize a confirmed lesson that did not prevent a repeat. | MA | Trigger: a confirmed lesson was loaded and the same failure happened again | none: no confirmed lesson exists | `cmd_penalize` L322-338 | none | not exercised | MOVE | Cannot happen until something is confirmed. |
| `L92-L113` READ: load at Specify and Design · 136w | Loading confirmed lessons is mandatory at Specify and at every Design. | MA; reviewers through `prep_review.py` | Specify 1.1; Design 1.3 | none so far (nothing has ever been returned) | prose only for the author. For reviewers `prep_review.py` `reviewer_lessons` L170-175 loads them | SKILL L129; spec L49; design L30 | done at Specify; skipped at Design | MOVE (→ ~30w, or a script) | The reviewers get this from a script; the author gets three prose steps. |
| `L114-L119` Fallback without code execution · 78w | With no Python, keep `LESSONS.md` by hand. | MA | Trigger: the harness cannot run Python | none | none | none | not exercised | DELETE | It contradicts L18 ("never write it by hand") and the script, which regenerates `LESSONS.md` from `lessons.json` on every write (`_render` L188-242, header at L192), so hand-written entries are erased. A harness without Python cannot run any validator of this workflow either. |
| `L120-L125` Disable · 36w | Delete the two files and skip the steps. | the human | Trigger: the owner turns the layer off | none | none | none | not exercised | MOVE | A note for the maintainer, not for the agent. |
| `L126-L129` Known limitation · 52w | Near-duplicates never merge; a later version may fix it. | the human | never | none | none | L68-71 | not exercised | DELETE (from the prompt) | Roadmap text. It also explains the 0 of 25. |

### Totals

- Now: 1,173 words. MOVE 1,043 · DELETE 130. After: 0 words in the main path; about 350 behind the write trigger.
- The layer as a whole is a candidate for the owner's later "delete or redesign" decision: by the brief's test it contributes to no outcome today.

### Kernel

- Add a lesson only through `lessons.py add`, with a real source: a line of `validation.md` or a Finding ID.
- Write the general rule in one terse sentence, not the incident.
- A clean PASS records nothing.
- Load only `confirmed` lessons.

### Load points

| Piece | First needed | Holds (today's lines) | Words |
| --- | --- | --- | ---: |
| lessons/write | `validation.md` has a signal, or Dispositions were just recorded | L33-78 | ~300 |
| lessons/read | a phase starts | one command; better printed by a phase-start script | ~30 |
| maintainer notes | the owner changes the layer | L80-88, L120-128 | ~50 |

### Problems

1. **The layer has produced no guidance.** 25 written, 0 confirmed, 0 ever loaded as guidance, and pruning starts on 2026-12-29.
2. **Who writes after validation is contradictory.** L29 and val L216-218 make distilling the Verifier's last action, and SKILL L157 lists it as the Verifier's item (5). But val L195 says the Verifier "edits nothing else" than its report, and sub L106 says it writes nothing but the report. `lessons.py add` writes two files under `.specs/`.
3. **"Mandatory" (L94) against "skip silently"** (spec L49, design L30).
4. **The no-Python fallback (L116) creates data the script erases.**
5. **`list` is not read-only.** `cmd_list` (L341-344) prunes and saves. `prep_review.py` calls it after the pre-review commit (`prep_spec` L370 then L389) and after the clean-tree check of a Change Review (L411 then L495). From 2026-12-29 a review prep can leave `lessons.json` and `LESSONS.md` modified, and rev L114-116 would then report that "a reviewer touched more than its report".
6. **L110 leans on the 40k budget** of `context-limits.md`.
7. **L122 says to "skip the WRITE/READ steps"**, which four other files hard-wire (spec L49, design L30, val L216, rev L40).

---

## Cross-file observations

1. **In the trial, a pointer to another file was not followed; inline text and scripts were.** The main agent opened none of `standards.md` (told to by spec L62, L64, design L80, tasks L59, impl L17), `decisions.md` (design L21, tasks L51, impl L15), `tickets.md` (tasks L130, L133, L195, L197) or `lessons.md`. It did follow what sat in a file it was already reading (the `tasks.md` template, impl L71, impl L86) and it obeyed every script. Two consequences for the rewrite: put the two or three sentences a step needs into that step's piece, and where a "summary plus pointer" exists today, the summary is the instruction.

2. **Enforcement in my files, measured against the trial.** Every rule from these files that the trial broke is prose-only: the graph search (mistake 1; standards L128, design L80), the Task order (mistake 3; tasks L147, L151-153, L479-486), the core-mapping question and the phase stop (mistake 8; design L70, L232), the Status fields (mistake 12; design L146, tasks L223). The one failure a script caught in Tasks was a mismatch between two drawings of the same order, a problem the template creates.

3. **One phase-start script would replace four prose procedures.** `prep_review.py` already computes, for reviewers: the Repo Standard sources (`standard_sources` L162-167), the confirmed lessons (`reviewer_lessons` L170-175), graphify's presence and a fresh graph (`ensure_graphify` L138-150, `refresh_graph` L153-159), the feature's Grilling Records (`feature_records` L191-204) and the skill directory (L233). The author gets each of these as prose: the Decisions read rule (design L21, tasks L51, standards L17, spec L51-60, impl L15), lessons (design L30, spec L49), standards (standards L11-19, tasks L59-63), graphify (standards L128) and `<skill-dir>` (design L11, tasks L14, tickets L13, standards L5 each say "`<skill-dir>` below is the spec-driven skill directory" and none can say where it is). A `prep_phase.py <phase> <feature>` that prints one "Phase context" block would cover mistakes 1 and 13 and the skipped read rule.

4. **`design.md` is the only plan file without a validator.** The checks proposed in section 1 (the core cites a user Decision; every reuse row has a search; every linked Decision exists) would make it the third.

5. **The templates carry workflow text and unread fields into every feature.** The trial's `tasks.md` was 1,352 words for a 19-line Change, with 502 words in parts nothing reads. This repository's own `tasks.md` files are 6,262 to 12,867 words. Each copied section is then re-read at Execute by the model or its batch workers.

6. **Status fields with no writer and no reader**: design L146, tasks L223, and the spec's traceability Status (`validate_spec.py` L70 defines `STATUS_VALUES` and never uses it). They are stale in the trial and in five of this repository's six finished `design.md` and `tasks.md` files.

7. **Tips sections**: 543 words in three of my files (design L221-232, tasks L490-503, tickets L212-220). All but two bullets restate the text above them, and those two (design L229, L232) are rules that exist nowhere else in the file.

8. **Rules enforced "by the Change Reviewer" are unenforced where it cannot run.** `agents/change-reviewer.md` L13 stops without a SonarQube MCP. That leaves the Smell Baseline, `Removed test:` Claims, the re-check of `Searched:` lines, design fit, and silent departures from a user's Decision as prose-only on such a harness. The trial ran no Change Review.

9. **The reviewer's instruction on Task order is five words** ("Is the task breakdown sane?", SRa L57). Nothing asks it to run the closure check, which is why mistake 3 passed the review.

10. **Tickets are required at every scope by the script** (`REQUIRED_SECTIONS` L46) and serve the product team's view, which is none of the nine outcomes. For a one-Ticket feature the layer costs a `## Tickets` block, phase wrappers, four script rules and about 600 words of instruction in `tasks.md`, on top of `tickets.md`. Whether Small scope still needs it is the owner's call; the cost is stated here so the call is informed.

11. **Batching logistics are stated five times**: SKILL L151-155, impl L29-41, sub L5-84, tasks L159-164 and tasks L394-416. They matter only when a feature has more than about eight Tasks and the harness can start sub-agents.

12. **Rules with several full statements.** One home each would remove more than 1,500 words across the repository and end the wording drift.

| Rule | Full statements | Suggested single home |
| --- | --- | --- |
| Search before adding | standards L126-140; SKILL L35; spec L62; design L80; impl L71; coding-principles L26; code-analysis L7, L87 | a script, with one line at each of the three steps |
| What a test fakes | standards L68; impl L88; `tdd/mocking.md` L3-9 | `tdd/mocking.md`; a three-clause core in the tests piece |
| Touch it, claim it or drop it | standards L113-120; impl L95-96; SKILL L31; coding-principles L44; CTX L131-133 | one triggered piece, opened by the script's error |
| Failure modes follow the Grilling Record | standards L105-109; SRa L47; CRa L58; `finding-format.md` L78 | the reviewers' piece |
| Fix Ticket per round | tickets L64-87; impl L357-374; val L195-203; rev L94-104 | one triggered piece |
| Changing a Decision in place | fmt L117-133; design L130-135; rev L56-90 | fmt |
| Never weaken or skip a Scenario-proving test | SKILL L31; impl L92-94; coding-principles L40-43 | coding-principles |
| Never delete `graphify-out/` | SKILL L39, L100; standards L142; code-analysis L7 | SKILL rule 11, shortened |
| Ticket markup | tasks L138, L243-264; tickets L45-60 | the `tasks.md` template |
| Type annotations are never overengineering | design L98; SKILL L41; SRa L81; CRa L82 | SKILL rule 13 |
| Decisions read rule, paraphrased | design L21; tasks L51; standards L17; spec L51-60; impl L15; `tdd/SKILL.md` L19-26 | `decisions.md`, or the phase-start script |

13. **Tools and agents a harness may lack, named in these files**: graphify (standards L128), `fd` (through `decisions.md`), a skill-loading tool (design L32), the Context7 MCP and web search (design L43), sub-agents (tasks L159-164, L394-416), the `/spec-review` command and the reviewer agents (design L5, L80; tickets L105), `gh` and `glab` (tickets L194-195), the `setup-spec-driven` skill (tickets L112), a SonarQube MCP (through the Change Reviewer), ast-grep (code-analysis L8), Python (lessons L116). Only graphify and Python are load-bearing for the nine outcomes; mistake 2 shows that a missing one is improvised around, not reported.
