"""Scenario tests for validate_spec.py. Fixtures: tests/fixtures/spec-*/ laid over tests/fixtures/base/."""

import unittest

import fixtures


def validate(test, *cases):
    repo = fixtures.build_repo(test, *cases)
    return fixtures.run_script(repo, "validate_spec.py", "demo", "--root", repo)


class DecisionsAndAssumptions(unittest.TestCase):

    def test_small_spec_without_the_section(self):
        """
        Scenario: GRILL-05.S1 small spec without the section
          Given a Small-scope spec.md with a Grilling Record line and every Small section except "Decisions & Assumptions"
          When validate_spec.py runs on it
          Then it exits 1
          And its output names "Decisions & Assumptions"
        """
        code, out = validate(self, "base", "spec-small-no-decisions")
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"ERROR .*Decisions & Assumptions")
        self.assertIn("validate_spec: 1 error(s)", out)

    def test_large_spec_with_the_old_heading(self):
        """
        Scenario: GRILL-05.S2 large spec with the old heading
          Given a Large-scope spec.md with a Grilling Record line whose assumptions section is titled "Assumptions & Open Questions"
          When validate_spec.py runs on it
          Then it exits 1
          And its output names "Decisions & Assumptions"
        """
        code, out = validate(self, "base", "spec-old-heading")
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"ERROR .*Decisions & Assumptions")
        self.assertIn("validate_spec: 1 error(s)", out)

    def test_none_is_allowed(self):
        """
        Scenario: GRILL-06.S1 none is allowed
          Given a valid Small-scope spec.md with a Grilling Record line whose "Decisions & Assumptions" section reads "none"
          When validate_spec.py runs on it
          Then it exits 0
        """
        code, out = validate(self, "base", "spec-small-none")
        self.assertEqual(code, 0, out)

    def test_empty_choice_in_the_decisions_table(self):
        """
        Scenario: GRILL-09.S1 empty choice in the decisions table
          Given a Large-scope spec.md with a Grilling Record line whose Decisions table has a row "D-demo.2" with an empty Choice cell
          When validate_spec.py runs on it
          Then it exits 1
          And its output names "D-demo.2"
        """
        code, out = validate(self, "base", "spec-empty-choice")
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"ERROR .*D-demo\.2")
        self.assertIn("validate_spec: 1 error(s)", out)

    def test_empty_chosen_default_in_the_assumptions_table(self):
        """
        Scenario: GRILL-09.S2 empty chosen default in the assumptions table
          Given a Large-scope spec.md with a Grilling Record line whose Assumptions table has a row "rows fit in memory" with an empty Chosen default cell
          When validate_spec.py runs on it
          Then it exits 1
          And its output names "rows fit in memory"
        """
        code, out = validate(self, "base", "spec-empty-default")
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"ERROR .*rows fit in memory")
        self.assertIn("validate_spec: 1 error(s)", out)


class LegacySpecs(unittest.TestCase):

    def test_legacy_spec_only_warns(self):
        """
        Scenario: PLAN-01.S1 legacy spec only warns
          Given a Large-scope spec.md with no Grilling Record line, an "Assumptions & Open Questions" section and every other required section
          When validate_spec.py runs on it
          Then it exits 0
          And its output warns about "Decisions & Assumptions"
        """
        code, out = validate(self, "base", "spec-legacy")
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"WARN .*Decisions & Assumptions")


class UnchangedBehavior(unittest.TestCase):

    def test_unchanged_behavior_criterion_without_a_scenario(self):
        """
        Scenario: UNCH-02.S1 unchanged-behavior criterion without a Scenario
          Given a native Small spec whose Unchanged Behavior section holds one SHALL CONTINUE TO criterion with no Scenario
          When validate_spec.py runs on that spec
          Then it exits non-zero
          And the output names that criterion's ID
        """
        code, out = validate(self, "base", "spec-unchanged-no-scenario")
        self.assertNotEqual(code, 0, out)
        self.assertRegex(out, r"ERROR .*DEMO-02 has no Scenario")



