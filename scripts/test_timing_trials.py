import io
from pathlib import Path
import unittest

from timing_trials import summarize


class TimingTrials(unittest.TestCase):
    def setUp(self):
        source = Path(__file__).resolve().parents[1] / "assessment/timing-trials.csv"
        self.blank = source.read_text()

    def test_pending_until_five(self):
        self.assertEqual(summarize(io.StringIO(self.blank))["observed"], 0)
        four = self.blank.replace(",,,,,", ",600,no,yes,yes,none", 4)
        self.assertEqual(summarize(io.StringIO(four))["decision"], "pending")
        five = four.replace(",,,,,", ",180,yes,no,no,date")
        report = summarize(io.StringIO(five))
        self.assertEqual((report["successes"], report["assisted"], report["decision"]), (4, 1, "met"))

    def test_evidence_must_be_in_the_same_attempt(self):
        sheet = self.blank.replace(",,,,,", ",500,no,yes,yes,none", 2)
        for row in [",120,yes,yes,yes,other", ",60,no,no,yes,date", ",80,no,yes,no,positions"]:
            sheet = sheet.replace(",,,,,", row, 1)
        report = summarize(io.StringIO(sheet))
        self.assertEqual((report["successes"], report["decision"]), (2, "revise"))

    def test_invalid_rows(self):
        for sheet in [self.blank.replace("5,", "4,"), self.blank.replace("1,", "1,120"),
                      self.blank.replace(",,,,,", ",1,no,no,no,free text", 1)]:
            with self.assertRaises(ValueError):
                summarize(io.StringIO(sheet))
