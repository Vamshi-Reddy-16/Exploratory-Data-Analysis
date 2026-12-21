"""Report descriptive Titanic survival rates by class and sex.

Run: python survival_summary.py
Rates are observational, not causal estimates.
"""
import csv
from collections import defaultdict
from pathlib import Path


def summarize(path):
    groups = defaultdict(lambda: [0, 0])
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            if row["Survived"] not in {"0", "1"}:
                continue
            group = (row["Pclass"] or "Unknown", row["Sex"] or "Unknown")
            groups[group][0] += 1
            groups[group][1] += int(row["Survived"])
    return dict(groups)


def main():
    groups = summarize(Path(__file__).with_name("Titanic-Dataset.csv"))
    print(f"{'Class':8} {'Sex':10} {'Count':>8} {'Survived':>8} {'Rate':>8}")
    for (pclass, sex), (count, survived) in sorted(groups.items()):
        print(f"{pclass:8} {sex:10} {count:8} {survived:8} {survived/count:8.1%}")


if __name__ == "__main__":
    main()
