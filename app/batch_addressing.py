from decimal import Decimal
from app.addressing import metric_number,draft_code

def propose_batch(road, entries):
    result=[]
    seen=set()
    ids=set()
    for entry in entries:
        identifier=entry["id"]
        if identifier in ids: raise ValueError("Duplicate entrance")
        ids.add(identifier)
        number=metric_number(Decimal(str(entry["distance_m"])),entry["side"])
        code=draft_code(road,number)
        collision=code in seen
        seen.add(code)
        result.append({"id":identifier,"number":number,"code":code,"official":False,"status":"conflict" if collision else "draft"})
    counts={}
    for row in result: counts[row["code"]]=counts.get(row["code"],0)+1
    for row in result:
        if counts[row["code"]]>1: row["status"]="conflict"
    return result
