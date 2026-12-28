# Specify 2: Write the Spec

The user confirmed shared understanding.

## 1. Close the record first

Finish the Grilling Record as `domain-modeling` says, with its row in `.specs/decisions/summary.md`, before you write `spec.md`. The spec links a finished record. Every branch the user handed over with "you decide" or "decide the rest", and every default you chose for a branch never asked, is a Decision marked `Decided by: agent` in the record.

## 2. Write `.specs/features/<feature>/spec.md`

Use the template in section 4, not an older spec's layout. Its parts come from the grill:

- The `**Grilling Record**:` line links the record. It marks the plan as native.
- The Decisions stay in the record; the spec has no Decisions table. An answer about behavior also becomes an acceptance criterion.
- A fact you assumed without being able to verify it is a row of `## Assumptions`, with the default you chose. Write `none` when there is no such fact.
- A deferred idea is an Out of Scope row with reason `deferred`.
- An optional section is written only when the grill settled its content. The template shows each as one line that says when to add it.

## 3. Acceptance criteria in EARS

Each criterion has an ID (`<CAT>-<NN>`, such as `PAY-01`), contains SHALL, and resolves to one pattern:

| Pattern | Shape | Use for |
| --- | --- | --- |
| Ubiquitous | The [system] SHALL [response] | always-on rules |
| Event-driven | WHEN [trigger] THEN the [system] SHALL [response] | a response to a trigger |
| State-driven | WHILE [state] the [system] SHALL [response] | behavior during a state |
| Optional feature | WHERE [feature is present] the [system] SHALL [response] | behavior behind a flag or option |
| Unwanted behavior | IF [condition] THEN the [system] SHALL [response] | errors, invalid input, timeouts |
| Complex | WHILE [state], WHEN [trigger] the [system] SHALL [response] | the above combined |

One requirement per criterion. Use concrete values in the glossary's terms (a named outcome, a message, a bound), never "quickly" or "gracefully". A criterion that states a business rule says who does what to which glossary term, and what is then true ("WHEN the Agent deletes a Conversation"); it never names a method, a route, a status code or a function. Where another system depends on the wire (a status code, a payload shape), that contract is a criterion of its own, never joined to the rule with "and". A contract the grill did not settle (a route, a payload) is a question to the user before its criterion is written, appended to the record under `### Spec writing`. A rule about a glossary term is a criterion for the part that owns the term, whoever calls; a caller may repeat the check and never holds it alone. A fact about a glossary term is kept by the part that owns the term: never recommend keeping it elsewhere (a browser's storage, a cache).

A behavior that already works and that the grill settled this feature must keep goes under `## Unchanged Behavior` (never one the user did not name), as "WHEN [condition] THE system SHALL CONTINUE TO [existing behavior]", with an ID and Scenarios like any criterion. A behavior you only suspect is at risk is a grill question, not a criterion.

When the feature changes or retires a criterion or Scenario that an earlier feature's spec owns, open [changes to earlier specs](../triggers/earlier-specs.md).

## 4. The spec template


````markdown
# [Feature Name] Specification

**Scope**: Small | Full

**Grilling Record**: [`.specs/decisions/[slug].md`](../../decisions/[slug].md)

## Problem Statement

[The purpose settled by the grill, and the core: the part of the feature that answers it, in the glossary's terms.]

## Existing Capabilities

[The queries run, what they found, what this feature reuses, and why it is not a Redundant Feature. Planning material from other flows that this spec used.]

## Standards

[The Repo Standard sources, then one line per rule that touches this feature, with binding Decisions by ID; or "none found - Smell Baseline only".]

## Assumptions

[`none`, or this table.]

| Assumption | Chosen default | Rationale | Confirmed? |
| --- | --- | --- | --- |
| [a fact assumed without verifying it] | [what we will do] | [why] | [y/n] |

## Acceptance Criteria

1. **[CAT]-01**: WHEN [trigger] THEN the system SHALL [precise behavior]

   ```gherkin
   Scenario: [CAT]-01.S1 [short title]
     Given [concrete state]
     When [trigger]
     Then [precise outcome]
   ```

   **Proof**: test

   **Boundaries**: nothing, one, many: [ID, Q[n] or none]; limits: ...; kinds: ...; text: ...; order and repetition: ...; afterwards: ...; meanwhile: ...

[Out of Scope: add a table of Feature and Reason only when the grill excluded something or deferred an idea.]
[Unchanged Behavior: add only when the grill settled a behavior this feature must keep.]
[Changes to Earlier Specs: add only when this feature changes or retires an earlier spec's criterion or Scenario.]
[Goals, Success Criteria: add only when the grill settled measurable goals.]
[References: add only when the user pointed at a product, screen or behavior.]
````

Next: [`specify-3-scenarios.md`](specify-3-scenarios.md)
