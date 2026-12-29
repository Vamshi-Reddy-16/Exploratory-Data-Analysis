"""Summarize category frequencies with stable tie breaking."""
from collections import Counter

def categorical_profile(values, limit=10):
    if type(limit) is not int or limit<1:
        raise ValueError("limit must be a positive integer")
    counts=Counter()
    missing=0
    for value in values:
        if value is None or str(value).strip()=="":
            missing+=1
        else:
            counts[str(value).strip()]+=1
    total=sum(counts.values())
    ranked=sorted(counts.items(),key=lambda item:(-item[1],item[0]))[:limit]
    return {"nonempty":total,"missing":missing,"distinct":len(counts),
            "categories":[{"value":v,"count":n,"share_nonempty":n/total} for v,n in ranked],
            "other_count":total-sum(n for _,n in ranked)}
