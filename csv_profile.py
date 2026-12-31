"""Summarize raw CSV completeness without modifying data."""
import csv

def profile_csv(path):
    with open(path,encoding="utf-8-sig",newline="") as source:
        reader=csv.DictReader(source)
        fields=reader.fieldnames or []
        if not fields or any(not field.strip() for field in fields) or len({f.strip() for f in fields})!=len(fields):
            raise ValueError("Require unique CSV column names")
        stats={key:{"missing":0,"values":set()} for key in fields}
        count=0
        for row in reader:
            if None in row or any(row[key] is None for key in fields):
                raise ValueError("CSV row width mismatch")
            count+=1
            for key in fields:
                value=row[key].strip()
                if not value:
                    stats[key]["missing"]+=1
                else:
                    stats[key]["values"].add(value)
    return {"rows":count,"columns":[{"name":key,"missing":item["missing"],
            "missing_rate":item["missing"]/count if count else None,
            "unique_nonempty":len(item["values"])} for key,item in stats.items()]}
