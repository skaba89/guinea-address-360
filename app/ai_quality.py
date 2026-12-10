from math import isfinite
def quality_input(candidate):
    lon,lat=candidate["lon"],candidate["lat"]
    if not all(map(isfinite,(lon,lat))) or abs(lon)>180 or abs(lat)>90: raise ValueError("Invalid coordinates")
    if candidate.get("synthetic") is not True: raise ValueError("Synthetic REC only")
    return {"task":"address_quality","coordinates":[lon,lat],"official":False}
def interpret(response):
    if response.get("status") not in {"review","unknown"}: return {"status":"review","official":False}
    return {"status":response["status"],"official":False}
