"""Scenario tests for the word limits and layout of a skills tree (tests/skill_layout.py).

Fixtures: tests/fixtures/layout-*/ hold small skills trees.
"""

import unittest

import fixtures
import skill_layout


class WordLimits(unittest.TestCase):

    def test_a_piece_above_its_limit_fails_the_check(self):
        """
        Scenario: PIECE-01.S2 a Piece above its limit fails the check
          Given a skills tree in which one Piece holds 1,101 words
          When the word-budget check runs on that tree
          Then it fails and names that file with its word count
        """
        tree = fixtures.build_repo(self, "layout-piece-over")
        messages = skill_layout.check(tree)
        self.assertEqual(len(messages), 1, messages)
        self.assertIn("skills/spec-driven/pieces/specify-1-start.md", messages[0])
        self.assertIn("1101 words", messages[0])


if __name__ == "__main__":
    unittest.main()
