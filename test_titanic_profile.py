import unittest
import tempfile
from pathlib import Path
from titanic_profile import report

class TitanicReportTests(unittest.TestCase):
    def test_profile_on_small_csv(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/"t.csv"
            path.write_text("Age,Fare,SibSp,Parch,Sex,Pclass,Embarked\n"
                            "20,30,0,0,male,1,S\n"
                            ",10,1,0,female,2,C\n")
            result = report(path)
            self.assertEqual(result["completeness"]["rows"],2)
            self.assertEqual(result["numeric"]["Age"]["missing"],1)
            self.assertEqual(result["categorical"]["Sex"]["distinct"],2)
