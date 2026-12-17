# Specify 2: Write the Spec

The user confirmed shared understanding.

## 1. Close the record first

Finish the Grilling Record as `domain-modeling` says, with its row in `.specs/decisions/summary.md`, before you write `spec.md`. The spec links a finished record. Every branch the user handed over with "you decide" or "decide the rest", and every default you chose for a branch never asked, is a Decision marked `Decided by: agent` in the record.

## 2. Write `.specs/features/<feature>/spec.md`

Use the template in section 5. Its parts come from the grill:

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

One requirement per criterion. Use concrete values (a status code, a message, a bound), never "quickly" or "gracefully".

A behavior that already works and that the grill settled this feature must keep goes under `## Unchanged Behavior` (never one the user did not name), as "WHEN [condition] THE system SHALL CONTINUE TO [existing behavior]", with an ID and Scenarios like any criterion. A behavior you only suspect is at risk is a grill question, not a criterion.

When the feature changes or retires a criterion or Scenario that an earlier feature's spec owns, open [changes to earlier specs](../triggers/earlier-specs.md).

## 4. Scenarios: the test contract

Every criterion has at least one Gherkin Scenario. Scenarios, not tests, are the contract: each test written later proves exactly one Scenario and copies its ID and text.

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

- Scenario IDs are the criterion's ID with `.S1`, `.S2`, and so on.
- Every clause of a criterion gets a Then step in some Scenario. A criterion that says "declines the payment and creates no charge" needs both outcomes asserted.
- Use concrete values and one observable outcome, reached through the public interface. A Scenario that says how ("calls the gateway client") is a future Implementation-Coupled Test; rewrite it as what happens.
- A Given names a state the system can actually be in. An expected value comes from the code or from the user, never from memory.
- Risks follow the record. A risk the record says to handle has a Scenario that covers its failure mode. A risk the record accepts gets none. An applicable risk the record does not address is a grill question, not a Scenario.
- The `**Proof**:` line after the fence is `test` (the default, assumed when the line is absent) when a Behavior Test proves it, or `inspect` when no test can exercise it (a prompt, infrastructure code, configuration) and the Verifier proves it by reading the final files. Never mark a Scenario `inspect` to avoid a test that could be written. `retired` marks a Scenario a later feature withdrew.
- A property-based test may prove a Scenario whose Given ranges over many inputs, with a fixed seed and the project's own property-testing library.

## 5. The spec template

One template for both scopes.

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

[Out of Scope: add a table of Feature and Reason only when the grill excluded something or deferred an idea.]
[Edge Cases: add only for a failure the record says to handle that reads better apart; each is a criterion as above.]
[Unchanged Behavior: add only when the grill settled a behavior this feature must keep.]
[Changes to Earlier Specs: add only when this feature changes or retires an earlier spec's criterion or Scenario.]
[Goals, Success Criteria: add only when the grill settled measurable goals.]
[References: add only when the user pointed at a product, screen or behavior.]
````

Next: [`specify-3-gate.md`](specify-3-gate.md)
