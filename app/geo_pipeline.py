from app.overpass_convert import convert
from app.geo_address_decision import propose_from_candidates
from math import isfinite
def prepare_layers(document):
    collection=convert(document)
    ids=set()
    for feature in collection["features"]:
        if feature["id"] in ids: raise ValueError("Duplicate source ID")
        ids.add(feature["id"])
    return collection
def propose_entrance(conn,entrance_id,side):
    with conn.cursor() as cur:
        cur.execute("""SELECT r.id, p.distance_m, c.distance_m
          FROM geo.road_candidates(%s,50) c
          JOIN geo.road r ON r.id=c.road_id
          JOIN geo.entrance e ON e.id=%s
          CROSS JOIN LATERAL geo.metric_projection(r.centerline,e.position) p""",(entrance_id,entrance_id))
        rows=cur.fetchall()
    return propose_from_candidates([{"road_code":str(row[0]).upper(),"distance_m":row[1],"offset_m":row[2]} for row in rows],side)
