from math import isfinite
def convert(document):
    if document.get("license")!="ODbL" or not document.get("retrieved_at"): raise ValueError("Missing provenance")
    features=[]; rejected=[]
    for item in document["raw"]["elements"]:
        if item.get("type")!="way": continue
        tags=item.get("tags",{}); identifier="way/"+str(item["id"])
        coords=[[p["lon"],p["lat"]] for p in item.get("geometry",[])]
        if any(not all(map(isfinite,p)) or abs(p[0])>180 or abs(p[1])>90 for p in coords): raise ValueError("Invalid coordinates")
        if "building" in tags and len(coords)>=4 and coords[0]==coords[-1]: geom={"type":"Polygon","coordinates":[coords]};kind="building"
        elif "highway" in tags and len(coords)>=2: geom={"type":"LineString","coordinates":coords};kind="road"
        else: rejected.append(identifier);continue
        features.append({"type":"Feature","id":identifier,"geometry":geom,"properties":{"kind":kind,"status":"pending_validation","source":"OpenStreetMap contributors","license":"ODbL"}})
    return {"type":"FeatureCollection","features":features,"provenance":{"retrieved_at":document["retrieved_at"],"bbox":document.get("bbox"),"rejected":rejected}}
