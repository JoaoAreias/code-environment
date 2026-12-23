"""Scenario tests for phase_start.py. Fixtures: tests/fixtures/phase-start/ and the cases laid over it."""

import os
import re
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

    def test_a_draft_records_decisions_are_not_listed_as_binding(self):
        """
        Scenario: CTX-01.S2 a draft record's Decisions are not listed as binding
          Given a fixture repository with an active Grilling Record that binds the project with Areas "src/" and holds D-demo.1, and a draft Grilling Record that binds the project with Areas "src/" and holds D-ledger.1
          When the phase-start command runs for the phase specify and the path src/billing/
          Then the block holds one Binding Decision line with D-demo.1
          And it holds no line with D-ledger.1
        """
        repo = fixtures.build_repo(self, "binding-active-and-draft")
        code, out = fixtures.run_script(repo, "phase_start.py", "specify", "--paths", "src/billing/")
        self.assertEqual(code, 0, out)
        binding = [line for line in out.splitlines() if line.startswith("- Binding Decision")]
        self.assertEqual(binding, ["- Binding Decision: D-demo.1 · Money is stored as integer cents (`.specs/decisions/demo.md`)"], out)
        self.assertNotIn("D-ledger.1", out)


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



class SpecReviewLine(unittest.TestCase):

    def execute(self, *cases):
        repo = fixtures.build_repo(self, "phase-start", "base", *cases)
        code, out = fixtures.run_script(repo, "phase_start.py", "execute", "demo")
        self.assertEqual(code, 0, out)
        return [line for line in out.splitlines() if line.startswith("- Spec Review:")]

    def test_no_spec_review_yet(self):
        """
        Scenario: CTX-03.S1 no Spec Review yet
          Given a fixture repository with a feature demo that has a spec.md and a tasks.md and no spec-review file
          When the phase-start command runs for the phase execute and the feature demo
          Then the block says that demo has no Spec Review yet
        """
        self.assertEqual(self.execute(), ["- Spec Review: none yet for `demo`"])

    def test_a_finding_without_a_disposition(self):
        """
        Scenario: CTX-03.S2 a Finding without a Disposition
          Given a fixture repository where demo's latest spec-review file has Finding SR1-F2 with the Disposition "_(pending)_"
          When the phase-start command runs for the phase execute and the feature demo
          Then the block names that review file and SR1-F2 as pending
        """
        self.assertEqual(self.execute("review-pending"),
                         ["- Spec Review: `.specs/features/demo/spec-review-1.md` · 2 Finding(s) · pending: SR1-F2"])

    def test_every_finding_decided(self):
        """
        Scenario: CTX-03.S3 every Finding decided
          Given a fixture repository where every Finding of demo's latest spec-review file has the Disposition accept or reject
          When the phase-start command runs for the phase execute and the feature demo
          Then the block names that review file and says every Finding has a Disposition
        """
        self.assertEqual(self.execute("review-decided"),
                         ["- Spec Review: `.specs/features/demo/spec-review-1.md` · 2 Finding(s) · every Finding has a Disposition"])


class FeatureRecord(unittest.TestCase):

    def test_a_draft_record_is_named(self):
        """
        Scenario: CTX-04.S1 a draft record is named
          Given a fixture repository where .specs/decisions/draft-demo.md has the header lines "Specs: demo" and "Status: draft" and no row in summary.md
          When the phase-start command runs for the phase specify and the feature demo
          Then the block's Feature record line names .specs/decisions/draft-demo.md
          And it says the record is a draft to resume
        """
        repo = fixtures.build_repo(self, "phase-start", "phase-start-draft")
        code, out = fixtures.run_script(repo, "phase_start.py", "specify", "demo", "--paths", "src/")
        self.assertEqual(code, 0, out)
        record = [line for line in out.splitlines() if line.startswith("- Feature record:")]
        self.assertEqual(record, ["- Feature record: `.specs/decisions/draft-demo.md` (a draft: resume it)"], out)


