from math import radians,sin,cos,asin,sqrt,isfinite

def distance_m(a,b):
    for lon,lat in (a,b):
        if not all(map(isfinite,(lon,lat))) or abs(lon)>180 or abs(lat)>90: raise ValueError("Invalid coordinates")
    lon1,lat1=map(radians,a);lon2,lat2=map(radians,b)
    h=sin((lat2-lat1)/2)**2+cos(lat1)*cos(lat2)*sin((lon2-lon1)/2)**2
    return 12742000*asin(sqrt(max(0,min(1,h))))

def nearby(origin, points, radius_m=1000):
    if not isfinite(radius_m) or not 0<=radius_m<=100000: raise ValueError("Invalid radius")
    rows=[{"id":p["id"],"distance_m":distance_m(origin,p["coordinates"])} for p in points]
    return sorted((r for r in rows if r["distance_m"]<=radius_m),key=lambda r:(r["distance_m"],r["id"]))
