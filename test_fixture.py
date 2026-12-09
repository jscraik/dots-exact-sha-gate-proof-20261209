from pathlib import Path
import unittest


class FixtureSuite(unittest.TestCase):
    def test_expected_value(self):
        directory = Path(__file__).parent
        self.assertEqual((directory / "value.txt").read_text().strip(), "accepted")

    def test_nonempty_candidate_label(self):
        directory = Path(__file__).parent
        self.assertTrue((directory / "fixture-label.txt").read_text().strip())
