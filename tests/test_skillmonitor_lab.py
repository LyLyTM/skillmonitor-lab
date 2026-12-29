import os
import sys
import unittest
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from skillmonitor_lab import core


class TestSkillMonitorLab(unittest.TestCase):
    def test_monitor_share(self):
        self.assertEqual(core.monitor_share_of_agent(), Fraction(1, 15))

    def test_gain_ratio(self):
        self.assertEqual(core.gain_ratio(), Fraction(94, 31))
        self.assertAlmostEqual(float(core.gain_ratio()), 3.0323, places=4)

    def test_baseline_ceilings(self):
        self.assertAlmostEqual(
            float(core.baseline_ceiling(core.REL_GAIN_QWEN)), 91.41, places=2)
        self.assertAlmostEqual(
            float(core.baseline_ceiling(core.REL_GAIN_DEEPSEEK)), 96.99, places=2)

    def test_pp_from_relative_toy(self):
        self.assertEqual(
            core.pp_from_relative(Fraction(50), core.REL_GAIN_QWEN),
            Fraction(47, 10))
        self.assertEqual(
            core.pp_from_relative(Fraction(30), core.REL_GAIN_DEEPSEEK),
            Fraction(93, 100))

    def test_remaining_ranges(self):
        self.assertEqual(core.remaining(core.TOKEN_SAVING),
                         (Fraction(65, 100), Fraction(78, 100)))
        self.assertEqual(core.remaining(core.TIME_SAVING),
                         (Fraction(41, 100), Fraction(52, 100)))

    def test_time_per_token_bounds(self):
        lo, hi = core.time_per_token_bounds()
        self.assertEqual(lo, Fraction(41, 78))
        self.assertEqual(hi, Fraction(4, 5))

    def test_completion_per_token_factor(self):
        lo, hi = core.completion_per_token_factor(Fraction(50))
        self.assertAlmostEqual(float(lo), 1.4026, places=4)
        self.assertAlmostEqual(float(hi), 1.6831, places=4)

    def test_macro_totals(self):
        self.assertEqual(core.macro_total_if_averaged(core.REL_GAIN_QWEN),
                         Fraction(188, 5))
        self.assertEqual(core.macro_total_if_averaged(core.REL_GAIN_DEEPSEEK),
                         Fraction(62, 5))

    def test_rounding_intervals(self):
        lo, hi = core.rounding_interval(Fraction(470, 100), 2)
        self.assertEqual((lo, hi), (Fraction(939, 200), Fraction(941, 200)))
        lo, hi = core.rounding_interval(Fraction(94, 10), 1)
        self.assertEqual((lo, hi), (Fraction(187, 20), Fraction(189, 20)))

    def test_saving_range_widths_and_ratios(self):
        self.assertEqual(core.saving_range_width(core.TOKEN_SAVING),
                         Fraction(13, 100))
        self.assertEqual(core.saving_range_width(core.TIME_SAVING),
                         Fraction(11, 100))
        self.assertEqual(core.saving_range_ratio(core.TOKEN_SAVING),
                         Fraction(35, 22))
        self.assertEqual(core.saving_range_ratio(core.TIME_SAVING),
                         Fraction(59, 48))

    def test_coincidence_baseline(self):
        self.assertEqual(core.coincidence_baseline(), Fraction(50))

    def test_benchmark_count(self):
        self.assertEqual(len(core.BENCHMARKS), 4)


if __name__ == "__main__":
    unittest.main()
