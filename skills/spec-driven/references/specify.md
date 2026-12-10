# Specify

**Goal**: Capture WHAT to build with testable, traceable requirements.

Specify is the grill. The agent interviews the user one question per turn until both share the same understanding of the feature, writes the whole interview into a **Grilling Record** as it goes, and only then writes `spec.md`. There is no pace menu and no separate discussion step, and Specify never writes a per-feature `context.md`: every answer ends up as an acceptance criterion or as a row of the spec's `## Decisions & Assumptions` section.

Two sibling skills own the rules Specify runs on, so they are stated once:

- **`grilling`** owns the interview: the glossary and the purpose first, the domain questions, what is asked and what is settled as a default, the simplest recommendation, ideas for improvement, one question per turn, the "you decide" and "decide the rest" escapes and the shared-understanding check.
- **`domain-modeling`** owns what is written: the glossary (`CONTEXT.md`), the Grilling Record and `.specs/decisions/summary.md`.

This file does not restate or extend those rules. It adds only what is specific to a spec: what happens before the first question, the order of the grill, the private risk check, the scope, what the grill must settle, and how its answers become `spec.md`.

`<skill-dir>` below is the `spec-driven` skill directory.

## Implicit-Requirement Dimensions

The canonical checklist for risks that are easy to miss. It is the private risk check of step 2, not a form: no dimension becomes a question or a row by itself. It is defined here, not duplicated.

| Dimension | What to cover |
| --------- | ------------- |
| Input validation & bounds | Limits, formats, sanitization |
| Failure / partial-failure states | Timeouts, partial saves, rollbacks |
| Idempotency / retry / duplicate handling | Safe retries, dedup keys |
| Auth boundaries & rate limits | Who can call what, throttle rules |
| Concurrency / ordering | Race conditions, ordering guarantees |
| Data lifecycle / expiry | TTL, archival, deletion |
| Observability | Logging, metrics, tracing hooks |
| External-dependency failure | Circuit breakers, fallbacks |
| State-transition integrity | Valid transitions, guards |

## Requirement-Set Checks

Two checks read the acceptance criteria together, as a set, because every criterion can be sound alone while the set is not. They are defined here once: the Requirement Closure Gate (step 4) runs them, and the Spec Reviewer runs the same two under Verification.

1. **Two criteria that conflict.** For some input or state, two criteria cannot both hold. For example, one says an expired card is declined and another says every payment under 5.00 is approved, and an expired card pays 3.00. Raise it by naming both criterion IDs and the case in which they collide. It is resolved by changing or removing a criterion.
2. **Surprising behavior.** Read together, the criteria allow or forbid a behavior the user would find surprising. For example, the criteria let a refund be larger than the payment it refunds, because none bounds it. Raise it only as a question that names the concrete case: the input or state, and what the criteria make the system do or refuse. The user decides whether it becomes a criterion; it is never added as one by default.

A criterion that reads two ways belongs to the gate's first check, and a risk no criterion covers belongs to the private risk check of step 2, so neither is part of this list.

---

## Process

### 1. Before the first question

Do all of this before you ask the user anything. It is reading, not planning: none of it needs the user, except the one stop in 1.2.

**1.1 Load confirmed lessons.** Run `python3 <skill-dir>/scripts/lessons.py list --status confirmed` (optionally `--scope [area]` or `--query [term]` for the area this feature touches) and apply what comes back as guidance, so past verification failures shape this spec instead of repeating. Load only `confirmed` - never `candidate` or `quarantined`. If no store exists yet or no code tool is available, skip silently. See [lessons.md](lessons.md).

**1.2 Find the Decisions and plans that already apply.** Follow [decisions.md](decisions.md) from top to bottom:

