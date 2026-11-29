# Spec Review SR1 · prevent-overengineering

- **Reviewed**: commit `993c25b`
- **Inputs read**: spec.md, design.md, tasks.md, `.specs/decisions/prevent-overengineering.md` (D-prevent-overengineering.1 to .31), `.specs/decisions/grill-in-spec-driven.md` (D-grill-in-spec-driven.1 to .47; active, Binds project, Areas `skills/`, `agents/`, `CONTEXT.md`, `.specs/` overlap this plan), `.specs/decisions/summary.md`, legacy `docs/adr/0001-only-execution-approval-authorizes-building.md`, `docs/adr/0002-scenarios-not-tests-are-the-contract.md`, `docs/adr/0003-one-source-generated-harness-adapters.md`, `CONTEXT.md`. No `.specs/STATE.md`, no feature `context.md`, no per-context `docs/adr/` (fd probe found only the root one).
- **Outside sources**: none in the repository. The record's Context cites two sources outside the repo (the other session's pasted self-assessment, `~/Downloads/MBA-Arquitetura_de_software.pdf`); not read, not needed for any Finding below.
- **Evidence**: graph refreshed 2026-11-29 16:52 (1580 nodes) · `graph_queries.py symbols --match simplicity,overengineer,yagni,coupling,mock,inject,dimension,scope` re-run: only `spec_scope` (`scenarios_lib.py:88`), as the spec claims · `rg` over `skills/`, `agents/`, `README.md` for sweep, `N/A because`, Binds-test, mock-assertion and dimension wording · Sonar: not used (prose-only plan) · Structural checks: `validate_spec.py` and `validate_tasks.py` 0 errors, 0 warnings
- **Reviewer Lessons applied**: none

## Dimensions

| Dimension | Status | Findings |
| --- | --- | --- |
| Functional Correctness | not assessable (nothing built yet) | 0 |
| Practical Judgment | assessed | 2 |
| Thought Partnership | assessed | 3 |
| Verification | assessed | 1 |
| Engineering Craft | assessed | 1 |
| Truthful Reporting | assessed | 2 |
| Communication | assessed | 0 |
| Production Risk | assessed | 0 |

Notes on dimensions with no Finding:

- **Practical Judgment, Redundant Feature**: not redundant. `coding-principles.md` (Simplicity), `standards.md:40` (Speculative Generality) and `improve-codebase-architecture/SKILL.md:22` (YAGNI) exist, and the plan extends them rather than duplicating them. No rule today removes scope from a plan.
- **Truthful Reporting, line references**: every `file:line` in the spec's Existing Capabilities and in the record's Context checks out (`grilling/SKILL.md:6`, `specify.md:80`, `:117`, `:203-215`, `design.md:164-219`, `:252-254`, `mocking.md:16-35`, `standards.md:40`, `:76`, `spec-reviewer.md:48`). The record's own correction about `prep_review.py` (Q16, second attempt) is accurate: no script holds the dimension list.
- **Communication**: the record has a full Context, every question with its options, recommendation and answer (retries included), and every Decision has Choice, Reason, Trade-off, Binds and Decided by. The record is `active` and has its `summary.md` row.
- **Production Risk**: prose-only change, rolled back with git; Execute does not touch the user's installed harness (D-prevent-overengineering.31). I found no concrete failure case.

## Previous run

First run.

## Findings

