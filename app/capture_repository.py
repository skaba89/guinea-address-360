from uuid import UUID
from math import isfinite

def store_capture(conn, capture_id: UUID, lon: float, lat: float) -> bool:
    if not all(map(isfinite,(lon,lat))) or not (-180 <= lon <= 180 and -90 <= lat <= 90):
        raise ValueError("Invalid coordinates")
    with conn.cursor() as cur:
        cur.execute("INSERT INTO geo.demo_capture(id,position) VALUES (%s,ST_SetSRID(ST_Point(%s,%s),4326)) ON CONFLICT(id) DO NOTHING RETURNING id",(capture_id,lon,lat))
        if cur.fetchone():
            return True
        cur.execute("SELECT ST_X(position),ST_Y(position) FROM geo.demo_capture WHERE id=%s",(capture_id,))
        if cur.fetchone() != (lon,lat):
            raise ValueError("Capture ID reused with different coordinates")
        return False
