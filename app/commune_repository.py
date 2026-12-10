from uuid import UUID
from app.user_access import can_access
def list_captures(conn,principal,commune):
    scope=str(UUID(str(commune)))
    if not can_access(principal,"read",scope): raise PermissionError("Forbidden")
    with conn.transaction():
        with conn.cursor() as cur:
            cur.execute("SELECT set_config('ga360.commune_id', %s, true)",(scope,))
            cur.execute("SELECT id, ST_X(position), ST_Y(position) FROM geo.commune_capture ORDER BY id")
            return cur.fetchall()
