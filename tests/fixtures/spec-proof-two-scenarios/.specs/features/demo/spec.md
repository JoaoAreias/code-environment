# Demo Specification

**Scope**: Full

**Grilling Record**: [`.specs/decisions/demo.md`](../../decisions/demo.md)

## Problem Statement

The demo skill does not state its export rule, so agents guess it.

## Existing Capabilities

Searched `export,rule`: no existing equivalent.

## Standards

none found - Smell Baseline only

## Assumptions

| Assumption | Chosen default | Rationale | Confirmed? |
| --- | --- | --- | --- |
| rows fit in memory | yes, below 10,000 rows | the largest export so far has 800 rows | y |

## Acceptance Criteria

1. **DEMO-01**: The demo skill SHALL state the export rule in step 3.

   ```gherkin
   Scenario: DEMO-01.S1 rule is stated
     Given the demo skill
     When an agent reads step 3
     Then the rule is stated
   ```

   ```gherkin
   Scenario: DEMO-01.S2 rule names the file format
     Given the demo skill
     When an agent reads step 3
     Then the rule names CSV as the file format
   ```

   **Proof**: test (DEMO-01.S1); inspect (DEMO-01.S2)
