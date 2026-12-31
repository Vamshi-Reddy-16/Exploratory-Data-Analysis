import tempfile
import unittest
from pathlib import Path
from csv_profile import profile_csv
from numeric_profile import numeric_profile
from categorical_profile import categorical_profile
from correlation import pearson_pairs

class EDATests(unittest.TestCase):
    def test_csv(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/"data.csv"
            path.write_text("a,b\n1,x\n, x\n",encoding="utf-8")
            report=profile_csv(path)
            self.assertEqual(report["columns"][0]["missing_rate"],0.5)
            self.assertEqual(report["columns"][1]["unique_nonempty"],1)
    def test_invalid_csv_headers_and_widths(self):
        for content in ("a, a\n1,2\n", "a,\n1,2\n", "a,b\n1\n", "a,b\n1,2,3\n"):
            with self.subTest(content=content), tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / "bad.csv"
                path.write_text(content, encoding="utf-8")
                with self.assertRaises(ValueError):
                    profile_csv(path)
    def test_numeric(self):
        result=numeric_profile(["1","3","",None,"nan","bad"])
        self.assertEqual((result["count"],result["missing"],result["invalid"],result["mean"]),(2,2,2,2))
    def test_categorical(self):
        result=categorical_profile(["b","a","a","",None],1)
        self.assertEqual(result["categories"][0]["value"],"a")
        self.assertEqual(result["other_count"],1)
    def test_correlation(self):
        self.assertAlmostEqual(pearson_pairs([1,2,None,3],[2,4,7,6])["correlation"],1)
        self.assertIsNone(pearson_pairs([1,1],[1,2])["correlation"])

if __name__=="__main__":
    unittest.main()
