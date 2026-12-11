from app.geo_pipeline import propose_entrance
def propose_district(conn,territory,entries):
    entries=list(entries)
    if not 1<=len(entries)<=500: raise ValueError("Invalid batch size")
    result=[];seen=set()
    for entrance,side in entries:
        if entrance in seen: raise ValueError("Duplicate entrance")
        seen.add(entrance)
        with conn.cursor() as cur:
            cur.execute("SELECT 1 FROM geo.entrance e JOIN geo.building b ON b.id=e.building_id WHERE e.id=%s AND b.territory_id=%s",(entrance,territory))
            if not cur.fetchone(): raise PermissionError("Outside territory")
        result.append(dict(propose_entrance(conn,entrance,side),entrance_id=str(entrance)))
    counts={}
    for row in result:
        if row.get("code"): counts[row["code"]]=counts.get(row["code"],0)+1
    for row in result:
        if counts.get(row.get("code"),0)>1: row["status"]="conflict"
    return result
