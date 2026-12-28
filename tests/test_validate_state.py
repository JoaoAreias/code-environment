"""Scenario tests for validate_state.py. Fixtures: tests/fixtures/state-*/ laid over tests/fixtures/base/."""

import unittest

import fixtures


class IndependentVerifier(unittest.TestCase):

    def test_report_without_the_independence_line(self):
        """
        Scenario: VERI-01.S1 report without the independence line
          Given a feature whose validation.md has a PASS verdict and file:line evidence but no Verifier line
          When validate_state.py runs on that feature
          Then it exits non-zero
          And the output names the missing "**Verifier**: independent sub-agent" line
        """
        repo = fixtures.build_repo(self, "base", "state-no-verifier-line")
        code, out = fixtures.run_script(repo, "validate_state.py", "demo", "--root", repo)
        self.assertNotEqual(code, 0, out)
        self.assertRegex(out, r"ERROR demo: .*lacks the line '\*\*Verifier\*\*: independent sub-agent'")
        self.assertIn("validate_state: 1 error(s)", out)

    def test_report_with_the_independence_line(self):
        """
        Scenario: VERI-01.S2 report with the independence line
          Given a feature whose validation.md has a PASS verdict, file:line evidence and the Verifier line
          When validate_state.py runs on that feature
          Then it exits 0
        """
        repo = fixtures.build_repo(self, "base", "state-verifier-line")
        code, out = fixtures.run_script(repo, "validate_state.py", "demo", "--root", repo)
        self.assertEqual(code, 0, out)

    def test_report_with_a_different_verifier_line(self):
        """
        Scenario: VERI-01.S3 report with a different Verifier line
          Given a feature whose validation.md has a PASS verdict, file:line evidence and the line "**Verifier**: the agent that wrote the code"
          When validate_state.py runs on that feature
          Then it exits non-zero
          And the output names the missing "**Verifier**: independent sub-agent" line
        """
        repo = fixtures.build_repo(self, "base", "state-other-verifier-line")
        code, out = fixtures.run_script(repo, "validate_state.py", "demo", "--root", repo)
        self.assertNotEqual(code, 0, out)
        self.assertRegex(out, r"ERROR demo: .*lacks the line '\*\*Verifier\*\*: independent sub-agent'")



def gate(test, *cases):
    repo = fixtures.build_repo(test, *cases)
    return fixtures.run_script(repo, "validate_state.py", "demo", "--root", repo)


class VerdictLine(unittest.TestCase):

    def test_not_ready_beside_a_passing_sensor_line_fails(self):
        """
        Scenario: GATE-01.S1 "Not Ready" beside a passing sensor line fails
          Given a feature whose validation.md has a GAP row, the line "**Overall**: ❌ Not Ready" and a sensor result line that says PASS
          When validate_state.py runs for that feature
          Then it exits with a non-zero code
          And its output says the report's verdict is not a pass
        """
        code, out = gate(self, "base", "state-gap-not-ready")
        self.assertNotEqual(code, 0, out)
        self.assertRegex(out, r"ERROR demo: .*verdict is not a pass")

    def test_a_report_with_no_sensor_result_fails(self):
        """
        Scenario: GATE-01.S2 a report with no sensor result fails
          Given a feature with a test Scenario, whose validation.md states a pass on its verdict line and has no sensor result line
          When validate_state.py runs for that feature
          Then it exits with a non-zero code
          And its output says the sensor result is missing
        """
        code, out = gate(self, "base", "state-test-scenario", "state-no-sensor")
        self.assertNotEqual(code, 0, out)
        self.assertRegex(out, r"ERROR demo: .*sensor result is missing")

    def test_a_complete_passing_report_passes(self):
        """
        Scenario: GATE-01.S3 a complete passing report passes
          Given a feature whose validation.md has the line "**Verdict**: PASS", a sensor result line, the independent-Verifier line and file:line evidence, and whose test Scenarios all have their tests
          When validate_state.py runs for that feature
          Then it exits 0
        """
        code, out = gate(self, "base", "state-test-scenario", "state-complete-pass")
        self.assertEqual(code, 0, out)

    def test_a_report_with_no_verdict_line_fails(self):
        """
        Scenario: GATE-01.S4 a report with no verdict line fails
          Given a feature whose validation.md has a sensor result line, the independent-Verifier line and file:line evidence, and neither a "**Verdict**:" line nor an "**Overall**:" line
          When validate_state.py runs for that feature
          Then it exits with a non-zero code
          And its output says the report has no verdict line
        """
        code, out = gate(self, "base", "state-test-scenario", "state-no-verdict")
        self.assertNotEqual(code, 0, out)
        self.assertRegex(out, r"ERROR .*validation\.md has no '\*\*Verdict\*\*:' line")


class OldReports(unittest.TestCase):

    def test_an_old_passing_report_still_passes(self):
        """
        Scenario: KEEP-01.S1 an old passing report still passes
          Given a feature whose validation.md has no "**Verdict**:" line, says "**Overall**: ✅ Ready", has a sensor result line, the independent-Verifier line and file:line evidence, and whose test Scenarios all have their tests
          When validate_state.py runs for that feature
          Then it exits 0
        """
        code, out = gate(self, "base", "state-test-scenario", "state-old-ready")
        self.assertEqual(code, 0, out)



class ScenarioChecks(unittest.TestCase):

    def test_another_features_unproven_scenario_fails_the_gate(self):
        """
        Scenario: GATE-02.S1 another feature's unproven Scenario fails the gate
          Given a fixture repository with features alpha and beta, where alpha's report is a complete pass and beta has a test Scenario BETA-01.S1 with no test
          When validate_state.py runs for alpha
          Then it exits with a non-zero code
          And its output names BETA-01.S1 of feature beta
        """
        repo = fixtures.build_repo(self, "two-features", "state-alpha-pass")
        code, out = fixtures.run_script(repo, "validate_state.py", "alpha", "--root", repo)
        self.assertNotEqual(code, 0, out)
        self.assertRegex(out, r"ERROR .*BETA-01\.S1 of feature beta")

    def test_the_features_own_unproven_scenario_fails_the_gate(self):
        """
        Scenario: GATE-02.S2 the feature's own unproven Scenario fails the gate
          Given a fixture repository with feature alpha, whose report says PASS on its verdict line and marks its inspect Scenario ALPHA-01.S1 as GAP
          When validate_state.py runs for alpha
          Then it exits with a non-zero code
          And its output names ALPHA-01.S1
        """
        repo = fixtures.build_repo(self, "state-alpha-inspect-gap")
        code, out = fixtures.run_script(repo, "validate_state.py", "alpha", "--root", repo)
        self.assertNotEqual(code, 0, out)
        self.assertRegex(out, r"ERROR .*ALPHA-01\.S1")


if __name__ == "__main__":
    unittest.main()
