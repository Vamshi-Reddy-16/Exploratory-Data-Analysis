"""Pearson correlation of finite paired observations."""
import math
from statistics import correlation

def pearson_pairs(left,right):
    left,right=list(left),list(right)
    if len(left)!=len(right):
        raise ValueError("Inputs must have equal lengths")
    pairs=[]
    for a,b in zip(left,right):
        try:
            a,b=float(a),float(b)
        except (ValueError,TypeError,OverflowError):
            continue
        if math.isfinite(a) and math.isfinite(b):
            pairs.append((a,b))
    if len(pairs)<2:
        return {"count":len(pairs),"correlation":None}
    a,b=zip(*pairs)
    value=correlation(a,b) if len(set(a))>1 and len(set(b))>1 else None
    return {"count":len(pairs),"correlation":value}
