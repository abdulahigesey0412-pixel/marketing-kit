"""Checks that tools/lines.py reproduces the worked lines in TEST_PROTOCOL.md.

Run from the repository root:
    python3 -m unittest discover -s tools -p "test_*.py"
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import lines  # noqa: E402


class WorkedIntervals(unittest.TestCase):
    """Each case: x, n, lower percent, upper percent, as the protocol prints them."""

    CASES = [
        (6, 12, 25.5, 74.5),    # 1.3 worked go; interviews, costly episode
        (12, 300, 2.2, 7.0),    # paid smoke test and pre sale at 2 percent
        (20, 300, 4.3, 10.1),   # pre sale at a 4 percent need (4.32 to 10.15)
        (3, 12, 8.5, 54.0),     # interviews, commitment
        (2, 12, 3.8, 46.2),     # interviews, a judgement stop
        (6, 30, 9.3, 37.8),     # count check go
        (7, 10, 39.2, 89.4),    # message check go
        (33, 50, 52.1, 77.6),   # frame test go
        (20, 200, 6.5, 15.0),   # free smoke test go
        (5, 100, 1.9, 11.5),    # B2B smoke test, the trade
        (6, 300, 0.8, 4.4),     # pre sale "continue"
        (2, 10, 4.9, 52.2),     # B2B written proposals
        (1, 10, 0.0, 42.9),     # B2B neither
        (10, 100, 5.4, 17.7),   # hand carried launch
        (4, 5, 35.9, 97.5),     # watched use, round two
        (5, 10, 23.8, 76.2),    # first sales conversations
        (9, 30, 16.6, 48.1),    # B2C shoppers
        (8, 40, 10.3, 35.1),    # pilot, week 5
        (16, 30, 36.2, 69.7),   # cohort retention
        (15, 50, 19.1, 43.9),   # return test
        (4, 50, 2.7, 19.5),     # return test, judgement
        (3, 10, 10.6, 60.8),    # closed group seeding; second purchase of 10
        (15, 20, 52.6, 89.0),   # count plan dry run
        (5, 20, 11.0, 47.4),    # count plan dry run, stop
        (3, 30, 2.8, 26.6),     # plan sprint
        (7, 30, 11.6, 41.3),    # plan sprint, more than 10 percent
        (8, 10, 47.8, 95.1),    # renewal readiness B2B
        (20, 40, 35.2, 64.8),   # renewal readiness B2C
    ]

    def test_worked_intervals(self):
        for x, n, lo, hi in self.CASES:
            with self.subTest(x=x, n=n):
                iv = lines.interval(x, n)
                self.assertEqual((iv["lower_pct"], iv["upper_pct"]), (lo, hi))

    def test_seeding(self):
        # 10 against 2: 10 of 12 named, lower bound 53.8 to 96.2
        iv = lines.interval(10, 12)
        self.assertEqual((iv["lower_pct"], iv["upper_pct"]), (53.8, 96.2))

    def test_p_tilde_and_half_width(self):
        iv = lines.interval(6, 12)
        self.assertAlmostEqual(iv["p_tilde"], 0.500)
        self.assertEqual(lines.r(iv["half_width"], 3), 0.245)
        iv = lines.interval(3, 12)
        self.assertEqual(lines.r(iv["p_tilde"], 4), 0.3125)
        self.assertEqual(lines.r(iv["half_width"], 3), 0.227)
        iv = lines.interval(8, 40)
        self.assertEqual(lines.r(iv["p_tilde"], 3), 0.227)
        self.assertEqual(lines.r(iv["half_width"], 3), 0.124)


class Zeros(unittest.TestCase):
    def test_rule_of_three(self):
        self.assertEqual(lines.pct(lines.rule_of_three(40)), 7.5)
        self.assertEqual(lines.pct(lines.rule_of_three(12)), 25.0)
        self.assertEqual(lines.pct(lines.rule_of_three(100)), 3.0)
        self.assertEqual(lines.pct(lines.rule_of_three(10)), 30.0)

    def test_zero_upper_bounds(self):
        for n, hi in [(12, 28.7), (40, 10.7), (300, 1.6), (10, 32.6), (30, 13.8)]:
            with self.subTest(n=n):
                self.assertEqual(lines.interval(0, n)["upper_pct"], hi)

    def test_one_of_300_cannot_stop(self):
        self.assertEqual(lines.interval(1, 300)["upper_pct"], 2.1)


class GoAndStopLines(unittest.TestCase):
    def test_tenth_of_a_point_go(self):
        # 11 of 300 reaches 2.002 percent: a hair above, so the go is 12
        self.assertAlmostEqual(lines.interval(11, 300)["lower_pct_raw"], 2.002, places=3)
        self.assertEqual(lines.go_count(300, 2), 12)

    def test_go_at_four_percent(self):
        self.assertEqual(lines.go_count(300, 4), 20)

    def test_frame_test_next_count_up(self):
        # 32 of 50 gives 50.08, so the next count up
        self.assertEqual(lines.go_count(50, 50), 33)

    def test_stop_lines(self):
        self.assertEqual(lines.stop_count(300, 2), 0)    # upper 1.6
        self.assertEqual(lines.stop_count(300, 4), 4)    # upper 3.54
        self.assertEqual(lines.stop_count(50, 40), 13)   # partner screen, upper 39.7

    def test_no_stop_possible(self):
        # count check: no count of 30 proves the list too thin at 9.3
        self.assertIsNone(lines.stop_count(30, 9.3))

    def test_read(self):
        self.assertEqual(lines.read(12, 300, go=12, stop=0), "GO")
        self.assertEqual(lines.read(0, 300, go=12, stop=0), "STOP")
        self.assertEqual(lines.read(6, 300, go=12, stop=0), "NEITHER")
        self.assertEqual(lines.read(3, 5, go=4, stop=None), "NEITHER")


class TwoArms(unittest.TestCase):
    def test_40_against_20_of_200(self):
        t = lines.two_arms(40, 200, 20, 200)
        self.assertEqual(t["pooled_rate_pct"], 15.0)
        self.assertEqual(t["z"], 2.80)
        self.assertTrue(t["two_arm_go"])

    def test_30_against_20_is_not_a_go(self):
        t = lines.two_arms(30, 200, 20, 200)
        self.assertFalse(t["two_arm_go"])
        self.assertFalse(t["leading_has_40"])

    def test_welcome_email_difference(self):
        # 7.9 percent of 18,159 against 6.5 percent of 4,474: 0.58 to 2.22 points
        t = lines.two_arms(1435, 18159, 291, 4474)
        self.assertAlmostEqual(t["wald_low_points"], 0.6, delta=0.05)
        self.assertAlmostEqual(t["wald_high_points"], 2.2, delta=0.05)


if __name__ == "__main__":
    unittest.main()