### SR1-F1 · The plan contradicts D-grill-in-spec-driven.29 and .14 but never rewrites them
- **Dimension**: Practical Judgment · **Severity**: Major · **Confidence**: high
- **Where**: `.specs/decisions/grill-in-spec-driven.md` D-grill-in-spec-driven.29 and D-grill-in-spec-driven.14; `.specs/decisions/prevent-overengineering.md` D-prevent-overengineering.5 and `## Related`; spec `## Standards`; Spec `SPC-02`, `SPC-03`; tasks T3, T4
- **Problem**: D-prevent-overengineering.5 replaces the sweep with a private check that leaves no trace. The active project Decision D-grill-in-spec-driven.29 says the opposite, and nothing in the plan rewrites it. D-grill-in-spec-driven.14 also lists "the dimensions sweep as closing branches" as one of `specify.md`'s steps. After this feature ships, any future Specify that follows the read rule gets both Decisions as Repo Standards, and they contradict each other.
- **Evidence**:
  - `grill-in-spec-driven.md:412` (D-grill-in-spec-driven.29): "the implicit-requirement dimensions sweep becomes the grill's closing branches, tiered by scope as before ... Each dimension resolves to a criterion or an `N/A because ...` line in the spec."
  - `grill-in-spec-driven.md:317` (D-grill-in-spec-driven.14): "`specify.md` ... adds only spec-specific steps: capability search, Standards, the dimensions sweep as closing branches, criteria and Scenarios, and the gate."
  - `prevent-overengineering.md:178` (D-prevent-overengineering.5): "a skipped dimension leaves no trace. The spec has no sweep table and no `N/A` rows".
  - `prevent-overengineering.md:360` (Related) says only that grill-in-spec-driven's "grill-inside-Specify and one-question-per-turn Decisions stand". It does not name .29 or .14. The spec's `## Standards` (spec.md:34) says the change "narrows what the grill asks and keeps the rest".
  - D-grill-in-spec-driven.15 (`grill-in-spec-driven.md:323`) and `design.md:115` require a changed Decision in another record to be rewritten in that record, with a `Changed` line. No Task in `tasks.md` edits `.specs/decisions/grill-in-spec-driven.md`.
- **Failure scenario**: next month a Large feature runs Specify. The read rule (`decisions.md:46-57`) opens `grill-in-spec-driven.md` and treats D-grill-in-spec-driven.29 as a Repo Standard: every dimension must end as a criterion or an `N/A` line. The new `specify.md` says to leave no trace. The agent either brings back the nine-row form this feature removes, or has to stop and raise a Decision conflict on every feature.
- **Recommendation**: add one step to T4, or a small Task in K2, that rewrites D-grill-in-spec-driven.29 in place to point at the private risk check and rewrites the sweep clause of D-grill-in-spec-driven.14. Each gets a `Changed: 2026-11-29 by prevent-overengineering (Specify Q4)` line. Then list both IDs under this record's Related, and correct the spec's Standards line. Nothing new is built: this is the rewrite the existing rules already require.
- **Would change my mind**: a rule saying that a later record's Decision silently supersedes an earlier record's Decision on the same subject, without a `Changed` line.
- **Disposition**: accept
- **Grill notes**: evidence confirmed at `grill-in-spec-driven.md:317,412`. A new Task in K2 rewrites D-grill-in-spec-driven.29 and the sweep clause of D-grill-in-spec-driven.14 in place with `Changed` lines; this record's Related and the spec's Standards line name both. D-grill-in-spec-driven.10 is handled under SR1-F2.

### SR1-F2 · D-prevent-overengineering.23 replaces the Binds test in one file and would hide project rules from future features
- **Dimension**: Practical Judgment · **Severity**: Major · **Confidence**: high
- **Where**: `.specs/decisions/prevent-overengineering.md` D-prevent-overengineering.23 (Decided by: agent, default B at Q16); `.specs/decisions/grill-in-spec-driven.md` D-grill-in-spec-driven.10; Spec `GRL-04`, Scenario `GRL-04.S1`; task T1
- **Problem**: GRL-04 makes `feature` the default, and allows `project` only "when a named future feature has to follow the decision". The active D-grill-in-spec-driven.10 and the canonical test in `decisions.md` section 5 say a Decision binds the project when *a* future feature must follow it. `decisions.md` adds "There is no other test". The plan changes only `grilling/SKILL.md`. Every other statement of the test stays as it is, and so does D-grill-in-spec-driven.10. `specify.md:77` and `design.md:63` tell the agent to use the `decisions.md` section 5 test. The two tests disagree exactly on project-wide conventions, because those almost never have a named future feature.
- **Evidence**:
  - `decisions.md:127`: "`project`: a future feature has to follow this Decision or knowingly change it. Examples: "money is stored as integer cents", "exports are always downloaded, never emailed"." Neither example names a future feature, so under GRL-04 both would be `feature`.
  - `decisions.md:130`: "There is no other test". `GRILLING-RECORD-FORMAT.md:98` and `design.md:108` restate the same test. No Task edits any of these files.
  - `decisions.md:48-53`: a record with Binds `feature` is opened only by its own feature: "is not yours to read, even when its Areas overlap your paths".
  - This plan's own record marks 28 Decisions `project` and names a future feature for none of them (`prevent-overengineering.md:157-333`). Under its own D-prevent-overengineering.23, almost all of them would be `feature`.
  - D-prevent-overengineering.23 is `Decided by: agent`. The user accepted it as one of eleven bundled defaults with a single "Yes" (Session path, shared-understanding check, second attempt).
