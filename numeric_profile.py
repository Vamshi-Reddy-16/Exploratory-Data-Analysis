"""Describe finite numeric observations; separately count invalid and missing."""
import math
from statistics import mean, median, quantiles, pstdev

def numeric_profile(values):
    valid,missing,invalid=[],0,0
    for value in values:
        if value is None or str(value).strip()=="":
            missing+=1
            continue
        try:
            number=float(value)
            if not math.isfinite(number):
                raise ValueError
        except (ValueError,TypeError,OverflowError):
            invalid+=1
            continue
        valid.append(number)
    result={"count":len(valid),"missing":missing,"invalid":invalid}
    if valid:
        quartiles=quantiles(valid,n=4,method="inclusive") if len(valid)>1 else valid*3
        result.update({"min":min(valid),"max":max(valid),"mean":mean(valid),"median":median(valid),
                       "std_population":pstdev(valid),"q1":quartiles[0],"q3":quartiles[-1]})
    return result
