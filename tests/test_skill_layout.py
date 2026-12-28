"""Scenario tests for the word limits and layout of a skills tree (tests/skill_layout.py).

Fixtures: tests/fixtures/layout-*/ hold small skills trees. The tests named
"repository" run the checks on this repository's own skill and agent files.
"""

import os
import unittest

import fixtures
import skill_layout

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class WordLimits(unittest.TestCase):

    def test_the_repository_fits_the_limits(self):
        """
        Scenario: PIECE-01.S1 the repository's skills fit the limits
          Given the skill and agent files of this repository
          When the word-budget test counts the words of every Piece, every Trigger file and every agent file
          Then no Piece and no Trigger file holds more than 1,200 words
          And no file under agents/ holds more than 1,600 words
          And the Pieces and the agent files together hold at most 24,000 words
        """
        self.assertEqual(skill_layout.word_limits(REPO), [])

    def test_a_piece_above_its_limit_fails_the_check(self):
        """
        Scenario: PIECE-01.S2 a Piece above its limit fails the check
          Given a skills tree in which one Piece holds 1,201 words
          When the word-budget check runs on that tree
          Then it fails and names that file with its word count
        """
        tree = fixtures.build_repo(self, "layout-piece-over")
        messages = skill_layout.check(tree)
        self.assertEqual(len(messages), 1, messages)
        self.assertIn("skills/spec-driven/pieces/specify-1-start.md", messages[0])
        self.assertIn("1201 words", messages[0])


class Layout(unittest.TestCase):

    def test_every_piece_hands_off_and_never_points_sideways(self):
        """
        Scenario: PIECE-02.S1 every Piece hands off and never points sideways
          Given the skill and agent files of this repository
          When the layout test reads every Piece
          Then the last non-empty line of each Piece starts with "Next:"
          And every link from a Piece to a Markdown file under skills/ or agents/ points to a Piece named on its "Next:" line or to a Trigger file
        """
        self.assertEqual(skill_layout.handoffs(REPO), [])

    def test_no_file_asks_the_model_to_resolve_the_skill_path(self):
        """
        Scenario: RULE-05.S1 no file asks the model to resolve the skill's path
          Given the skill and agent files of this repository
          When the layout test searches the workflow's skills and the agents
          Then no file holds the text "<skill-dir>"
        """
        self.assertEqual(skill_layout.skill_dir_text(REPO), [])


if __name__ == "__main__":
    unittest.main()
