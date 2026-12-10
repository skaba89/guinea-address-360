from datetime import datetime,timezone
from uuid import UUID
from app.municipal_review import Review
from app.review_repository import persist_decision
from app.user_access import can_access
def review_address(conn,principal,address_id,decision,reason):
    scope=str(UUID(principal.commune))
    if not can_access(principal,"review",scope): raise PermissionError("Forbidden")
    with conn.transaction(),conn.cursor() as cur:
        cur.execute("SELECT set_config('ga360.commune_id',%s,true)",(scope,))
        cur.execute("SELECT address_id,commune_id,submitted_by FROM geo.review_submission WHERE address_id=%s AND commune_id=%s FOR UPDATE",(UUID(str(address_id)),scope))
        row=cur.fetchone()
        if not row: raise LookupError("Unknown submission")
        record=Review(str(row[0]),str(row[1]),str(row[2]))
        return persist_decision(conn,record,principal,decision,reason,datetime.now(timezone.utc))
