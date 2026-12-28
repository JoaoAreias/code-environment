# Alpha Specification

**Scope**: Small

## Acceptance Criteria

1. **ALPHA-01**: WHEN the alpha report runs THEN it SHALL list every open review and no closed one.

   ```gherkin
   Scenario: ALPHA-01.S1 alpha lists open reviews
     Given two open reviews
     When the alpha report runs
     Then it lists both reviews
   ```

   **Proof**: test

   ```gherkin
   Scenario: ALPHA-01.S2 alpha leaves out closed reviews
     Given one open review and one closed review
     When the alpha report runs
     Then it lists only the open review
   ```

   **Proof**: test
