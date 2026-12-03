import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import decaycurve

class DecayCurveTests(unittest.TestCase):
    def test_half_life_halves_rank(self):
        self.assertAlmostEqual(decaycurve.rank(8, 3, 3), 4)

    def test_zero_days_keeps_base(self):
        self.assertEqual(decaycurve.rank(8, 0, 3), 8)

    def test_curve_length(self):
        points = decaycurve.curve(8, 4, 3)
        self.assertEqual([point["day"] for point in points], [0, 1, 2])
        self.assertAlmostEqual(points[0]["rank"], 8)

    def test_non_positive_half_life_rejected(self):
        with self.assertRaises(ValueError):
            decaycurve.rank(1, 1, 0)

if __name__ == "__main__":
    unittest.main()
