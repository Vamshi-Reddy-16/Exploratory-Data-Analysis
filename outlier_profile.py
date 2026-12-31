"""Identify Tukey-fence outliers on finite, nonmissing values."""
import math
from statistics import quantiles

def iqr_outliers(values, multiplier=1.5):
    if not math.isfinite(multiplier) or multiplier < 0:
        raise ValueError("Multiplier must be finite and nonnegative")
    points = []
    for index, value in enumerate(values):
        try:
            number = float(value)
        except (ValueError, TypeError, OverflowError):
            continue
        if math.isfinite(number):
            points.append((index, number))
    if len(points) < 2:
        return {"count": len(points), "lower": None, "upper": None, "outliers": []}
    q1, _, q3 = quantiles([v for _, v in points], n=4, method="inclusive")
    margin = (q3 - q1) * multiplier
    lower, upper = q1 - margin, q3 + margin
    return {"count": len(points), "lower": lower, "upper": upper,
            "outliers": [{"index": i, "value": v} for i, v in points if v < lower or v > upper]}