class LegacySources(unittest.TestCase):

    def test_a_nested_docs_adr_is_listed_only_for_the_paths_it_governs(self):
        """
        Scenario: CTX-05.S1 a nested docs/adr is listed only for the paths it governs
          Given a fixture repository with docs/adr/0001-postgres.md, src/billing/docs/adr/0002-cents.md and tests/fixtures/case/docs/adr/0003-sample.md
          When the phase-start command runs for the phase specify and the path src/billing/
          Then the block names docs/adr/ and src/billing/docs/adr/ as legacy decision sources
          And it does not name tests/fixtures/case/docs/adr/
        """
        repo = fixtures.build_repo(self, "phase-start", "phase-start-nested-adr")
        code, out = fixtures.run_script(repo, "phase_start.py", "specify", "--paths", "src/billing/")
        self.assertEqual(code, 0, out)
        legacy = [line for line in out.splitlines() if line.startswith("- Legacy decision source:")]
        self.assertEqual(legacy, ["- Legacy decision source: `docs/adr/`",
                                  "- Legacy decision source: `src/billing/docs/adr/`"], out)

    def test_a_path_that_contains_a_nested_docs_adrs_folder_lists_it(self):
        """
        Scenario: CTX-05.S2 a path that contains a nested docs/adr's folder lists it
          Given a fixture repository with docs/adr/0001-postgres.md, src/billing/docs/adr/0002-cents.md and tests/fixtures/case/docs/adr/0003-sample.md
          When the phase-start command runs for the phase specify and the path src/
          Then the block names docs/adr/ and src/billing/docs/adr/ as legacy decision sources
          And it does not name tests/fixtures/case/docs/adr/
        """
        repo = fixtures.build_repo(self, "phase-start", "phase-start-nested-adr")
        code, out = fixtures.run_script(repo, "phase_start.py", "specify", "--paths", "src/")
        self.assertEqual(code, 0, out)
        legacy = [line for line in out.splitlines() if line.startswith("- Legacy decision source:")]
        self.assertEqual(legacy, ["- Legacy decision source: `docs/adr/`",
                                  "- Legacy decision source: `src/billing/docs/adr/`"], out)


class OwnDecisions(unittest.TestCase):

    def test_a_features_own_decisions_are_printed_once(self):
        """
        Scenario: CTX-06.S1 a feature's own Decisions are printed once
          Given a fixture repository where feature demo's active Grilling Record binds the project with Areas "src/" and holds D-demo.1 with the Choice "money is stored as integer cents"
          When the phase-start command runs for the phase design and the feature demo
          Then exactly one line of the block holds D-demo.1
          And that line holds its Choice
        """
        repo = fixtures.build_repo(self, "phase-start", "phase-start-own")
        code, out = fixtures.run_script(repo, "phase_start.py", "design", "demo")
        self.assertEqual(code, 0, out)
        demo = [line for line in out.splitlines() if "D-demo.1" in line]
        self.assertEqual(len(demo), 1, out)
        self.assertIn("money is stored as integer cents", demo[0])


class Glossary(unittest.TestCase):

    def test_the_block_prints_the_glossarys_relationships_and_rules(self):
        """
        Scenario: CTX-07.S1 the block prints the glossary's Relationships and Rules
          Given a fixture repository whose CONTEXT.md defines the terms "Order" and "Invoice", one Relationship and two Rules
          When the phase-start command runs for specify with a path in that repository
          Then the block holds one line that names "Order" and "Invoice"
          And one line with the Relationship's text
          And one line for each of the two Rules, with its text
        """
        repo = fixtures.build_repo(self, "phase-start-glossary")
        code, out = fixtures.run_script(repo, "phase_start.py", "specify", "--paths", "src/orders/")
        self.assertEqual(code, 0, out)
        lines = out.splitlines()
        terms = [line for line in lines if "Order" in line and "Invoice" in line]
        self.assertEqual(len(terms), 1, out)
        relationship = [line for line in lines
                        if "A customer places many **Orders**; each **Order** belongs to exactly one customer." in line]
        self.assertEqual(len(relationship), 1, out)
        first_rule = [line for line in lines if "An **Order** total is stored in integer cents." in line]
        second_rule = [line for line in lines if "An **Invoice** is never changed once it is sent." in line]
        self.assertEqual(len(first_rule), 1, out)
        self.assertEqual(len(second_rule), 1, out)
        self.assertEqual(len({relationship[0], first_rule[0], second_rule[0]}), 3, out)

    def test_a_repository_without_a_glossary(self):
        """
        Scenario: CTX-07.S2 a repository without a glossary
          Given a fixture repository with no CONTEXT.md
          When the phase-start command runs for specify
          Then the block holds one line saying that no glossary was found
        """
        repo = fixtures.build_repo(self, "phase-start-no-glossary")
        code, out = fixtures.run_script(repo, "phase_start.py", "specify")
        self.assertEqual(code, 0, out)
        glossary = [line for line in out.splitlines() if line.startswith("- Glossary")]
        self.assertEqual(glossary, ["- Glossary: none found"], out)

    def test_only_the_glossary_that_governs_the_paths_is_printed(self):
        """
        Scenario: CTX-07.S3 only the glossary that governs the paths is printed
          Given a fixture repository with a CONTEXT-MAP.md that points to one CONTEXT.md under src/billing and one under src/shipping, each with a Rule of its own
          When the phase-start command runs for specify with the path src/billing
          Then the block holds the Rule of the billing glossary
          And it does not hold the Rule of the shipping glossary
        """
        repo = fixtures.build_repo(self, "phase-start-context-map")
        code, out = fixtures.run_script(repo, "phase_start.py", "specify", "--paths", "src/billing")
        self.assertEqual(code, 0, out)
        billing = [line for line in out.splitlines()
                   if "An **Invoice** is numbered in the order it is issued, with no gaps." in line]
        self.assertEqual(len(billing), 1, out)
        self.assertNotIn("A **Parcel** weighs at most 30 kg.", out)


