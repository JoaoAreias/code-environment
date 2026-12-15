"""Scenario tests for validate_tasks.py. Fixtures: tests/fixtures/tasks-*/ laid over tests/fixtures/base/."""

import unittest

import fixtures


def validate(test, *cases):
    repo = fixtures.build_repo(test, *cases)
    return fixtures.run_script(repo, "validate_tasks.py", "demo", "--root", repo)


class Tickets(unittest.TestCase):

    def test_orphan_task(self):
        """
        Scenario: TKT-03.S1 orphan task
          Given a native tasks.md with tasks T1 and T2 and one Ticket K1 listing only T1
          When validate_tasks.py runs on it
          Then it exits 1
          And its output names T2
        """
        code, out = validate(self, "base", "tasks-orphan")
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"ERROR T2\b.*Ticket")
        self.assertIn("validate_tasks: 1 error(s)", out)

    def test_fix_task_inside_a_fix_ticket(self):
        """
        Scenario: TKT-03.S2 fix task inside a fix ticket
          Given a native tasks.md with Ticket K1 listing T1 and T2
          And an appended fix task "T3: Fix CR1-F1 null total" with a Fixes field, listed in Ticket "K2: Fix CR1" Blocked by K1
          When validate_tasks.py runs on it
          Then it exits 0
        """
        code, out = validate(self, "base", "tasks-fix-ticket")
        self.assertEqual(code, 0, out)

    def test_task_in_two_tickets(self):
        """
        Scenario: TKT-04.S1 task in two tickets
          Given a native tasks.md whose Tickets K1 and K2 both list T2
          When validate_tasks.py runs on it
          Then it exits 1
          And its output names T2, K1 and K2
        """
        code, out = validate(self, "base", "tasks-two-tickets")
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"ERROR T2\b.*\bK1\b.*\bK2\b")
        self.assertIn("validate_tasks: 1 error(s)", out)

    def test_forward_blocking_edge(self):
        """
        Scenario: TKT-05.S1 forward blocking edge
          Given a native tasks.md whose Ticket K1 is Blocked by K2 and K2 is listed after K1
          When validate_tasks.py runs on it
          Then it exits 1
          And its output names K1 and K2
        """
        code, out = validate(self, "base", "tasks-forward-block")
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"ERROR K1\b.*\bK2\b")
        self.assertIn("validate_tasks: 1 error(s)", out)


class LegacyTaskPlans(unittest.TestCase):

    def test_legacy_tasks_only_warn(self):
        """
        Scenario: PLAN-02.S1 legacy tasks only warn
          Given a feature whose spec.md has no Grilling Record line and whose tasks.md has valid tasks and no Tickets section
          When validate_tasks.py runs on it
          Then it exits 0
          And its output warns about "Tickets"
        """
        code, out = validate(self, "base", "spec-legacy", "tasks-no-tickets")
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"WARN .*Tickets")


class TasksWithoutTests(unittest.TestCase):

    def test_tests_none_points_to_scenarios(self):
        """
        Scenario: FIX-31.S1 a Task without tests names no Scenario
          Given a native tasks.md whose Task T2 has Tests: none
          When validate_tasks.py runs on it
          Then it exits 0
          And its output warns that T2 must name no Scenario
        """
        code, out = validate(self, "base")
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"WARN\s+T2: Tests: none - .*names no Scenario")



class NewShape(unittest.TestCase):

    def test_a_task_plan_without_the_diagram_passes(self):
        """
        Scenario: GONE-02.S2 a task plan without the diagram passes the tasks gate
          Given a tasks.md with no Execution Plan section and no "Depends on" field, whose Tasks are listed under their Tickets
          When validate_tasks.py runs on it
          Then it exits 0 with no error
        """
        code, out = validate(self, "base", "tasks-new-shape")
        self.assertEqual(code, 0, out)
        self.assertNotIn("ERROR", out)
        self.assertIn("validate_tasks: 0 error(s)", out)


class OldShape(unittest.TestCase):

    def test_an_old_task_plan_still_passes(self):
        """
        Scenario: KEEP-02.S2 an old task plan still passes the tasks gate
          Given a tasks.md with a "**Status**: Draft" line, a Phase Execution Map and the three check tables of the old template
          When validate_tasks.py runs on it
          Then it exits 0 with no error
        """
        code, out = validate(self, "base", "tasks-old-shape")
        self.assertEqual(code, 0, out)
        self.assertNotIn("ERROR", out)
        self.assertIn("validate_tasks: 0 error(s)", out)


class WhereNamesFiles(unittest.TestCase):

    def test_a_code_file_with_its_test_file_is_not_a_smell(self):
        """
        Scenario: RULE-06.S1 a code file with its test file is not a smell
          Given a tasks.md in which Task T1's Where names src/a.py and tests/test_a.py
          When validate_tasks.py runs on it
          Then it gives no warning about T1's Where
        """
        code, out = validate(self, "base", "tasks-where-test-file")
        self.assertNotRegex(out, r"WARN\s+T1: .*Where")

    def test_two_code_files_still_warn(self):
        """
        Scenario: RULE-06.S2 two code files still warn
          Given a tasks.md in which Task T1's Where names src/a.py and src/b.py
          When validate_tasks.py runs on it
          Then it warns that T1's Where names more than one code file
        """
        code, out = validate(self, "base", "tasks-where-two-code")
        self.assertRegex(out, r"WARN\s+T1: `Where` names more than one code file")


if __name__ == "__main__":
    unittest.main()