- **Failure scenario**: a grill decides "amounts are stored as integer cents". No future feature is named, so GRL-04 records it as `Binds: feature`. Later, `invoice-pdf` runs the read rule, skips that record because it is another feature's, stores a float, and no reviewer surfaces the conflict.
- **Recommendation**: the removal option first: drop D-prevent-overengineering.23 and GRL-04, and keep the existing Binds test. The failure that motivated it (one-off research-script choices marked `project`) was a misapplication of the existing test, not a gap in it. The other option is to put the change to the user as one question. If they keep it, rewrite D-grill-in-spec-driven.10 with a `Changed` line and change `decisions.md` section 5, `GRILLING-RECORD-FORMAT.md:98` and `design.md:108` in the same Ticket, so that only one test exists.
- **Would change my mind**: a reading of "named future feature" that, in the plan's own text, still makes "money is stored as integer cents" bind the project.
- **Disposition**: accept
- **Grill notes**: evidence confirmed at `decisions.md:123-132` and `grill-in-spec-driven.md:290`. The user chose the removal: D-prevent-overengineering.23 is rewritten to say it no longer applies, GRL-04 and GRL-04.S1 leave the spec, T1 no longer touches the Binds wording, and the existing Binds test stays the only one.

### SR1-F3 · The spec drops the narrowing of "Challenge vagueness" and leaves specify.md's ask-everything rules in place
- **Dimension**: Truthful Reporting · **Severity**: Major · **Confidence**: high
- **Where**: `.specs/decisions/prevent-overengineering.md` Session path Q5 (option (a): "'Challenge vagueness' is narrowed to vagueness that changes the result") and Q7, D-prevent-overengineering.6, D-prevent-overengineering.7; Spec `GRL-02`, `SPC-02`; design.md component `skills/spec-driven/references/specify.md`; task T4
- **Problem**: D-prevent-overengineering.6 says "'Challenge vagueness' applies only to vagueness that bears on one of the three kinds". No criterion carries that rule. The design's list of what `specify.md` will say does not mention it, and T4 does not touch it. `specify.md` also keeps its own instructions to walk the whole tree. Specify loads `grilling` and then runs these lines on top of it, so the grill that caused the problem would keep its exhaustive rules. D-prevent-overengineering.7 says "`specify.md` states no override of its own", and D-grill-in-spec-driven.14 makes `grilling` "the one source of grill rules". Yet the plan leaves an override in place.
- **Evidence**:
  - `specify.md:80`: "**Challenge vagueness.** Never accept fuzzy answers."
  - `specify.md:83-87`: "Walk the decision tree until you can write every acceptance criterion without guessing: ... every piece of user-visible behavior that could reasonably go more than one way", followed by the branch-hunting table at `:89-96`.
  - `grilling/SKILL.md` contains no "Challenge vagueness" text (whole file read), so GRL-02 cannot carry the narrowing either.
  - Every Scenario still passes with these lines untouched. GRL-02.S1 inspects only `skills/grilling/SKILL.md`, and SPC-02.S1 to SPC-06.S1 inspect other parts of `specify.md`.
- **Failure scenario**: a user asks for a fast prototype script. Specify loads the new `grilling`, then reads `specify.md:83-87` and asks about every output format and empty state the script could have. Those are the menial branches D-prevent-overengineering.6 settles as one-line defaults.
- **Recommendation**: the removal option: in T4, delete `specify.md:80` and replace `:83-97` with one line that points to the `grilling` three kinds of question. Keep the SEE/CALL/RUN table only as a hint for where purpose-bearing branches hide, if at all. Add a Then step to SPC-02.S1 (or a new Scenario) so the Verifier checks that `specify.md` no longer says "Never accept fuzzy answers" or "every piece of user-visible behavior".
- **Would change my mind**: text elsewhere in the plan, or in a Task's Done-when, that edits `specify.md:80-97`.
- **Disposition**: accept
- **Grill notes**: an audit of `specify.md` against `grilling/SKILL.md` found nine divergences: restated interview rules (lines 74-81, 100-103), "Never accept fuzzy answers" (80), the walk-every-branch rule and branch table (83-96), the ban on library and structure questions (98), the first-message order (65-70), the foreign-plan failure-behavior line (130), the failure-mode Scenario duty (199, see SR1-F4), the edge-case and escape Tips (481, 483), and the closure gate's resolve-with-the-user rule (209). The user wants Specify to use `grilling` as its core, with the same core rules; `grilling` may leave out coding-specific steps because it also serves non-coding sessions, and `specify.md` adds only spec-specific steps. The user also reports that agents forget the `domain-modeling` rules and `CONTEXT.md` during grills; that is grilled next.