class TwoScopes(unittest.TestCase):

    def test_a_full_spec_passes_the_spec_gate(self):
        """
        Scenario: SCOPE-01.S1 a Full spec passes the spec gate
          Given a spec.md with a Grilling Record line, the line "**Scope**: Full", an Assumptions section, no Decisions table and no Requirement Traceability table
          When validate_spec.py runs on it
          Then it exits 0 with no error
        """
        code, out = validate(self, "base", "spec-full-new")
        self.assertEqual(code, 0, out)
        self.assertNotIn("ERROR", out)
        self.assertIn("validate_spec: 0 error(s)", out)

    def test_a_spec_with_no_acceptance_criterion_fails_the_spec_gate(self):
        """
        Scenario: SCOPE-01.S4 a spec with no acceptance criterion fails the spec gate
          Given a spec.md with the line "**Scope**: Small", the Problem Statement, Existing Capabilities, Standards and Assumptions sections, and no acceptance criterion with an ID
          When validate_spec.py runs on it
          Then it exits 1
          And its error says that no acceptance criteria with IDs were parsed
        """
        code, out = validate(self, "base", "spec-no-criterion")
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"ERROR no acceptance criteria with IDs parsed")


class SubHeadings(unittest.TestCase):

    def test_a_criterion_under_a_sub_heading_is_checked(self):
        """
        Scenario: LOOP-03.S1 a criterion under a sub-heading is checked
          Given a spec whose Acceptance Criteria section holds a deeper sub-heading, and under it a criterion with no Scenario
          When the spec gate checks the spec
          Then it exits 1 and names that criterion
        """
        code, out = validate(self, "base", "spec-sub-heading")
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"(?m)^  ERROR L\d+: DEMO-01 has no Scenario")


class OldSpecs(unittest.TestCase):

    def test_an_old_spec_still_passes_the_spec_gate(self):
        """
        Scenario: KEEP-02.S1 an old spec still passes the spec gate
          Given a spec.md with the line "**Scope**: Large" and a Requirement Traceability table that has a Status column
          When validate_spec.py runs on it
          Then it exits 0 with no error
        """
        code, out = validate(self, "base")
        self.assertEqual(code, 0, out)
        self.assertNotIn("ERROR", out)
        self.assertIn("validate_spec: 0 error(s)", out)


class ProofLines(unittest.TestCase):

    def test_a_proof_line_that_names_scenarios_fails_the_spec_gate(self):
        """
        Scenario: PROOF-01.S1 a Proof line that names Scenarios fails the spec gate
          Given a spec.md whose criterion DEMO-01 has two Scenarios, DEMO-01.S1 and DEMO-01.S2, and one Proof line that reads "test (DEMO-01.S1); inspect (DEMO-01.S2)"
          When validate_spec.py runs on it
          Then it exits 1
          And its output says to give each fence its own Proof line
        """
        code, out = validate(self, "base", "spec-proof-two-scenarios")
        self.assertEqual(code, 1, out)
        errors = [line for line in out.splitlines() if line.startswith("  ERROR ")]
        self.assertEqual(len(errors), 1, out)
        self.assertRegex(errors[0], r"^  ERROR L\d+: .*give each fence its own Proof line$")

    def test_a_proof_line_with_a_note_and_no_scenario_id_passes(self):
        """
        Scenario: PROOF-01.S2 a Proof line with a note and no Scenario ID passes
          Given a spec.md whose Proof line reads "inspect (no test can exercise a prompt)"
          When validate_spec.py runs on it
          Then it exits 0 with no error
        """
        code, out = validate(self, "base", "spec-proof-note")
        self.assertEqual(code, 0, out)
        self.assertNotIn("ERROR", out)
        self.assertIn("validate_spec: 0 error(s)", out)


if __name__ == "__main__":
    unittest.main()
