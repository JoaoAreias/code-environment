# Prevent Overengineering Design

**Spec**: `.specs/features/prevent-overengineering/spec.md`
**Grilling Record**: `.specs/decisions/prevent-overengineering.md` (Design section: D-prevent-overengineering.31)
**Status**: Draft

---

## Architecture Overview

The change is prose edits to existing skill and agent files, plus no script. Each rule has one home; the other files point to it. The approach was plainly right (inline edits, D-prevent-overengineering.29), so no approach question was asked.

```mermaid
graph TD
    G[skills/grilling/SKILL.md<br/>purpose first, what to ask,<br/>simplest recommendation, Binds default,<br/>improvements and patterns] --> S[spec-driven Specify]
    G --> GWD[grill-with-docs]
    G --> D[spec-driven Design]
    SK[spec-driven/SKILL.md<br/>Critical Rule: the need test<br/>scope proposed, user confirms] --> S & D & SR & CR
    SP[references/specify.md<br/>private risk check, scope question,<br/>template: purpose, optional sections] --> S
    DS[references/design.md<br/>three structures, Middle Out, coupling,<br/>Postel, typed, split rule] --> D
    ST[references/standards.md<br/>type-adding smells in core only,<br/>outcome assertions] --> D & SR & CR & E[Execute]
    MK[tdd/mocking.md<br/>real dependencies, doubles at the wire,<br/>outcome assertions] --> E
    FF[references/finding-format.md<br/>nine dimensions, additive Findings cite a need] --> SR[spec-reviewer] & CR[change-reviewer]
```

Who reads what after the change:

| Phase or role | Reads the new rules in |
| --- | --- |
| Specify | `grilling/SKILL.md`, `spec-driven/SKILL.md`, `specify.md` |
| Design | `grilling/SKILL.md`, `design.md`, `coding-principles.md` (Simplicity), `standards.md` |
| Execute (tdd loop) | `tdd/mocking.md`, `standards.md` |
| Spec Reviewer, Change Reviewer | their agent file, `finding-format.md`, `standards.md` |

---

## Code Reuse Analysis

### Reuse Table

| Planned component | Searched (terms / queries) | Nearest existing equivalent | Decision | Why |
| --- | --- | --- | --- | --- |
| Need test | `symbols --match simplicity,overengineer,yagni`; `rg -i "speculative generality"` | `coding-principles.md` Simplicity; `standards.md:40` Speculative Generality | Extend | the rule exists for code at Execute; it becomes a Critical Rule for every phase |
| Purpose-first grill | `rg -n "relentless\|every aspect"` | `grilling/SKILL.md:6` | Extend in place | the interview rules already live there |
| Private risk check | `rg -n -i sweep` | `specify.md:16-30,115-121` | Extend in place | the dimension table stays as the checklist; the form goes |
| Simplicity dimension | `rg -n "Speculative Generality\|seven dimensions"` | `agents/spec-reviewer.md:48`, `finding-format.md` dimension table | Extend | the Speculative Generality clause moves into it |
| Middle Out design | `rg -n -i "interfaces first\|3\+ things"` | `design.md:121-257` template and Tips | Extend in place | the template is reframed, not replaced by a new file |
| Honest seams | `rg -n -i "dependency injection\|SDK"` | `tdd/mocking.md:16-60`, `standards.md:76` | Extend in place | the boundary rule exists; the injection rule is corrected |

No component is New.

---

## Components

Each component is one existing file. Only the public side is listed: what the file must say when done.

### `skills/grilling/SKILL.md`
- **Says**: start from the purpose and clarify it before anything else; ask only about the purpose, hard-to-reverse decisions and improvements of the same or lower cost; settle menial branches as one-line defaults at the shared-understanding check; recommend the simplest option meeting the need ("more rigorous", "more robust", "best practice", "future-proof", "reusable later" are not needs); propose a pattern only when it names what it removes; capability ideas are deferred in one line; Binds defaults to `feature`. The description and line 6 lose "relentlessly about every aspect".
- **Criteria**: GRL-01 to GRL-06.

### `skills/grill-with-docs/SKILL.md`
- **Says**: its description no longer promises a "relentless" interview; it defers to `grilling` for what is asked.
- **Criteria**: GRL-02 (consistency with the grilling rule it loads).

### `skills/spec-driven/SKILL.md`
- **Says**: a new Critical Rule 13, the need test; the Auto-Sizing intro says the agent proposes the scope with one line of reasoning and the user confirms it, and every later change is asked; the Auto-Sizing table has no sweep wording.
- **Criteria**: SPC-01, SPC-03, SPC-04.

