"""Scenario tests for phase_start.py. Fixtures: tests/fixtures/phase-start/ and the cases laid over it."""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest

import fixtures

SKILL_DIR = os.path.dirname(fixtures.SCRIPTS_DIR)


class PhaseBlock(unittest.TestCase):

    def test_the_block_holds_the_phase_facts(self):
        """
        Scenario: CTX-01.S1 the block holds the phase's facts
          Given a fixture repository with graphify installed, an AGENTS.md, a file docs/research/coding-standards.md, a file docs/adr/0001-postgres.md, an active Grilling Record that binds the project with Areas "src/" and holds D-demo.1 titled "Money is stored as integer cents", and another active record with Areas "docs/" that holds D-other.1
          When the phase-start command runs for the phase specify and the path src/billing/
          Then the output says graphify is installed and the graph was refreshed
          And it names AGENTS.md as a rule file and does not name docs/research/coding-standards.md
          And it holds one line with D-demo.1 and its title, and names the record that holds it
          And it does not hold D-other.1
          And it names docs/adr/ as a legacy decision source
          And it names the skill's directory and the first Piece of Specify
        """
        repo = fixtures.build_repo(self, "phase-start")
        code, out = fixtures.run_script(repo, "phase_start.py", "specify", "--paths", "src/billing/")
        self.assertEqual(code, 0, out)
        lines = out.splitlines()
        self.assertTrue(any(line.startswith("- graphify: installed") and "refreshed" in line for line in lines), out)
        self.assertIn("- Rule files: `AGENTS.md`", lines)
        self.assertNotIn("docs/research/coding-standards.md", out)
        demo = [line for line in lines if "D-demo.1" in line]
        self.assertEqual(len(demo), 1, out)
        self.assertIn("Money is stored as integer cents", demo[0])
        self.assertIn(".specs/decisions/demo.md", demo[0])
        self.assertNotIn("D-other.1", out)
        self.assertIn("- Legacy decision source: `docs/adr/`", lines)
        self.assertIn(f"- spec-driven skill: `{SKILL_DIR}`", lines)
        self.assertIn(f"- Open next: `{SKILL_DIR}/pieces/specify-1-start.md`", lines)


class MissingGraphify(unittest.TestCase):

    def test_missing_graphify_stops_the_phase(self):
        """
        Scenario: CTX-02.S1 missing graphify stops the phase
          Given a fixture repository and a PATH on which graphify is not found
          When the phase-start command runs for the phase specify
          Then its output holds a line that starts with "STOP: graphify is not installed"
          And the output tells the agent to ask the user to install it
          And the exit code is not 0
        """
        repo = fixtures.build_repo(self, "phase-start")
        bin_dir = tempfile.mkdtemp(prefix="path-without-graphify-")
        self.addCleanup(shutil.rmtree, bin_dir, ignore_errors=True)
        os.symlink(shutil.which("git"), os.path.join(bin_dir, "git"))
        r = subprocess.run([sys.executable, os.path.join(fixtures.SCRIPTS_DIR, "phase_start.py"), "specify"],
                           cwd=repo, capture_output=True, text=True, env={**os.environ, "PATH": bin_dir})
        out = r.stdout + r.stderr
        self.assertTrue(any(line.startswith("STOP: graphify is not installed") for line in out.splitlines()), out)
        self.assertIn("ask the user to install it", out)
        self.assertNotEqual(r.returncode, 0, out)


if __name__ == "__main__":
    unittest.main()
