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

2. **ALPHA-02**: The alpha skill SHALL name the report in step 2.

   ```gherkin
   Scenario: ALPHA-02.S1 the report is named
     Given the alpha skill
     When an agent reads step 2
     Then the report is named
   ```

   **Proof**: inspect

3. **ALPHA-03**: WHEN the alpha report runs and no review is open THEN it SHALL say that none is open.

   ```gherkin
   Scenario: ALPHA-03.S1 alpha says when no review is open
     Given no open review
     When the alpha report runs
     Then it prints "no open reviews"
   ```

   **Proof**: test