# T2's block as tests/fixtures/tasks-first-ticked/ writes it, up to the `---` that ends it.
SECOND_TASK_BLOCK = """#### T2: Mention the rule in the README

**What**: one line pointing at step 3.
**Where**: `README.md`
**Requirement**: none (documentation)

**Done when**:

- [ ] The README points at step 3
- [ ] Gate check passes: build

**Tests**: none (documentation)
**Scenarios**: none - this task writes no tests
**Gate**: build

**Commit**: `docs(demo): point the README at the export rule`"""


class NextTask(unittest.TestCase):

    def test_the_command_prints_the_next_unticked_task(self):
        """
        Scenario: PIECE-03.S2 the command prints the next unticked Task
          Given a fixture repository whose feature demo has a tasks.md in which every box of T1 is ticked and T2 has an unticked box
          When the per-Task command runs for demo
          Then it prints T2's block from tasks.md and the per-Task rules in short
          And it does not print T1's block
        """
        repo = fixtures.build_repo(self, "tasks-first-ticked")
        code, out = fixtures.run_script(repo, "phase_start.py", "task", "demo")
        self.assertEqual(code, 0, out)
        lines = out.splitlines()
        self.assertEqual(lines[0], "## Next Task (demo)", out)
        self.assertEqual(out.count(SECOND_TASK_BLOCK), 1, out)
        self.assertEqual(lines.count("### Rules for this Task"), 1, out)
        self.assertGreater(out.index("### Rules for this Task"), out.index(SECOND_TASK_BLOCK), out)
        rules = [line for line in lines[lines.index("### Rules for this Task") + 1:] if line]
        self.assertGreater(len(rules), 0, out)
        self.assertEqual([line.split(". ")[0] for line in rules], [str(n) for n in range(1, len(rules) + 1)], out)
        self.assertNotIn("#### T1:", out)
        self.assertNotIn("add the rule to step 3.", out)

    def test_with_every_task_ticked_the_command_names_the_piece_that_verifies(self):
        """
        Scenario: PIECE-03.S3 with every Task ticked the command names the Piece that verifies
          Given a fixture repository whose feature demo has a tasks.md in which every box of every Task is ticked
          When the per-Task command runs for demo
          Then it says every Task is ticked
          And it names the Piece that verifies as the one to open next
        """
        repo = fixtures.build_repo(self, "tasks-all-ticked")
        code, out = fixtures.run_script(repo, "phase_start.py", "task", "demo")
        self.assertEqual(code, 0, out)
        lines = out.splitlines()
        self.assertEqual(lines.count("Every Task is ticked."), 1, out)
        self.assertEqual([line for line in lines if line.startswith("- Open next:")],
                         [f"- Open next: `{SKILL_DIR}/pieces/execute-3-verify.md`"], out)


BILLING_TESTS = ["tests/billing/test_credit_note.py", "tests/billing/test_discount.py",
                 "tests/billing/test_refund.py", "tests/billing/test_tax.py"]