### SR1-F4 · The duty to add a failure-mode Scenario wherever a dimension "applies" survives in five files
- **Dimension**: Verification · **Severity**: Major · **Confidence**: high
- **Where**: `.specs/decisions/prevent-overengineering.md` D-prevent-overengineering.5, D-prevent-overengineering.11; Spec `SPC-02`, `REV-03`, `REV-06`; tasks T4, T6, T8, T9, T10, T11
- **Problem**: D-prevent-overengineering.5 makes a dimension a requirement only when the user answers "handle it", and "accept the risk" becomes a Decision. Five rules the plan never edits still require a failure-mode Scenario wherever a dimension "applies", and a sixth makes its absence a Major. The plan edits other lines of each of these files: T4 `specify.md`, T6/T8 `standards.md`, T9 `finding-format.md`, T10/T11 the reviewer agents. None of them lists these lines. This is the additive loop the feature exists to stop.
- **Evidence**:
  - `specify.md:199`: "Where an implicit-requirement dimension applies (partial failure, rollback, retries, concurrency, external-dependency failure), at least one Scenario covers the failure mode."
  - `standards.md:86`: "Where the Spec's implicit-requirement dimensions apply ..., at least one Scenario covers the failure mode."
  - `agents/spec-reviewer.md:46`: "Missing failure-mode Scenarios where the implicit-requirement dimensions apply". REV-06 changes only line 63 (Production Risk).
  - `agents/change-reviewer.md:55`: "Check that failure-mode Scenarios exist where the code has failure modes."
  - `finding-format.md:60`: "**Major**: ... a missing failure-mode test".
  - The Medium template still seeds failure criteria into every spec: `specify.md:362` "IF [invalid input / failure] THEN the system SHALL [graceful handling]" inside P1, `:425` the same under Edge Cases, and `:481` "Edge cases matter - What breaks? What's empty? What's huge?".
  - SPC-02 does not carry D-prevent-overengineering.5's "'accept the risk' becomes a Decision", so nothing on disk marks a dimension as consciously declined.
- **Failure scenario**: a research script calls a rate-limited API. The risk check asks about it, and the user answers "accept the risk". External-dependency failure still "applies", so the Spec Reviewer raises "missing failure-mode Scenario" as Major under `spec-reviewer.md:46` and `finding-format.md:60`. Specify then adds a retry criterion with Scenarios. The plan grows exactly as it did in the other session.
- **Recommendation**: the removal option: delete `specify.md:199`, the last sentence of `standards.md:86` and `spec-reviewer.md:46`, and change the Major rubric entry to "a missing test for a failure mode the Spec handles". Alternatively, reword all of them to "where the risk check's answer was 'handle it'". Add "'accept the risk' becomes a Decision" to SPC-02. Drop the P1 failure criterion and the "Edge cases matter" tip from the Medium template, which is in T4's file anyway. Add Then steps to SPC-02.S1 and REV-06.S1 so the Verifier checks that these lines are gone.
- **Would change my mind**: a rule in the plan saying that a dimension answered "accept the risk" does not "apply" for these checks.
- **Disposition**: accept
- **Grill notes**: evidence confirmed (`standards.md:86` and the other four lines). The user rejected deleting the checks: the five failure-mode rules stay, but each first checks the Grilling Records. A risk the grill decided to accept is not raised; a risk the grill decided to handle needs its Scenario; an applicable risk the records never addressed is flagged as a question for the user to grill, not as a missing Scenario to add. The Major rubric entry and the template's failure placeholder follow the same rule; SPC-02 carries "accept the risk becomes a Decision". → D-prevent-overengineering.34

