from math import isfinite
def import_features(data, source_date):
    if data.get("type")!="FeatureCollection" or not source_date:
        raise ValueError("Invalid source")
    result=[]
    for f in data["features"]:
        g=f.get("geometry") or {}
        if g.get("type") not in {"LineString","Polygon","MultiPolygon"}: continue
        if not f.get("id"): raise ValueError("Missing source ID")
        result.append({"type":"Feature","id":str(f["id"]),"geometry":g,"properties":{"source":"OpenStreetMap","license":"ODbL","source_date":source_date,"status":"pending_validation"}})
    return {"type":"FeatureCollection","features":result}
