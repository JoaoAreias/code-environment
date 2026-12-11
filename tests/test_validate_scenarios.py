"""Scenario tests for validate_scenarios.py. Fixtures: tests/fixtures/<case>/."""

import os
import unittest

import fixtures


def validate(test, *cases, args=("demo",)):
    repo = fixtures.build_repo(test, *cases)
    return fixtures.run_script(repo, "validate_scenarios.py", *args, "--root", repo)


class InspectProofs(unittest.TestCase):

    def test_pass_row_proves_an_inspect_scenario(self):
        """
        Scenario: PROOF-01.S1 pass row proves an inspect scenario
          Given a spec whose Scenario DEMO-01.S1 has proof type inspect and no test claims it
          And validation.md has a table with headers "Scenario | Spec-defined outcome (Then) | file:line + assertion expression | Result"
          And that table has the row "DEMO-01.S1 | the rule is stated | skills/demo/SKILL.md:12 - the rule is stated in step 3 | PASS"
          When validate_scenarios.py runs on the feature
          Then it exits 0
        """
        code, out = validate(self, "base")
        self.assertEqual(code, 0, out)

    def test_missing_row_fails(self):
        """
        Scenario: PROOF-01.S2 missing row fails
          Given a spec whose Scenario DEMO-01.S1 has proof type inspect and no test claims it
          And validation.md has the Scenario-Anchored table with no row for DEMO-01.S1
          When validate_scenarios.py runs on the feature
          Then it exits 1
          And its output names DEMO-01.S1
        """
        code, out = validate(self, "base", "proof-missing-row")
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"ERROR .*DEMO-01\.S1.*validation\.md")

    def test_gap_row_fails(self):
        """
        Scenario: PROOF-01.S3 gap row fails
          Given a spec whose Scenario DEMO-01.S1 has proof type inspect
          And the Scenario-Anchored table has the row "DEMO-01.S1 | the rule is stated | skills/demo/SKILL.md:12 - the rule is missing | ❌ GAP"
          When validate_scenarios.py runs on the feature
          Then it exits 1
          And its output names DEMO-01.S1
        """
        code, out = validate(self, "base", "proof-gap-row")
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"ERROR .*DEMO-01\.S1.*validation\.md")

    def test_pass_with_the_check_mark_is_accepted(self):
        """
        Scenario: PROOF-01.S4 pass with the check mark is accepted
          Given a spec whose Scenario DEMO-01.S1 has proof type inspect and no test claims it
          And the Scenario-Anchored table has the row "DEMO-01.S1 | the rule is stated | skills/demo/SKILL.md:12 - the rule is stated in step 3 | ✅ PASS"
          When validate_scenarios.py runs on the feature
          Then it exits 0
        """
        code, out = validate(self, "base", "proof-check-mark")
        self.assertEqual(code, 0, out)

    def test_duplicate_rows_fail(self):
        """
        Scenario: PROOF-01.S5 duplicate rows fail
          Given a spec whose Scenario DEMO-01.S1 has proof type inspect
          And the Scenario-Anchored table has two rows for DEMO-01.S1, one with Result "✅ PASS" and one with Result "❌ GAP"
          When validate_scenarios.py runs on the feature
          Then it exits 1
          And its output says DEMO-01.S1 has more than one row
        """
        code, out = validate(self, "base", "proof-duplicate-rows")
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"ERROR .*DEMO-01\.S1 has more than one row")


class RetiredScenarios(unittest.TestCase):

    def test_retired_scenario_needs_no_proof(self):
        """
        Scenario: XSPEC-01.S1 retired Scenario needs no proof
          Given a feature whose spec has one test Scenario with its test and one Scenario marked retired with no test
          When validate_scenarios.py runs on that feature
          Then it exits 0
        """
        code, out = validate(self, "base", "retired-no-test")
        self.assertEqual(code, 0, out)

    def test_retired_scenario_needs_no_proof_under_all(self):
        """
        Scenario: XSPEC-01.S2 retired Scenario needs no proof under --all
          Given a feature whose spec has one test Scenario with its test and one Scenario marked retired with no test
          When validate_scenarios.py --all runs
          Then it exits 0
        """
        code, out = validate(self, "base", "retired-no-test", args=("--all",))
        self.assertEqual(code, 0, out)

    def test_test_still_claims_a_retired_scenario(self):
        """
        Scenario: XSPEC-02.S1 test still claims a retired Scenario
          Given a feature whose retired Scenario is still claimed by a test carrying its text
          When validate_scenarios.py runs on that feature
          Then it exits non-zero
          And the output names that test and that Scenario ID as retired
        """
        code, out = validate(self, "base", "retired-no-test", "retired-claimed")
        self.assertNotEqual(code, 0, out)
        self.assertRegex(out, r"ERROR .*test_rows_are_exported_as_csv: Scenario DEMO-02\.S1 is retired")

    def test_test_still_claims_a_retired_scenario_under_all(self):
        """
        Scenario: XSPEC-02.S2 test still claims a retired Scenario under --all
          Given a feature whose retired Scenario is still claimed by a test carrying its text
          When validate_scenarios.py --all runs
          Then it exits non-zero
          And the output names that test and that Scenario ID as retired
        """
        code, out = validate(self, "base", "retired-no-test", "retired-claimed", args=("--all",))
        self.assertNotEqual(code, 0, out)
        self.assertRegex(out, r"ERROR .*test_rows_are_exported_as_csv: Scenario DEMO-02\.S1 is retired")


