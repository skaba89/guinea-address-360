from uuid import UUID
from math import isfinite
from app.user_access import can_access
def write_capture(conn,principal,commune,capture_id,lon,lat):
    scope=str(UUID(str(commune)))
    if not can_access(principal,"capture",scope): raise PermissionError("Forbidden")
    if not all(map(isfinite,(lon,lat))) or abs(lon)>180 or abs(lat)>90: raise ValueError("Invalid coordinates")
    with conn.transaction(),conn.cursor() as cur:
        cur.execute("SELECT current_user, rolsuper, rolbypassrls FROM pg_roles WHERE rolname=current_user")
        role=cur.fetchone()
        if not role or role[1] or role[2]: raise PermissionError("Unsafe database role")
        cur.execute("SELECT set_config('ga360.commune_id', %s, true)",(scope,))
        cur.execute("INSERT INTO geo.commune_capture(id,commune_id,position) VALUES(%s,%s,ST_SetSRID(ST_Point(%s,%s),4326))",(UUID(str(capture_id)),scope,lon,lat))
