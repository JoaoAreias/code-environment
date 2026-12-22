# Alpha Specification

**Scope**: Small

## Acceptance Criteria

1. **ALPHA-01**: WHEN the alpha report runs THEN it SHALL list every open review.

   ```gherkin
   Scenario: ALPHA-01.S1 alpha lists open reviews
     Given two open reviews
     When the alpha report runs
     Then it lists both reviews
   ```

   **Superseded**: by beta, whose report lists the open reviews by owner.
