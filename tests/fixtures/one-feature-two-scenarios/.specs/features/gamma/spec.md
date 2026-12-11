# Gamma Specification

**Scope**: Small

**Grilling Record**: [`.specs/decisions/gamma.md`](../../decisions/gamma.md)

## Problem Statement

The gamma report has no checked rule for its output.

## Existing Capabilities

Searched `report,gamma`: no existing equivalent.

## Standards

none found - Smell Baseline only

## Decisions & Assumptions

none

## Acceptance Criteria

1. **GAMMA-01**: WHEN the gamma report runs THEN it SHALL count the open reviews.

   ```gherkin
   Scenario: GAMMA-01.S1 gamma counts open reviews
     Given two open reviews
     When the gamma report runs
     Then it prints the count 2
   ```

   **Proof**: test

2. **GAMMA-02**: WHEN the gamma report runs THEN it SHALL count the closed reviews.

   ```gherkin
   Scenario: GAMMA-02.S1 gamma counts closed reviews
     Given three closed reviews
     When the gamma report runs
     Then it prints the count 3
   ```

   **Proof**: test

## Steps

1. Build the gamma report.
