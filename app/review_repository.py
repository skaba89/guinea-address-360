from uuid import uuid4,UUID
from app.municipal_review import decide
def persist_decision(conn,record,principal,decision,reason,now):
    result=decide(record,principal,decision,reason,now)
    with conn.transaction(),conn.cursor() as cur:
        cur.execute("SELECT set_config('ga360.commune_id',%s,true)",(str(UUID(record.commune)),))
        cur.execute("INSERT INTO geo.review_decision(id,address_id,commune_id,submitted_by,reviewer,decision,reason,reviewed_at) VALUES(%s,%s,%s,%s,%s,%s,%s,%s)",(uuid4(),UUID(record.address_id),UUID(record.commune),UUID(record.submitted_by),UUID(principal.user_id),result.state,result.reason,result.reviewed_at))
    return result
