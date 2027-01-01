import unittest
from datetime import datetime, timedelta

from ics_focus_audit.__main__ import analyze, markdown


def meeting(minutes):
    start = datetime(2026, 1, 1, 9) + timedelta(minutes=minutes)
    return {"start": start, "end": start + timedelta(minutes=30)}


class StreakTests(unittest.TestCase):
    def test_runs_are_counted_once_and_ten_minutes_breaks_a_run(self):
        result = analyze([meeting(i) for i in (69, 0, 30, 109, 140)])
        self.assertEqual(result["streaks"], 2)
        self.assertIn("Back-to-back streaks", markdown(result))

    def test_do_not_join_days_or_count_overlaps(self):
        self.assertEqual(analyze([])["streaks"], 0)
        self.assertEqual(analyze([meeting(0), meeting(20)])["streaks"], 0)
        self.assertEqual(analyze([meeting(870), meeting(900)])["streaks"], 0)