### `skills/spec-driven/references/specify.md`
- **Says**: the scope question in "Your first message"; "Close with the dimensions sweep" becomes "Private risk check"; the foreign-plan gaps line drops "the dimensions sweep"; the Small template note drops "No sweep"; the Medium-and-up template drops the sweep table, its Problem Statement placeholder asks for the purpose, and Goals, Success Criteria, Edge Cases and References are marked "only when it has content"; EARS text no longer maps patterns to sweep dimensions as a duty; the Tips match.
- **Criteria**: SPC-02 to SPC-06.

### `skills/spec-driven/references/design.md`
- **Says**: Load Context reads `coding-principles.md` Simplicity; step 2 names the core from the Problem Statement as one grill question; steps 4 and 5 become the three structures with Middle Out weighting, public side only, typed signatures; a coupling paragraph for the core's connectors; Postel's law at outside connectors; the template sections become Core, Modules, Components and Connectors, Allocation, Reuse Table, Risks (only when found), Tech Decisions; the Error Handling table, per-component Purpose/Location/Interfaces block and TypeScript data-model blocks go; Tips replace "Interfaces first" and the 3+ split with the reason-based split rule.
- **Criteria**: DES-01 to DES-07.

### `skills/spec-driven/references/standards.md`
- **Says**: Data Clumps and Primitive Obsession are judged only in the core; section 3's red flags add "asserts what a test double received, unless the outcome is an outbound message".
- **Criteria**: DES-08, TST-03.

### `skills/tdd/mocking.md`
- **Says**: mock at system boundaries (kept); a function receives each dependency it really uses as a typed parameter; no test-only parameters (`sleep=`, `clock=`, `transport=`, `now=`); doubles go at the wire inside the real object (an `httpx.AsyncClient` on a `MockTransport`) or the boundary is patched; assert outcomes, never what a double received, except outbound messages. The SDK-style section is removed.
- **Criteria**: TST-01 to TST-03.

### `skills/spec-driven/references/finding-format.md`
- **Says**: the dimension table template has nine rows with Simplicity; Rules add: an additive recommendation cites a need or a concrete failure case, and a Finding that can be resolved by removing offers the removal; eight-dimension reports stay valid.
- **Criteria**: REV-01, REV-03.

### `agents/spec-reviewer.md`
- **Says**: "Assess the other eight dimensions"; a Simplicity block (unneeded types, parameters, modules, abstractions, guards, Scenarios, process steps; options chosen for rigor; periphery with core-level structure; incidental coupling and needless abstractions; type annotations never a Finding; recommendations remove, merge or simplify), with Speculative Generality moved into it; Production Risk drops the `N/A` re-check and requires a concrete case.
- **Criteria**: REV-01, REV-02, REV-05, REV-06.

### `agents/change-reviewer.md`
- **Says**: a Simplicity block like the Spec Reviewer's, limited to code the Change adds or modifies, with larger refactorings of existing code reported as one deferred line.
- **Criteria**: REV-01, REV-02, REV-04, REV-05.

---

## Allocation

- Source of truth is this repository. The installed copies under `~/.claude/skills/`, `~/.claude/agents/` and the opencode config are produced by `./install.sh`, which also runs `render-adapters.js` for the agents (legacy ADR 0003).
- Execute edits the repository only and does not run `install.sh` (D-prevent-overengineering.31). Until the user runs it, sessions keep using the old installed skill.
- Tests: no Scenario is provable by a test; the Verifier checks every Scenario by inspection. The existing `unittest` suite runs as a regression gate.

---

## Risks & Concerns

| Concern | Location | Impact | Mitigation |
| --- | --- | --- | --- |
| The grilling change reaches every skill that loads `grilling` | `skills/grilling/SKILL.md` | `/grill-with-docs` and `improve-codebase-architecture` grills ask fewer questions | intended by D-prevent-overengineering.7; `grill-with-docs` description updated in the same Ticket |
| This plan is executed by the old installed skill | `~/.claude/skills/spec-driven` | the Verifier and reviewers follow the eight-dimension rules during this feature | `tasks.md` notes that this plan wins where the old skill disagrees |
| Spec Reviews written before the change have eight dimensions | `.specs/features/*/spec-review-*.md` | a reader may think a row is missing | `finding-format.md` states old reports stay valid (D-prevent-overengineering.30) |

---

## Tech Decisions

| Decision | See |
| --- | --- |
| Rules live inline, plus one Critical Rule | [D-prevent-overengineering.29](../../decisions/prevent-overengineering.md#d-prevent-overengineering29--rules-live-inline-plus-one-critical-rule) |
| Nine review dimensions | [D-prevent-overengineering.30](../../decisions/prevent-overengineering.md#d-prevent-overengineering30--nine-review-dimensions) |
| Execute does not run the installer | [D-prevent-overengineering.31](../../decisions/prevent-overengineering.md#d-prevent-overengineering31--execute-does-not-run-the-installer) |