class ReadFirst(unittest.TestCase):

    def read_lines(self, repo):
        code, out = fixtures.run_script(repo, "phase_start.py", "task", "demo")
        self.assertEqual(code, 0, out)
        lines = out.splitlines()
        return ([line for line in lines if line.startswith("- Rule files:")],
                [line for line in lines if line.startswith("- Nearest tests:")], out)

    def test_the_block_names_what_to_read_first(self):
        """
        Scenario: CTX-08.S1 the block names what to read first
          Given a fixture repository with an AGENTS.md, a folder tests/billing holding four test files besides test_invoice.py, and a feature demo whose next Task names src/billing/invoice.py and tests/billing/test_invoice.py in its Where
          When the per-Task command runs for demo
          Then it prints a line that names AGENTS.md as a rule file
          And a line that names three of those four test files, and not test_invoice.py
        """
        repo = fixtures.build_repo(self, "task-rule-file-and-billing-tests")
        rules, nearest, out = self.read_lines(repo)
        self.assertEqual(rules, ["- Rule files: `AGENTS.md`"], out)
        self.assertEqual(len(nearest), 1, out)
        named = re.findall(r"`([^`]+)`", nearest[0])
        self.assertEqual(nearest[0], "- Nearest tests: " + ", ".join(f"`{name}`" for name in named), out)
        self.assertEqual(len(set(named)), 3, out)
        self.assertLessEqual(set(named), set(BILLING_TESTS), out)
        self.assertNotIn("tests/billing/test_invoice.py", named, out)

    def test_nothing_to_read(self):
        """
        Scenario: CTX-08.S2 nothing to read
          Given a fixture repository with no rule file and no test file, and a feature demo with an unticked Task
          When the per-Task command runs for demo
          Then its rule-files line and its nearest-tests line each say that none was found
        """
        repo = fixtures.build_repo(self, "task-no-rule-file-no-test")
        rules, nearest, out = self.read_lines(repo)
        self.assertEqual(rules, ["- Rule files: none found"], out)
        self.assertEqual(nearest, ["- Nearest tests: none found"], out)

    def test_a_code_file_with_no_tests_in_its_own_folder(self):
        """
        Scenario: CTX-08.S3 a code file with no tests in its own folder
          Given a fixture repository whose only tests are tests/billing/test_tax.py and tests/shipping/test_route.py, and a feature demo whose next Task names src/billing/invoice.py and a new tests/invoices/test_invoice.py in its Where
          When the per-Task command runs for demo
          Then its nearest-tests line names tests/billing/test_tax.py and not tests/shipping/test_route.py
        """
        repo = fixtures.build_repo(self, "task-tests-in-other-folders")
        _, nearest, out = self.read_lines(repo)
        self.assertEqual(nearest, ["- Nearest tests: `tests/billing/test_tax.py`"], out)


INTERFACE_FILE = ("- Interface file (a business rule never lives in one, "
                  "and keeping one there is never offered as an option): ")


class InterfaceFiles(unittest.TestCase):

    def interface_lines(self, repo, *paths):
        code, out = fixtures.run_script(repo, "phase_start.py", "design", "--paths", *paths)
        self.assertEqual(code, 0, out)
        return [line for line in out.splitlines() if line.startswith("- Interface file")], out

    def test_the_design_block_lists_the_interface_files(self):
        """
        Scenario: CTX-09.S1 the design block lists the Interface files
          Given a fixture repository whose src/app/api.py imports fastapi
          When the phase-start command runs for the phase design and the path src/app/
          Then the block holds one Interface file line that names src/app/api.py and fastapi
        """
        repo = fixtures.build_repo(self, "interface-python-route")
        lines, out = self.interface_lines(repo, "src/app/")
        self.assertEqual(lines, [INTERFACE_FILE + "`src/app/api.py` (fastapi)"], out)

    def test_no_interface_file_under_the_paths(self):
        """
        Scenario: CTX-09.S2 no Interface file under the paths
          Given a fixture repository whose src/app/orders.py imports no library that marks an Interface file
          When the phase-start command runs for the phase design and the path src/app/
          Then the block holds one line that says no Interface file was found in the paths
        """
        repo = fixtures.build_repo(self, "plain-python-module")
        lines, out = self.interface_lines(repo, "src/app/")
        self.assertEqual(lines, ["- Interface files: none found in the paths"], out)

    def test_a_test_file_is_not_listed(self):
        """
        Scenario: CTX-09.S3 a test file is not listed
          Given a fixture repository whose tests/test_api.py imports fastapi and whose src/app/orders.py imports no library that marks an Interface file
          When the phase-start command runs for the phase design and the paths src/app/ and tests/
          Then the block holds no Interface file line that names tests/test_api.py
        """
        repo = fixtures.build_repo(self, "plain-python-module", "fastapi-test-file")
        lines, out = self.interface_lines(repo, "src/app/", "tests/")
        self.assertEqual(lines, ["- Interface files: none found in the paths"], out)

    def test_an_import_inside_a_go_import_block(self):
        """
        Scenario: CTX-09.S4 an import inside a Go import block
          Given a fixture repository whose src/app/handler.go imports "fmt" and "net/http" inside one import block
          When the phase-start command runs for the phase design and the path src/app/
          Then the block holds one Interface file line that names src/app/handler.go and net/http
        """
        repo = fixtures.build_repo(self, "interface-go-import-block")
        lines, out = self.interface_lines(repo, "src/app/")
        self.assertEqual(lines, [INTERFACE_FILE + "`src/app/handler.go` (net/http)"], out)

    def test_a_typescript_import(self):
        """
        Scenario: CTX-09.S5 a TypeScript import
          Given a fixture repository whose src/app/routes.ts holds the line import express from "express"
          When the phase-start command runs for the phase design and the path src/app/
          Then the block holds one Interface file line that names src/app/routes.ts and express
        """
        repo = fixtures.build_repo(self, "interface-typescript-import")
        lines, out = self.interface_lines(repo, "src/app/")
        self.assertEqual(lines, [INTERFACE_FILE + "`src/app/routes.ts` (express)"], out)


