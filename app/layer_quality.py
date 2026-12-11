from math import isfinite
def validate(collection):
    if collection.get("type")!="FeatureCollection": raise ValueError("Invalid collection")
    seen=set();counts={"road":0,"building":0}
    for f in collection["features"]:
        ident=f["id"];kind=f["properties"]["kind"];g=f["geometry"]
        if ident in seen or kind not in counts: raise ValueError("Invalid feature")
        seen.add(ident)
        if kind=="road" and g["type"]=="LineString": rings=[g["coordinates"]]
        elif kind=="building" and g["type"]=="Polygon": rings=g["coordinates"]
        else: raise ValueError("Geometry type mismatch")
        if not rings: raise ValueError("Empty geometry")
        for ring in rings:
            if len(ring)<(4 if kind=="building" else 2) or (kind=="building" and ring[0]!=ring[-1]): raise ValueError("Invalid geometry")
            for p in ring:
                if len(p)!=2 or not all(map(isfinite,p)) or abs(p[0])>180 or abs(p[1])>90: raise ValueError("Invalid coordinate")
        counts[kind]+=1
    return {"counts":counts,"official":False,"status":"pending_spatial_review"}
