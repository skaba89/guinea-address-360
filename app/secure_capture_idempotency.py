from uuid import UUID
from math import isfinite
from app.user_access import can_access
def store(conn,principal,capture_id,lon,lat):
    scope=str(UUID(principal.commune))
    if not can_access(principal,"capture",scope): raise PermissionError("Forbidden")
    if not all(map(isfinite,(lon,lat))) or abs(lon)>180 or abs(lat)>90: raise ValueError("Invalid coordinates")
    with conn.transaction(),conn.cursor() as cur:
        cur.execute("SELECT rolsuper,rolbypassrls FROM pg_roles WHERE rolname=current_user")
        role=cur.fetchone()
        if not role or any(role): raise PermissionError("Unsafe role")
        cur.execute("SELECT set_config('ga360.commune_id',%s,true)",(scope,))
        cur.execute("INSERT INTO geo.commune_capture(id,commune_id,position) VALUES(%s,%s,ST_SetSRID(ST_Point(%s,%s),4326)) ON CONFLICT(id) DO NOTHING RETURNING id",(capture_id,scope,lon,lat))
        if cur.fetchone(): return "created"
        cur.execute("SELECT ST_X(position),ST_Y(position) FROM geo.commune_capture WHERE id=%s AND commune_id=%s",(capture_id,scope))
        row=cur.fetchone()
        if row is None or tuple(row)!=(lon,lat): raise ValueError("Capture conflict")
        return "duplicate"