class WaitingPoints(unittest.TestCase):

    def test_the_boundaries_command_prints_the_waiting_points(self):
        """
        Scenario: CTX-10.S1 the boundaries command prints the Waiting points
          Given a fixture repository whose src/app/page.js awaits a fetch on its line 2
          When the phase-start command runs for boundaries and the path src/app/
          Then the output holds one Waiting point line that names src/app/page.js:2
        """
        repo = fixtures.build_repo(self, "waiting-page-script")
        code, out = fixtures.run_script(repo, "phase_start.py", "boundaries", "--paths", "src/app/")
        self.assertEqual(code, 0, out)
        self.assertEqual(out.splitlines(), ["## Boundaries (no feature)", "",
                                            '- Waiting point: `src/app/page.js:2` const answer = await fetch("/orders");'])

    def test_no_waiting_point_under_the_paths(self):
        """
        Scenario: CTX-10.S2 no Waiting point under the paths
          Given a fixture repository whose src/app/orders.py waits for nothing
          When the phase-start command runs for boundaries and the path src/app/orders.py
          Then the output holds one line that says no Waiting point was found in the paths
        """
        repo = fixtures.build_repo(self, "plain-python-module")
        code, out = fixtures.run_script(repo, "phase_start.py", "boundaries", "--paths", "src/app/orders.py")
        self.assertEqual(code, 0, out)
        self.assertEqual(out.splitlines(), ["## Boundaries (no feature)", "", "- Waiting points: none found in the paths"])

    def test_more_waiting_points_than_the_list_shows(self):
        """
        Scenario: CTX-10.S3 more Waiting points than the list shows
          Given a fixture repository whose src/app/many.js holds 32 lines that each await a call
          When the phase-start command runs for boundaries and the path src/app/many.js
          Then the output holds 30 Waiting point lines and one line that says 2 more are not shown
        """
        repo = fixtures.build_repo(self, "waiting-many-calls")
        code, out = fixtures.run_script(repo, "phase_start.py", "boundaries", "--paths", "src/app/many.js")
        self.assertEqual(code, 0, out)
        shown = [f"- Waiting point: `src/app/many.js:{n}` await save({n});" for n in range(1, 31)]
        self.assertEqual(out.splitlines(), ["## Boundaries (no feature)", ""] + shown + ["- Waiting points: 2 more not shown"])


class RepeatedPathsFlag(unittest.TestCase):

    def test_a_repeated_paths_flag_keeps_every_path(self):
        """
        Scenario: CTX-11.S1 a repeated paths flag keeps every path
          Given a fixture repository whose src/app/page.js awaits a fetch on its line 2 and whose src/app/list.js awaits a fetch on its line 2
          When the phase-start command runs for boundaries with "--paths src/app/page.js --paths src/app/list.js"
          Then the output holds the Waiting point line of src/app/page.js
          And it holds the Waiting point line of src/app/list.js
        """
        repo = fixtures.build_repo(self, "waiting-page-script", "waiting-list-script")
        code, out = fixtures.run_script(repo, "phase_start.py", "boundaries",
                                        "--paths", "src/app/page.js", "--paths", "src/app/list.js")
        self.assertEqual(code, 0, out)
        waiting = [line for line in out.splitlines() if line.startswith("- Waiting point")]
        self.assertCountEqual(waiting, ['- Waiting point: `src/app/page.js:2` const answer = await fetch("/orders");',
                                        '- Waiting point: `src/app/list.js:2` const answer = await fetch("/lists");'], out)


if __name__ == "__main__":
    unittest.main()
