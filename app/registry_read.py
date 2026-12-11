from uuid import UUID
from app.user_access import can_access
def list_addresses(conn,principal,territory,limit=100,offset=0):
    scope=str(UUID(str(territory)))
    if not can_access(principal,"read",scope): raise PermissionError("Forbidden")
    if not 1<=limit<=500 or offset<0: raise ValueError("Invalid pagination")
    with conn.cursor() as cur:
        cur.execute("""SELECT a.id,a.number,a.suffix,a.status,r.label
        FROM geo.address a JOIN geo.road r ON r.id=a.road_id
        JOIN geo.entrance e ON e.id=a.entrance_id JOIN geo.building b ON b.id=e.building_id
        WHERE r.territory_id=%s AND b.territory_id=%s ORDER BY a.id LIMIT %s OFFSET %s""",(scope,scope,limit,offset))
        return cur.fetchall()