- **Check `fd` first.** If `fd` is not on PATH, your first message asks the user to install `fd` and says why. Ask no planning question and do none of the steps below until `fd` is available.
- **Run discovery**: the two `fd` listings. Note every piece of planning or decision material from other flows that bears on this feature (another tool's spec folder, RFCs, PRDs, design documents), including gitignored ones.
- **Read `.specs/decisions/summary.md`** and open the `active` Grilling Records that bind the project in the area this feature touches, or that name this feature. Skip `draft` records, except this feature's own (1.6).
- **If the index is broken** (a row names a missing file or cannot be parsed, or an `active` record has no row), warn the user, name each problem (for example "`summary.md` names `gone.md`, which does not exist; `billing-rules.md` is active but has no row"), and decide which records to open from each record's header instead. A record whose header is `active`, binds the project and covers your area is opened even though it has no row.
- **Check the legacy decision sources** that exist: root and per-context `docs/adr/`, `.specs/STATE.md` `## Decisions`, and this feature's `context.md` when it has one.
- **Read the glossary**: `CONTEXT.md`, or the `CONTEXT.md` files `CONTEXT-MAP.md` points to for this area, as `grilling` requires before the first question. The spec uses its terms too.

Everything this step finds is given. Do not ask the user to decide again what an active Decision already decides; if the feature has to contradict one, that conflict is a question for the grill, named by Decision ID.

**1.3 Search for existing capabilities (Knowledge Verification Chain Step 1).** Search the codebase for what already exists in this feature's area, following [standards.md](standards.md) section 4 (graphify, `graph_queries.py symbols` with concept words and synonyms, then `rg`). The most expensive planning mistake is a **Redundant Feature**: a capability the codebase already provides. Use what you find to ground your questions, not to constrain the spec to the current implementation. Keep the queries and findings: they go into the spec's `## Existing Capabilities` section.

**1.4 Discover Repo Standards** per [standards.md](standards.md) section 1. Active project-binding Decisions found in 1.2 are Repo Standards too. The sources and the rules that touch this feature go into the spec's `## Standards` section.

**1.5 Load the two sibling skills.** Load `grilling` and `domain-modeling` by name with your harness's skill tool (the Skill tool in Claude Code, the `skill` tool in opencode). If the harness offers no tool to load a skill by name, or the load fails, read the same text from the skills directory that contains spec-driven: `<skill-dir>/../grilling/SKILL.md` and `<skill-dir>/../domain-modeling/SKILL.md`, plus `<skill-dir>/../domain-modeling/GRILLING-RECORD-FORMAT.md`. Either way, you have read the grilling rules and the record format before your first question. If neither route works, stop and tell the user the two skills must be installed beside spec-driven.

**1.6 Look for a record to continue.** A feature has one Grilling Record, and Specify never starts a second one for the same work. List `.specs/decisions/` and check, in this order:

- **A `draft` record for this feature** (header `Status: draft`, `Specs` naming the feature): an earlier session was interrupted. Resume it: read its Session path, take every answer there as given, and do not ask any of those questions again. Your first question is the next unanswered branch. Do not create another record.
- **A non-feature record this feature grows out of** (a record with `Specs: none`, typically written by `/grill-with-docs`, that the user names or that plainly covers this request): continue that record instead of starting a new one. See "Continuing a non-feature record" below.
- **Neither**: the record is created at the first answer (step 2).

**Your first message.** What you found decides how you open:

1. If `fd` is missing, the message asks the user to install `fd` and contains nothing else.
2. Otherwise, when discovery found outside material that bears on the feature, start by naming it, by path (for example "I found `.kiro/specs/payments/` and `docs/rfcs/0007-ledger.md`, which both cover payments"), together with any broken-index warning. This comes before the first question.
3. If the search in 1.3 found a Redundant Feature, name the existing capability by its file path (for example "`src/export/csv.py` already exports orders to CSV") and make the one question of this message: what does the user need beyond it? No other question is asked until that one is answered.
4. Otherwise the message ends with the first grill question, or with the next unanswered branch when you are resuming a draft.

### 2. Grill until shared understanding

Run the interview by the `grilling` rules. They are not restated here. The grill is the same for every feature, because the scope is set only at its end. Two spec-specific points apply to the `grilling` rules:

- When a recommendation states what the answer binds, use the Binds test in [decisions.md](decisions.md) section 5.
- The facts you look up instead of asking include the Decisions from step 1.2, and you find them through the Knowledge Verification Chain.

**The order of the grill.**

1. **The Redundant Feature question**, when step 1.3 found one (see "Your first message").
2. **The purpose**, made clear as `grilling` says.
3. **The domain and the other questions**, the private risk check included (below).
4. **The scope**, as the last question before the shared-understanding check. Propose Small, Medium, Large or Complex with one line of reasoning tied to the purpose and the domain model; the user confirms or corrects it. After that, never raise or lower the scope without asking ([SKILL.md](../SKILL.md), Auto-Sizing).

**What the grill has to settle.** Ask until you can write every acceptance criterion without guessing:

- the purpose, and the core: the part of the feature that answers the purpose, named in the glossary's terms. Both go into the spec's Problem Statement;
- what is in scope and what is explicitly out;
- the behavior that bears on the purpose or is hard to reverse. Any other behavior branch is a menial default, as `grilling` says.

**What to build here, how to build in Design.** Raise only the ideas for improvement that change what is built: dropping a requirement that does not serve the purpose, a cheaper source or approach to the same result, or an existing capability that already does the job. Do not raise design patterns, libraries or code structure: they are how it is built, and Design raises them with the same `grilling` core. How to build waits for the domain and the behavior, because choosing it before they are settled is guessing.

**After "decide the rest".** Write nothing to `spec.md` until the user replies to the list of defaults. The scope question and the shared-understanding check still follow.

**Write the Grilling Record as you go**, by the rules `domain-modeling` and its `GRILLING-RECORD-FORMAT.md` set: when the record is created, what each answer appends, and what a finished record holds. They are not restated here. The record is what survives a compaction, a crash or a pause, so it is never written from memory at the end. Two points are specific to a spec:

- The record's `Specs` header names the feature, and its slug is normally the feature's name.
- Its Context holds what step 1 found, and cites every plan, RFC or document from another flow that shaped a question or an answer.

**Keep the feature's boundary fixed.** The grill clarifies the feature the user asked for; it does not add capabilities. When the user or you raise an idea that belongs to another feature, say so, note it as a deferred idea, and return to the current branch. Deferred ideas become rows of the spec's Out of Scope table with reason `deferred`. Products or behaviors the user points at ("I want it like X") go into the spec's optional `## References` section.

**The private risk check.** Read every feature against the implicit-requirement dimensions above, silently, during the domain questions and before the scope is set. Ask about a dimension only when you can name a concrete case in this feature: who or what triggers it, and what goes wrong. Otherwise move on; a dimension you skip leaves no trace, no row and no `N/A`. A named case becomes one grill question with two options:

- **"handle it"**, with the simplest handling. It becomes an acceptance criterion, with a Scenario that covers the failure mode.
- **"accept the risk"**. It becomes a Decision in the Grilling Record, and no criterion.

A research script that calls a public API gets one question (a rate limit, solved by one bulk request) and nothing for the other dimensions. A payment webhook gets three (duplicate delivery, a partial failure, an unsigned request).

**Shared-understanding check.** Close with the `grilling` shared-understanding check, right after the scope question. Corrections the user makes here are answers like any other and go into the record.

#### Starting from a foreign plan

When the user asks to specify or build a feature from a foreign plan (a teammate's PRD, RFC or design document, another tool's spec folder), the plan is the input to Specify. spec-driven never executes it directly.

- **Read it first, completely**, during step 1. Treat what it already answers as given.
- **Ask only about the gaps you can name a concrete case for**: a branch the plan leaves open or ambiguous that bears on the purpose or a hard-to-reverse decision, a risk with a concrete case (the private risk check), and any place where it contradicts the code or an active Decision. Do not ask about anything the plan already answers, and settle any other gap as a default.
- **Never edit the foreign plan.** It stays unchanged, byte for byte. If it looks wrong, say so to the user; its author changes it.
- **Link it, copy none of it.** The native `spec.md` carries a `**Source plan**:` line that links the plan with the commit that last changed it (`git log -1 --format=%h -- <path>`), or with the date you read it when the file is not committed. The spec states requirements in its own criteria and Scenarios and does not paste text from the plan. The record's Context cites the plan the same way and says which of its answers were taken as given.

#### Continuing a non-feature record

When the feature grows out of a Grilling Record whose `Specs` is `none`, Specify continues that record:

- Do not create a new record. Append to the existing file: new questions go into its Session path under a new subsection (`### Specify <feature> (<date>)`), and new Decisions continue its numbering. Its earlier Session path and Decisions stand; do not re-ask them.
- At the first answer you append, set the record's `Specs` header to the feature's name and change the `Specs` cell of its `summary.md` row from `none` to the feature's name.
- The record stays `active`. At shared understanding, bring its Consequences, Related, Areas, Binds and its `summary.md` row up to date.

### 2.5 Close the record, then write the spec

When the user confirms shared understanding, finish the record as `domain-modeling` and its `GRILLING-RECORD-FORMAT.md` say, including its row in `.specs/decisions/summary.md`, **before** writing `spec.md`. The spec links a finished record, so the record comes first.

Then write `.specs/features/[feature]/spec.md` from the template below:

- **`**Grilling Record**:` line** at the top, linking the record. This line is what marks the plan as native.
- **Every Decision in the record gets a row** in the `## Decisions & Assumptions` table, and each row's ID links to that Decision's anchor in the record (`D-<slug>.k`). The record holds the full text; the row holds the choice and a short rationale.
- **Answers about behavior also become acceptance criteria** with Scenarios (steps 3 and 3.5). A choice such as "download, not email" is a Decisions row and shapes the criteria that describe the download.
- **Facts you assumed** without being able to verify them go into the Assumptions table, with the default you chose.
- **Deferred ideas** are Out of Scope rows with reason `deferred`; references are the optional `## References` section.
- **Do not write `context.md`.** The feature folder gets `spec.md` and nothing else from this phase.

**User stories and priorities.** Group the criteria into user stories: **P1 = MVP** (must ship), **P2** (should have), **P3** (nice to have). Write a P2 or P3 story only when the grill settled one; otherwise the spec has P1 stories only. Each story MUST be **independently testable** - you can implement and demo just that story.

### 3. Write Acceptance Criteria (EARS notation)

Write every acceptance criterion in **EARS** (Easy Approach to Requirements Syntax). Each criterion resolves to exactly one pattern, which keeps it unambiguous and directly testable. Choose the pattern that fits the requirement instead of forcing everything into a single shape:

| Pattern | Keyword | Template | Use for |
| ------- | ------- | -------- | ------- |
| Ubiquitous | (none) | The [system] SHALL [response] | Always-on invariants and constraints |
| Event-driven | WHEN | WHEN [trigger] THEN the [system] SHALL [response] | A response to a discrete trigger |
| State-driven | WHILE | WHILE [state] the [system] SHALL [response] | Behavior that holds during a state |
| Optional-feature | WHERE | WHERE [feature is present] the [system] SHALL [response] | Behavior gated behind an optional capability or flag |
| Unwanted-behavior | IF / THEN | IF [undesired condition] THEN the [system] SHALL [response] | Errors, failures, invalid input, timeouts |
| Complex | combination | WHILE [state], WHEN [trigger] the [system] SHALL [response] | Richer behavior combining the above |

**Why patterns beat one shape:** failure states, state transitions, and optional behavior become first-class criteria instead of footnotes squeezed into WHEN/THEN. The patterns map onto the implicit-requirement dimensions above: state-transition integrity to State-driven; failure and external-dependency failure to Unwanted-behavior; feature flags to Optional-feature.

**Rules:** one requirement per criterion (never bundle two behaviors); use concrete values (a specific status code, a specific message, a bound) rather than "quickly" or "gracefully"; every criterion contains a SHALL and is measurable. `python3 <skill-dir>/scripts/validate_spec.py` flags any criterion without a SHALL and any that matches no recognized pattern.

**Unchanged behavior.** A behavior that already works, and that the grill settled this feature must keep, is written under the optional `## Unchanged Behavior` section of the spec in the form "WHEN [condition] THE system SHALL CONTINUE TO [existing behavior]". Each such criterion has an ID, Scenarios and proof types like any other, so a test or the Verifier proves the behavior still holds. Write the section only when the grill settled such a behavior: a behavior you only suspect is at risk is a grill question first.

### 3.5 Write Scenarios (the test contract)

Every Acceptance Criterion carries its own requirement ID and at least one Gherkin **Scenario**: a concrete Given/When/Then example. Scenarios, not tests, are the contract: each test written later proves exactly one Scenario and copies its ID and text verbatim ([standards.md](standards.md) section 3).

````markdown
1. **PAY-01**: IF the card is expired THEN the system SHALL decline the payment with error `card_expired`.

   ```gherkin
   Scenario: PAY-01.S1 expired card
     Given a card that expired last month
     When the customer pays 10.00
     Then the payment is declined with "card_expired"
     And no charge is created
   ```

   **Proof**: test
````

- IDs: the criterion is `<CAT>-<NN>`; its Scenarios are `<CAT>-<NN>.S1`, `.S2`, ... Edge cases use the same format.
- Concrete values, one observable outcome through the public interface, behavior a caller cares about. A Scenario that says *how* ("calls the gateway client") is a future Implementation-Coupled Test; rewrite it as *what*.
- Where a risk applies to the feature (partial failure, rollback, retries, concurrency, external-dependency failure), read the Grilling Record first. A risk the record says to handle has at least one Scenario that covers its failure mode. A risk the record accepts gets no Scenario. An applicable risk the record does not address gets no Scenario either: it becomes a grill question (the private risk check).
- **Proof type.** Each Scenario's fence is followed by a `**Proof**:` line. `test` means a Behavior Test proves it; it is the default and is assumed when the line is absent. `inspect` is for a change no test can exercise (a prompt, infrastructure code, configuration): the Verifier proves it by reading the final files. Never mark a Scenario `inspect` to avoid writing a test that could be written. `retired` marks a Scenario that a later feature withdrew through its `## Changes to Earlier Specs` section (step 3.6): the Scenario keeps its text and needs no proof, and a test that still carries its ID and text fails `validate_scenarios.py`.
- `validate_spec.py` rejects a criterion without an ID or without a Scenario, and a Scenario without Given/When/Then.

### 3.6 Changes to Earlier Specs

A Scenario changes only in the Spec that owns it. When this feature changes or withdraws behavior that an earlier feature's spec promises, this feature's spec declares it in an optional `## Changes to Earlier Specs` section. The change is then reviewed with the rest of the plan, and the earlier spec stays as it is until Execute. Write the section only when the grill settled such a change. It has one row per changed or retired criterion or Scenario of the other feature, in three columns:

| Column | What it holds |
| ------ | ------------- |
| ID | The earlier feature and the ID of its criterion or Scenario. Scenario IDs are local to a feature, so the feature is always named. |
| New text or `retired` | The complete new text (the EARS sentence of a criterion, the Given/When/Then of a Scenario), or the single word `retired` for a Scenario that no longer holds. |
| Reason | Why this feature changes the earlier promise. |

- A criterion and its Scenarios stay consistent. When a Scenario's new text no longer fits its criterion, the criterion gets a row too.
- A criterion whose Scenarios are all retired keeps its text and gets no row. Its retired Scenarios and their `Changed` lines say that it no longer holds, and `validate_spec.py` still finds the SHALL it requires in every criterion.
- In the earlier spec, a retired Scenario keeps its Given/When/Then text and its proof line becomes `**Proof**: retired`. Every rewritten criterion or Scenario is followed by a line `**Changed**: <YYYY-MM-DD> by <this feature>: <reason>`.

**What a row may do** depends on the earlier Scenario and on the kind of plan that owns it ([decisions.md](decisions.md) section 4):

- **An earlier `test` Scenario** is rewritten in place: its row holds the new text, and its tests keep the Scenario's ID.
- **An earlier `inspect` Scenario** is retired and restated as a Scenario of this feature, never rewritten in place. Its proof is a PASS row in the earlier feature's `validation.md` that nothing reads again, so new text there would look proven without being checked. Its row says `retired`, and the new behavior is written as a Scenario among this feature's own criteria, which this feature's Verifier proves.
- **A retired Scenario** returns only through a later feature's row. It becomes `test` or `inspect` again when a later feature's `## Changes to Earlier Specs` section has a row for it that holds its text. That row is applied like any other and followed by a `Changed` line.
- **A legacy plan** is covered by the same rules. When the earlier spec is a legacy plan, its criteria and Scenarios are changed and retired exactly as a native spec's are.
- **A foreign plan** is never changed this way. It belongs to its author, is never edited, and has no Scenarios of ours, so no row names one. Say to the user what in it no longer holds.

Specify writes only the rows. One Task per earlier spec applies them during Execute ([tasks.md](tasks.md)).

### 4. Requirement Closure Gate (before confirm)

Before presenting the spec for confirmation, run the four checks below. The spec is not presentable for confirmation until every item is resolved or assumption-logged - this is the guarantee that no requirement leaves the spec silently unclear.

**Scope-tiered:** Large/Complex = full gate; Medium = resolve obvious ambiguities, log the rest as assumptions; Small = skip entirely.

1. **Unambiguity + precision (hard).** Every AC must (a) have a single interpretation and (b) define a precise, spec-defined expected outcome. An AC that reads two ways is put to the user only when the ambiguity bears on the purpose; otherwise pick the reading yourself and log it as an explicit assumption with the chosen interpretation and rationale. An AC with an undefined outcome is split or given a precise outcome. No AC proceeds readable two ways or with an undefined outcome.

2. **Open-questions / assumptions closure.** Enumerate every unresolved decision that surfaced during clarification. Each must be either (a) resolved with the user OR (b) recorded as an **assumption** (chosen default + rationale) in the spec's Decisions & Assumptions section. Nothing proceeds unmarked.

3. **Agent-made choices are marked.** Every branch the user handed over with "you decide" or "decide the rest", and every default you chose for a branch that was never asked, is a Decision with `Decided by: agent` in the Grilling Record and a row in the spec's Decisions & Assumptions section (chosen default + rationale) - never silently dropped.

4. **Requirement-set checks.** Run the two checks defined in "Requirement-Set Checks" above over all the criteria of the spec. Resolve a conflict by changing or removing one of the two criteria, and ask the user which when the choice bears on the purpose. Put a surprising behavior to the user as one question that names the concrete case, and write a criterion for it only when the user asks for one; it is never added as a criterion by default.

Fix inline. This gate is bounded to THIS feature's actual behavior - never to "anything imaginable." The Out of Scope table and anti-scope-creep rules remain the counterweights: the gate clarifies existing requirements, it never invents new ones.

**Deterministic backing (run before you present the spec).** The structural half of this gate is enforced by a script so it cannot drift when a step is forgotten: `python3 <skill-dir>/scripts/validate_spec.py <spec-path-or-feature>` checks that required sections exist, every AC is EARS-shaped (has a SHALL), no Decisions row has an empty Choice or Rationale, no Assumptions row has an empty Chosen default or Rationale, and requirement IDs are well-formed. A non-zero exit means fix before confirming. The script checks structure; you still own the judgment calls (is the interpretation right, is the outcome precise). If no code-execution tool is available, run the same checks by reading the spec.

---

## Template: `.specs/features/[feature]/spec.md` (Small scope)

Small changes still get a spec on disk so both reviewers can read it, and still get the same grill and a Grilling Record. No closure gate, no traceability table.

````markdown
# [Feature Name] Specification

**Scope**: Small

**Grilling Record**: [`.specs/decisions/[slug].md`](../../decisions/[slug].md)

## Problem Statement

[1-2 sentences: the purpose settled by the grill, and the core, the part of the feature that answers it, named in the glossary's terms.]

## Existing Capabilities

[Queries run (graphify / graph_queries.py / rg), what they found, and why this is not a Redundant Feature.]

## Standards

[Repo Standard sources and the rules that touch this change, including active project Decisions by ID, or "none found - Smell Baseline only".]

## Decisions & Assumptions

[One row per Decision in the Grilling Record. Write the single word `none` when the grill produced no Decision and no assumption.]

| ID | Decision | Choice | Rationale | Decided by | Binds |
| --- | --- | --- | --- | --- | --- |
| [D-[slug].1](../../decisions/[slug].md#[anchor]) | [what was being decided] | [what was chosen] | [why, in a few words] | [user or agent] | [project or feature] |

## Acceptance Criteria

1. **[FEAT]-01**: WHEN [event] THEN the system SHALL [behavior]

   ```gherkin
   Scenario: [FEAT]-01.S1
     Given [state]
     When [trigger]
     Then [precise outcome]
   ```

   **Proof**: test

## Unchanged Behavior

[Optional. Write this section only when the grill settled a behavior that already works and that this change must keep; leave it out otherwise. Each criterion has an ID, Scenarios and proof types like any other.]

1. **[FEAT]-02**: WHEN [condition] THE system SHALL CONTINUE TO [existing behavior]

   ```gherkin
   Scenario: [FEAT]-02.S1
     Given [state in which the existing behavior shows]
     When [trigger]
     Then [the outcome it already has today]
   ```

   **Proof**: test

## Changes to Earlier Specs

[Only when this feature changes or retires a criterion or Scenario that another feature's spec owns (specify.md step 3.6). Leave the section out otherwise.]

| ID | New text or `retired` | Reason |
| --- | --- | --- |
| `[earlier-feature]` [OLD]-02.S1 | Given [state] / When [trigger] / Then [new outcome] | [why the earlier promise changes] |
| `[earlier-feature]` [OLD]-03.S1 | `retired` | [why it no longer holds] |

## Steps

1. [Step] → files: [list] → verify: [Scenario IDs / gate] → commit: [message]
````

---

## Template: `.specs/features/[feature]/spec.md` (Medium, Large, Complex)

````markdown
# [Feature Name] Specification

**Scope**: Medium | Large | Complex

**Grilling Record**: [`.specs/decisions/[slug].md`](../../decisions/[slug].md)

**Source plan**: [`[path/to/foreign-plan.md]`]([relative link]) at commit [short hash] (only when the spec was written from a foreign plan; use the date read when the plan is not committed)

## Problem Statement

[2-3 sentences: the problem, the purpose settled by the grill (why this is being built), and the core, the part of the feature that answers the purpose, named in the glossary's terms.]

## Existing Capabilities

[Queries run (graphify / graph_queries.py / rg), what they found, and why this is not a Redundant Feature. Name what this feature will reuse. Name planning material from other flows that discovery found and this spec used.]

## Standards

[Repo Standard sources found, then one line per rule that touches this feature, including active project Decisions by ID - or "none found - Smell Baseline only".]

## Goals

[Only when it has content: goals the grill settled. Leave the section out otherwise.]

- [ ] [Primary goal with measurable outcome]
- [ ] [Secondary goal with measurable outcome]

## Out of Scope

Explicitly excluded. Documented to prevent scope creep. Ideas that came up during the grill and belong to another feature are listed here with reason `deferred`.

| Feature          | Reason                              |
| ---------------- | ----------------------------------- |
| [Feature X]      | [Why excluded]                      |
| [Deferred idea]  | deferred: [where it belongs]        |

---

## Decisions & Assumptions

Full text, reasons and trade-offs live in the Grilling Record. Every ambiguity is resolved or recorded here - nothing is left silently unclear. Decided by `user` is locked; `agent` may be revisited in Design or review.

| ID | Decision | Choice | Rationale | Decided by | Binds |
| --- | --- | --- | --- | --- | --- |
| [D-[slug].1](../../decisions/[slug].md#[anchor]) | [what was being decided] | [what was chosen] | [why, in a few words] | [user or agent] | [project or feature] |

| Assumption | Chosen default | Rationale | Confirmed? |
| --- | --- | --- | --- |
| [a fact assumed without being verified] | [what we'll do] | [why] | [y/n] |

**Open questions:** none - all resolved or logged above (required before the spec is confirmed).

---

## User Stories

### P1: [Story Title] ⭐ MVP

**User Story**: As a [role], I want [capability] so that [benefit].

**Why P1**: [Why this is critical for MVP]

**Acceptance Criteria** (each is one EARS rule with an ID, followed by its Scenarios and their proof type):

1. **[FEAT]-01**: WHEN [user action/event] THEN the system SHALL [expected behavior]

   ```gherkin
   Scenario: [FEAT]-01.S1 [short title]
     Given [concrete starting state]
     When [the trigger]
     Then [the precise expected outcome]
   ```

   **Proof**: test

2. **[FEAT]-02**: IF [invalid input / failure] THEN the system SHALL [concrete outcome, e.g. reject the request with error `X`] (only for a risk the Grilling Record says to handle)

   ```gherkin
   Scenario: [FEAT]-02.S1
     Given [state]
     When [failing trigger]
     Then [precise failure outcome]
   ```

   **Proof**: test

**Independent Test**: [How to verify this story works alone - e.g., "Can demo by doing X and seeing Y"]

---

### P2: [Story Title]

[Only when the grill settled a P2 (should have) story. Leave the story out otherwise.]

**User Story**: As a [role], I want [capability] so that [benefit].

**Why P2**: [Why this isn't MVP but important]

**Acceptance Criteria**:

1. **[FEAT]-03**: WHEN [event] THEN the system SHALL [behavior]

   ```gherkin
   Scenario: [FEAT]-03.S1
     Given [state]
     When [trigger]
     Then [outcome]
   ```

   **Proof**: inspect

**Independent Test**: [How to verify]

---

### P3: [Story Title]

[Only when the grill settled a P3 (nice to have) story. Leave the story out otherwise.]

**User Story**: As a [role], I want [capability] so that [benefit].

**Why P3**: [Why this is nice-to-have]

**Acceptance Criteria**:

1. **[FEAT]-04**: WHEN [event] THEN the system SHALL [behavior]

   ```gherkin
   Scenario: [FEAT]-04.S1
     Given [state]
     When [trigger]
     Then [outcome]
   ```

   **Proof**: test

---

## Edge Cases

[Only when it has content. Leave the section out otherwise. A failure criterion here is written only for a risk the Grilling Record says to handle.]

Edge cases are usually unwanted-behavior (IF/THEN) or boundary (WHEN) criteria, written like any other criterion: ID, EARS rule, Scenarios.

1. **[FEAT]-05**: IF [error scenario] THEN the system SHALL [concrete outcome, e.g. return status 409 and save nothing]

   ```gherkin
   Scenario: [FEAT]-05.S1
     Given [state]
     When [error trigger]
     Then [handling outcome]
   ```

   **Proof**: test

---

## Unchanged Behavior

[Optional. Write this section only when the grill settled a behavior that already works and that this feature must keep; leave it out otherwise. Each criterion has an ID, Scenarios and proof types like any other.]

1. **[FEAT]-06**: WHEN [condition] THE system SHALL CONTINUE TO [existing behavior]

   ```gherkin
   Scenario: [FEAT]-06.S1
     Given [state in which the existing behavior shows]
     When [trigger]
     Then [the outcome it already has today]
   ```

   **Proof**: test

---

## Changes to Earlier Specs

[Only when this feature changes or retires a criterion or Scenario that another feature's spec owns (specify.md step 3.6). Leave the section out otherwise.]

| ID | New text or `retired` | Reason |
| --- | --- | --- |
| `[earlier-feature]` [OLD]-02.S1 | Given [state] / When [trigger] / Then [new outcome] | [why the earlier promise changes] |
| `[earlier-feature]` [OLD]-03.S1 | `retired` | [why it no longer holds] |

---

## Requirement Traceability

Each Acceptance Criterion's ID gets a row, tracked across design, tasks, and validation.

| Requirement ID | Story       | Phase  | Status  |
| -------------- | ----------- | ------ | ------- |
| [FEAT]-01      | P1: [Story] | Design | Pending |
| [FEAT]-02      | P1: [Story] | Design | Pending |
| [FEAT]-03      | P2: [Story] | -      | Pending |
| [FEAT]-04      | P3: [Story] | -      | Pending |
| [FEAT]-05      | Edge case   | -      | Pending |

**ID format:** `[CATEGORY]-[NUMBER]` (e.g., `AUTH-01`, `CART-03`, `NOTIF-02`)

**Status values:** Pending → In Design → In Tasks → Implementing → Verified

**Coverage:** X total, Y mapped to tasks, Z unmapped ⚠️

---

## Success Criteria

[Only when it has content: measurable outcomes the grill settled. Leave the section out otherwise.]

How we know the feature is successful:

- [ ] [Measurable outcome - e.g., "User can complete X in < 2 minutes"]
- [ ] [Measurable outcome - e.g., "Zero errors in Y scenario"]

---

## References

[Only when it has content: products, screens or behaviors the user pointed at during the grill ("I want it like X"). Leave the section out when there are none.]
````

**The Decision link.** A row's ID links to the Decision's heading in the record. For the heading `### D-csv-export.1 · Delimiter` the link is `../../decisions/csv-export.md#d-csv-export1--delimiter`: the heading in lowercase, punctuation dropped, each space turned into a hyphen.

---

## Tips

- **P1 = Vertical Slice** - A complete, demo-able feature, not just backend or frontend
- **EARS is code** - If you can't write a criterion as a test, rewrite it; pick the pattern (WHEN / WHILE / WHERE / IF / ubiquitous) that fits
- **Requirement IDs are mandatory** - Every story maps to trackable IDs
- **Out of Scope prevents creep** - If it's not here, it doesn't get built; deferred ideas land here, not in a side file
- **One question per turn** - with options and one recommendation; what is asked, what is settled as a default and the two escapes follow `grilling`
- **The record is written as you go** - by `domain-modeling`'s rules, and finished before `spec.md` exists
- **Closure gate before confirm** - Four checks: unambiguity + precision, open-questions/assumptions closure, agent-made choices marked, the two requirement-set checks; scope-tiered; bounded to the feature's behavior; never invents requirements
- **Scenarios are the test contract** - every AC has an ID and at least one concrete Given/When/Then Scenario, each with its proof type
- **Search before you specify** - `## Existing Capabilities` records the graph search; a Redundant Feature is raised before anything else
- **Present after the gate passes** - Present the spec only after the closure gate passes and `validate_spec.py` exits clean. The user's agreement here is provisional: it means "continue planning", never "build". Building waits for `/spec-review` and Execution Approval ([review.md](review.md))
