"""Generate a reproducible descriptive JSON report without notebooks."""
import argparse
import csv
import json
from pathlib import Path
from csv_profile import profile_csv
from numeric_profile import numeric_profile
from categorical_profile import categorical_profile
from outlier_profile import iqr_outliers

def report(path):
    completeness = profile_csv(path)
    with open(path, encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        numeric = ("Age", "Fare", "SibSp", "Parch")
        categorical = ("Sex", "Pclass", "Embarked")
        if not set(numeric + categorical).issubset(reader.fieldnames):
            raise ValueError("Missing Titanic profile columns")
        rows = list(reader)
    return {"completeness": completeness,
            "numeric": {key: numeric_profile(row[key] for row in rows) for key in numeric},
            "categorical": {key: categorical_profile(row[key] for row in rows) for key in categorical},
            "outliers": {key: iqr_outliers(row[key] for row in rows) for key in ("Age", "Fare")}}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(__file__).with_name("Titanic-Dataset.csv"))
    args = parser.parse_args()
    try:
        print(json.dumps(report(args.data), indent=2, allow_nan=False))
    except (OSError, ValueError) as error:
        parser.error(str(error))

if __name__ == "__main__":
    main()