### SR1-F5 · SPC-04 puts the scope question first and GRL-01 puts the purpose first
- **Dimension**: Thought Partnership · **Severity**: Minor · **Confidence**: high
- **Where**: Spec `SPC-04` ("WHEN Specify starts THEN the agent SHALL propose a scope with one line of reasoning tied to the purpose"); Spec `GRL-01` ("before any other question"); design.md component `specify.md` ("the scope question in 'Your first message'"); `specify.md:65-70`
- **Problem**: GRL-01 forbids any question until the purpose is clear. SPC-04 and the design put the scope proposal in the first message, and it has to be "tied to the purpose", which may not be known yet. `specify.md:69` already gives the first message's one question to a Redundant Feature when one exists, and `grilling` allows one question per turn. The plan does not say which of the three comes first.
- **Evidence**: `specify.md:67-70` (first-message rules); `grilling/SKILL.md:16` ("Every turn of yours contains exactly one question"); D-prevent-overengineering.8 ("no other question is asked until it is clear"); D-prevent-overengineering.19 (Session path Q15) does not set an order.
- **Failure scenario**: a user writes "add an export". The purpose is unclear, so the agent must either ask the scope before the purpose, breaking GRL-01, or delay the scope, breaking SPC-04's "WHEN Specify starts".
- **Recommendation**: reword SPC-04's trigger to "WHEN the purpose is clear" and say in `specify.md` that the order is: Redundant Feature question, then purpose, then scope. This is a change of wording, not of content.
- **Would change my mind**: a line in the plan that already orders these three questions.
- **Disposition**: accept
- **Grill notes**: the user chose a different order from the recommendation: Redundant Feature question (when one exists), then the purpose, then the domain questions, and the scope is proposed as the last question before the shared-understanding check. SPC-04's trigger and `specify.md`'s first-message rules change accordingly. D-prevent-overengineering.19 rewritten.

### SR1-F6 · "Core" has no meaning where no design names one, yet two checks depend on it
- **Dimension**: Thought Partnership · **Severity**: Minor · **Confidence**: medium
- **Where**: Spec `DES-08` (Data Clumps and Primitive Obsession "judged only in the core"), `REV-02` and design.md `agents/spec-reviewer.md` ("periphery with core-level structure"); `.specs/decisions/prevent-overengineering.md` D-prevent-overengineering.15, D-prevent-overengineering.27
- **Problem**: the core is named only in Design (DES-02). Small scope skips Design (`design.md:5`), and a `--no-spec` Change Review has no Spec at all (`agents/change-reviewer.md:31`). For those Changes, "only in the core" reads two ways: the smells are never raised (there is no core), or they are always raised (nothing is marked periphery). Execute, the Verifier and the Change Reviewer all read `standards.md`.
- **Evidence**: `design.md:5` ("A Small feature skips Design when the change holds no architectural choice"); `change-reviewer.md:31`; DES-08.S1 says only "each says it is judged only in the core".
- **Failure scenario**: a Small bug fix passes a `(lat, lon, alt)` triple through four functions. One Change Reviewer skips Data Clumps because no core exists, and another raises it. The same code gets different Findings.
- **Recommendation**: add one sentence to `standards.md`, in T6, saying what holds when no `design.md` names a core. Either "the smells are not raised", which is the simpler reading and consistent with D-prevent-overengineering.27's reason, or "the whole Change counts as core". Ask the user which one.
- **Would change my mind**: a rule in the plan that names the core for Changes without a design.
- **Disposition**: accept
- **Grill notes**: with the domain-driven grill (D-prevent-overengineering.33) the core is the core domain, so the grill names it in the glossary's terms for every spec, Small included, and records it in the Problem Statement; Design maps it to modules. When no spec names a core (a `--no-spec` Change Review), Data Clumps and Primitive Obsession are not raised. D-prevent-overengineering.15, .24 and .27 rewritten.

### SR1-F7 · GRL-03's "not needs" list reads two ways when the user says the words
- **Dimension**: Thought Partnership · **Severity**: Minor · **Confidence**: medium
- **Where**: `.specs/decisions/prevent-overengineering.md` D-prevent-overengineering.22 (Decided by: agent, default A at Q16), D-prevent-overengineering.2; Spec `GRL-03`, Scenario `GRL-03.S1`; `CONTEXT.md` "Need"
- **Problem**: D-prevent-overengineering.2 (user-decided) says a need is "something the user stated". GRL-03 says "more robust", "best practice" and the rest "are not needs", with no condition. When the user states "this job must be robust, it runs unattended every night", the two rules disagree. The glossary also differs from GRL-03: `CONTEXT.md` lists four non-needs, while GRL-03 and D-prevent-overengineering.22 list five and add "reusable later".
- **Evidence**: GRL-03 text in spec.md:135; D-prevent-overengineering.2 at `prevent-overengineering.md:160`; `CONTEXT.md` Need entry: ""More rigorous", "more robust", "best practice" and "future-proof" are not needs."
- **Failure scenario**: the user asks for a nightly ingestion job that "must be robust". The agent cites GRL-03 and recommends the option without retry, against D-prevent-overengineering.2.
- **Recommendation**: reword GRL-03 to say that these words are not needs *as the agent's justification*, and that when the user uses them, the agent asks for the concrete case they mean. Make the `CONTEXT.md` Need entry match the final list.
- **Would change my mind**: the user confirming that the words are never a need, even when they state them.
- **Disposition**: accept
- **Grill notes**: the words are not a justification the agent may use for an option; when the user uses them, the agent asks for the concrete case they mean, and the answer is the need. The `CONTEXT.md` Need entry lists the same five words. D-prevent-overengineering.22 rewritten.

