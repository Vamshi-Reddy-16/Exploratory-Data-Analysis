import unittest
from outlier_profile import iqr_outliers

class OutlierTests(unittest.TestCase):
    def test_outlier_keeps_source_index(self):
        report = iqr_outliers([1, None, 2, 2, 3, "nan", 100])
        self.assertEqual(report["outliers"], [{"index": 6,"value": 100.0}])
        self.assertEqual(report["count"], 5)
    def test_small_or_constant_sample(self):
        self.assertIsNone(iqr_outliers([None, 1])["lower"])
        self.assertEqual(iqr_outliers([2,2,2])["outliers"], [])
    def test_bad_multiplier(self):
        with self.assertRaises(ValueError):
            iqr_outliers([1,2], -1)
