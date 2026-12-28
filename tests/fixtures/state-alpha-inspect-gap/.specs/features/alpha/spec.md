# Alpha Specification

**Scope**: Small

**Grilling Record**: [`.specs/decisions/alpha.md`](../../decisions/alpha.md)

## Problem Statement

The alpha report has no checked rule for its output.

## Existing Capabilities

Searched `report,alpha`: no existing equivalent.

## Standards

none found - Smell Baseline only

## Decisions & Assumptions

none

## Acceptance Criteria

1. **ALPHA-01**: WHEN the alpha report runs THEN it SHALL list every open review.

   ```gherkin
   Scenario: ALPHA-01.S1 alpha lists open reviews
     Given two open reviews
     When the alpha report runs
     Then it lists both reviews
   ```

   **Proof**: inspect

## Steps

1. Build the alpha report.