### SR1-F8 · implement.md still allows asserting what a double received, against D-prevent-overengineering.18
- **Dimension**: Engineering Craft · **Severity**: Minor · **Confidence**: high
- **Where**: `.specs/decisions/prevent-overengineering.md` D-prevent-overengineering.18; Spec `TST-03`; design.md "Who reads what after the change" (Execute row); `skills/spec-driven/references/implement.md:185`
- **Problem**: TST-03 puts the outcome rule in `mocking.md` and `standards.md`. Execute also runs the adequacy checks in `implement.md`, which it must read completely before Execute (`SKILL.md:52`). One of those checks says call assertions on doubles may be needed. The design's "who reads what" table omits `implement.md` for Execute, so no Task edits it.
- **Evidence**: `implement.md:185`: "Asserting a method was called (spy/mock) != asserting the resulting state. Both may be needed; neither substitutes for the other." `SKILL.md:52`: "read [implement.md] completely".
- **Failure scenario**: an author following `implement.md` Check B keeps `assert sleeps == [1, 2]` beside the outcome assertion, which is the example D-prevent-overengineering.18 was written to ban (Session path Q14).
- **Recommendation**: in T8, change "Both may be needed" to "Assert the resulting state; assert a call only when the outcome is a message sent outside the system", and add `implement.md` to the design's Execute row.
- **Would change my mind**: evidence that Execute does not apply `implement.md` Check B.
- **Disposition**: accept
- **Grill notes**: confirmed at `implement.md:185`. The user restated the principle: tests check behaviour through real code, not implementation; coverage is wanted but must come from real tests; no config-only assertions and no tests that only call a mock. A new Task in K4 puts the principle into `implement.md`, and the design's Execute row adds `implement.md`. The user added that a test that breaks and does not follow these rules is removed. D-prevent-overengineering.18 rewritten; D-prevent-overengineering.35 added.

### SR1-F9 · The unconfirmed Assumption to run render-adapters.js contradicts D-prevent-overengineering.31
- **Dimension**: Truthful Reporting · **Severity**: Minor · **Confidence**: high
- **Where**: spec.md `## Decisions & Assumptions`, Assumptions table row "Harness adapters for `agents/*.md` are regenerated from the source files" (Confirmed? n); `.specs/decisions/prevent-overengineering.md` D-prevent-overengineering.31; design.md `## Allocation`
- **Problem**: the Assumption tells Execute to "run `render-adapters.js` after editing the agents". The script writes only into the user's harness directories, not into the repository. D-prevent-overengineering.31 and the design's Allocation say Execute does not do that. No Task runs it, so the row is a stale instruction that contradicts a recorded Decision.
- **Evidence**: `render-adapters.js:8-10` ("agents/<name>.md -> <claude-dir>/agents/<name>.md ... -> <opencode-dir>/agents/<name>.md"), `:45-46` and `:55-59` (writes under `claudeDir`); `install.sh:73` is the only caller; ADR 0003 Consequences: "Edit the repo source and re-run `install.sh`".
- **Failure scenario**: an executor follows the Assumption, runs `node render-adapters.js . ~/.claude ~/.config/opencode`, and overwrites the user's installed agents mid-feature, which is what D-prevent-overengineering.31 forbids.
- **Recommendation**: delete the Assumption row. D-prevent-overengineering.31 already settles the question, and the Assumptions table may read `none`.
- **Would change my mind**: a mode of `render-adapters.js` that writes only inside the repository.
- **Disposition**: accept
- **Grill notes**: `render-adapters.js` writes only into the harness directories; the Assumption row is deleted and the Assumptions table reads `none`.