class SameIdInTwoFeatures(unittest.TestCase):

    def test_second_features_own_test_is_not_reported_as_drifted(self):
        """
        Scenario: DRIFT-04.S1 the second feature's own test is not reported as drifted
          Given features alpha and beta that each define test Scenario REV-01.S1 with different text
          And each feature has a test carrying its own Scenario's text
          When validate_scenarios.py runs on beta
          Then it exits 0
        """
        code, out = validate(self, "same-id-alpha-tested", "same-id-beta-tested", args=("beta",))
        self.assertEqual(code, 0, out)

    def test_another_features_test_does_not_prove_a_scenario_with_other_text(self):
        """
        Scenario: DRIFT-04.S2 another feature's test does not prove a Scenario with other text
          Given features alpha and beta that each define test Scenario REV-01.S1 with different text
          And only alpha has a test, carrying alpha's text
          When validate_scenarios.py runs on beta
          Then it exits non-zero
          And the output names REV-01.S1 as having no test proving it
        """
        code, out = validate(self, "same-id-alpha-tested", args=("beta",))
        self.assertNotEqual(code, 0, out)
        self.assertRegex(out, r"ERROR Scenario REV-01\.S1 has no test proving it")

    def test_another_features_test_does_not_prove_a_scenario_with_other_text_under_all(self):
        """
        Scenario: DRIFT-04.S3 another feature's test does not prove a Scenario with other text under --all
          Given features alpha and beta that each define test Scenario REV-01.S1 with different text
          And only alpha has a test, carrying alpha's text
          When validate_scenarios.py --all runs
          Then it exits non-zero
          And the output names REV-01.S1 of feature beta as having no test proving it
        """
        code, out = validate(self, "same-id-alpha-tested", args=("--all",))
        self.assertNotEqual(code, 0, out)
        self.assertRegex(out, r"ERROR Scenario REV-01\.S1 of feature beta has no test proving it")


class EveryFeature(unittest.TestCase):

    def test_another_features_test_is_gone(self):
        """
        Scenario: DRIFT-01.S1 another feature's test is gone
          Given two features, alpha and beta, each with one test Scenario and its test
          And beta's test file has been deleted
          When validate_scenarios.py --all runs
          Then it exits non-zero
          And the output names feature beta and its Scenario ID as missing a test
        """
        repo = fixtures.build_repo(self, "two-features", "two-features-beta-test")
        os.remove(os.path.join(repo, "tests", "test_beta.py"))
        code, out = fixtures.run_script(repo, "validate_scenarios.py", "--all", "--root", repo)
        self.assertNotEqual(code, 0, out)
        self.assertRegex(out, r"ERROR Scenario BETA-01\.S1 of feature beta has no test proving it")

    def test_inspect_scenarios_are_not_rechecked(self):
        """
        Scenario: DRIFT-01.S2 inspect Scenarios are not re-checked
          Given a feature whose only Scenario is inspect and whose validation.md has no row for it
          When validate_scenarios.py --all runs
          Then it exits 0
        """
        code, out = validate(self, "base", "proof-missing-row", args=("--all",))
        self.assertEqual(code, 0, out)

    def test_another_features_test_drifted(self):
        """
        Scenario: DRIFT-01.S3 another feature's test drifted
          Given two features, alpha and beta, each with one test Scenario and its test
          And beta's test carries text that differs from beta's Scenario
          When validate_scenarios.py --all runs
          Then it exits non-zero
          And the output names beta's Scenario ID as drifted
        """
        code, out = validate(self, "two-features", "two-features-beta-drifted", args=("--all",))
        self.assertNotEqual(code, 0, out)
        self.assertRegex(out, r"ERROR .*Scenario BETA-01\.S1 text drifted from the spec\n +spec \(beta\):")

    def test_one_of_a_features_two_test_scenarios_has_no_test(self):
        """
        Scenario: DRIFT-01.S4 one of a feature's two test Scenarios has no test
          Given one feature with two test Scenarios, where only the second has a test
          When validate_scenarios.py --all runs
          Then it exits non-zero
          And the output names the first Scenario of that feature as having no test proving it
        """
        code, out = validate(self, "one-feature-two-scenarios", args=("--all",))
        self.assertNotEqual(code, 0, out)
        self.assertRegex(out, r"ERROR Scenario GAMMA-01\.S1 of feature gamma has no test proving it")


if __name__ == "__main__":
    unittest.main()
