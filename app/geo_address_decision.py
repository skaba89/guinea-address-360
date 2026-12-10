from decimal import Decimal
from app.addressing import metric_number,draft_code
def propose_from_candidates(candidates,side,ambiguity_m=3):
    rows=sorted(candidates,key=lambda x:Decimal(str(x["offset_m"])))
    if not rows:return {"status":"no_candidate","official":False}
    if len(rows)>1 and Decimal(str(rows[1]["offset_m"]))-Decimal(str(rows[0]["offset_m"]))<=Decimal(str(ambiguity_m)):
        return {"status":"ambiguous","official":False}
    row=rows[0]
    number=metric_number(Decimal(str(row["distance_m"])),side)
    return {"status":"pending_review","code":draft_code(row["road_code"],number),"number":number,"official":False}
