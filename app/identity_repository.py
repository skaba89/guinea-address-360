from datetime import datetime,timezone
from hashlib import sha256
from app.accounts import Account,authenticate
from app.user_access import Principal
from app.session_core import issue

def login(conn,username,password):
    with conn.transaction(),conn.cursor() as cur:
        cur.execute("SELECT id,role,commune_id,active,password_digest FROM identity.account WHERE login=%s",(username,))
        r=cur.fetchone()
        if not r: return None
        principal=authenticate(Account(Principal(str(r[0]),r[1],str(r[2]),r[3]),r[4]),password)
        if principal is None: return None
        token,session=issue(principal.user_id,datetime.now(timezone.utc))
        cur.execute("INSERT INTO identity.session(digest,user_id,expires_at) VALUES(%s,%s,%s)",(session.digest,session.user_id,session.expires_at))
        return token

def resolve(conn,token):
    if not isinstance(token,str) or not 1<=len(token)<=256: return None
    with conn.cursor() as cur:
        cur.execute("SELECT a.id,a.role,a.commune_id,a.active FROM identity.session s JOIN identity.account a ON a.id=s.user_id WHERE s.digest=%s AND NOT s.revoked AND s.expires_at>now() AND a.active",(sha256(token.encode()).hexdigest(),))
        r=cur.fetchone()
        return Principal(str(r[0]),r[1],str(r[2]),r[3]) if r else None
