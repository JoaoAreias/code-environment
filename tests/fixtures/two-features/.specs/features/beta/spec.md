# Beta Specification

**Scope**: Small

**Grilling Record**: [`.specs/decisions/beta.md`](../../decisions/beta.md)

## Problem Statement

The beta report has no checked rule for its output.

## Existing Capabilities

Searched `report,beta`: no existing equivalent.

## Standards

none found - Smell Baseline only

## Decisions & Assumptions

none

## Acceptance Criteria

1. **BETA-01**: WHEN the beta report runs THEN it SHALL count the closed reviews.

   ```gherkin
   Scenario: BETA-01.S1 beta counts closed reviews
     Given three closed reviews
     When the beta report runs
     Then it prints the count 3
   ```

   **Proof**: test

## Steps

1. Build the beta report.
