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


if __name__ == "__main__":
    unittest.main()
