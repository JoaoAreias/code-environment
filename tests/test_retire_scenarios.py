"""Scenario tests for retire_scenarios.py. Fixtures: tests/fixtures/retire-ids/, retire-unproven/ and retire-note-follows/."""

import os
import re
import unittest

import fixtures

SPEC = os.path.join(".specs", "features", "alpha", "spec.md")
REASON = "beta's report replaces the alpha report"


def spec_lines(repo):
    with open(os.path.join(repo, SPEC), encoding="utf-8") as f:
        return f.read().split("\n")


class RetireScenarios(unittest.TestCase):

    def assert_only_retired(self, before, after, sid):
        """`after` is `before` with the Proof line of `sid` set to retired and followed by a Changed line that names beta and the reason."""
        start = next(i for i, line in enumerate(before) if sid + " " in line)
        proof = next(i for i in range(start, len(before)) if before[i].strip().startswith("**Proof**:"))
        self.assertEqual(after[proof], "   **Proof**: retired", after)
        self.assertEqual(after[proof + 1], "", after)
        self.assertRegex(after[proof + 2], r"^   \*\*Changed\*\*: \d{4}-\d{2}-\d{2} by beta: .*" + re.escape(REASON) + "$")
        self.assertEqual(after[:proof] + after[proof + 3:], before[:proof] + before[proof + 1:])

    def test_the_listed_scenarios_are_retired(self):
        """
        Scenario: LOOP-01.S1 the listed Scenarios are retired
          Given a fixture repository whose feature alpha owns the test Scenarios ALPHA-01.S1 and ALPHA-01.S2
          When the retire command runs for alpha, by beta, with a reason and the ID ALPHA-01.S1
          Then ALPHA-01.S1 carries the proof type retired and a Changed line that names beta and the reason
          And its Given, When and Then are unchanged
          And ALPHA-01.S2 is unchanged
        """
        repo = fixtures.build_repo(self, "retire-ids")
        before = spec_lines(repo)
        code, out = fixtures.run_script(repo, "retire_scenarios.py", "alpha", "--by", "beta", "--reason", REASON,
                                        "--ids", "ALPHA-01.S1")
        self.assertEqual(code, 0, out)
        self.assert_only_retired(before, spec_lines(repo), "ALPHA-01.S1")

    def test_only_the_unproven_scenarios_are_retired(self):
        """
        Scenario: LOOP-01.S2 only the unproven Scenarios are retired
          Given a fixture repository whose feature alpha owns ALPHA-01.S1, which a test proves, ALPHA-01.S2, which no test claims, ALPHA-02.S1, an inspect Scenario with no row in a report, and ALPHA-03.S1, which two tests claim
          When the retire command runs for alpha, by beta, with a reason, for every unproven Scenario
          Then ALPHA-01.S2 carries the proof type retired
          And ALPHA-01.S1, ALPHA-02.S1 and ALPHA-03.S1 are unchanged
        """
        repo = fixtures.build_repo(self, "retire-unproven")
        before = spec_lines(repo)
        code, out = fixtures.run_script(repo, "retire_scenarios.py", "alpha", "--by", "beta", "--reason", REASON,
                                        "--unproven")
        self.assertEqual(code, 0, out)
        self.assert_only_retired(before, spec_lines(repo), "ALPHA-01.S2")

    def test_a_note_after_a_retired_scenario_stays_apart(self):
        """
        Scenario: LOOP-01.S3 a note after a retired Scenario stays apart
          Given a fixture spec in which a Superseded note follows the Scenario ALPHA-01.S1 directly
          When the retire command retires ALPHA-01.S1
          Then a blank line stands between the Scenario's Changed line and the Superseded note
        """
        repo = fixtures.build_repo(self, "retire-note-follows")
        code, out = fixtures.run_script(repo, "retire_scenarios.py", "alpha", "--by", "beta", "--reason", REASON,
                                        "--ids", "ALPHA-01.S1")
        self.assertEqual(code, 0, out)
        after = spec_lines(repo)
        changed = [i for i, line in enumerate(after) if line.strip().startswith("**Changed**:")]
        self.assertEqual(len(changed), 1, after)
        self.assertEqual(after[changed[0] + 1:changed[0] + 3],
                         ["", "   **Superseded**: by beta, whose report lists the open reviews by owner."], after)


if __name__ == "__main__":
    unittest.main()
