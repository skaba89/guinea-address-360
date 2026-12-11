import os
from uuid import uuid4
import psycopg
import httpx
from app.accounts import password_hash
def main():
    uid,territory=uuid4(),uuid4()
    password=os.environ["GA360_TEST_PASSWORD"]
    with psycopg.connect(os.environ["GA360_ADMIN_DSN"]) as conn:
        with conn.cursor() as cur:
            cur.execute("INSERT INTO geo.territory(id,name,kind) VALUES(%s,'REC IDENTITY TEST','commune')",(territory,))
            cur.execute("INSERT INTO identity.account(id,login,password_digest,commune_id,role) VALUES(%s,%s,%s,%s,'agent')",(uid,str(uid),password_hash(password),territory))
    with httpx.Client(base_url="http://127.0.0.1:8086",timeout=10) as c:
        data={"username":str(uid),"password":password}
        assert c.post("/v1/identity/login",json=dict(data,password="incorrect password")).status_code==401
        r=c.post("/v1/identity/login",json=data);r.raise_for_status()
        headers={"Authorization":"Bearer "+r.json()["access_token"]}
        assert c.get("/v1/identity/me",headers=headers).json()["user_id"]==str(uid)
        assert c.post("/v1/identity/logout",headers=headers).status_code==204
        assert c.get("/v1/identity/me",headers=headers).status_code==401
    print("Persistent identity login, profile and revocation verified")
if __name__=="__main__":main()
