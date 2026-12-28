# Demo Specification

**Scope**: Small

**Grilling Record**: [`.specs/decisions/demo.md`](../../decisions/demo.md)

## Problem Statement

The demo export writes no header row, so readers cannot tell the columns apart.

## Existing Capabilities

Searched `export,header`: no existing equivalent.

## Standards

none found - Smell Baseline only

## Decisions & Assumptions

none

## Acceptance Criteria

1. **DEMO-01**: WHEN the demo export runs THEN it SHALL write a header row first.

   ```gherkin
   Scenario: DEMO-01.S1 export starts with the header
     Given a table with the columns id and name
     When the demo export runs
     Then its first line is "id,name"
   ```

   **Proof**: test
