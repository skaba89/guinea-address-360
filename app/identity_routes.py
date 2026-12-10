from os import getenv
from hashlib import sha256
import psycopg
from fastapi import APIRouter, HTTPException, Depends, Response
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
from app.identity_repository import login, resolve

router=APIRouter(prefix="/v1/identity")
bearer=HTTPBearer(auto_error=False)
def connection():
    dsn=getenv("GA360_IDENTITY_DATABASE_URL")
    if not dsn: raise HTTPException(503,"Identity unavailable")
    try:
        with psycopg.connect(dsn,connect_timeout=5) as conn:
            yield conn
    except psycopg.Error:
        raise HTTPException(503,"Identity unavailable")
def require_principal(c: HTTPAuthorizationCredentials|None=Depends(bearer),conn=Depends(connection)):
    p=resolve(conn,c.credentials) if c else None
    if not p: raise HTTPException(401,"Unauthorized")
    return p
class Credentials(BaseModel):
    username:str=Field(min_length=1,max_length=128)
    password:str=Field(min_length=12,max_length=256)
@router.post("/login")
def sign_in(data:Credentials,response:Response,conn=Depends(connection)):
    token=login(conn,data.username,data.password)
    if not token: raise HTTPException(401,"Invalid credentials")
    response.headers["Cache-Control"]="no-store"
    return {"access_token":token,"token_type":"bearer","expires_in":1800}
@router.get("/me")
def me(p=Depends(require_principal)):
    return {"user_id":p.user_id,"role":p.role,"commune":p.commune}
@router.post("/logout",status_code=204)
def sign_out(c:HTTPAuthorizationCredentials|None=Depends(bearer),conn=Depends(connection)):
    if not c: raise HTTPException(401,"Unauthorized")
    with conn.transaction(),conn.cursor() as cur:
        cur.execute("UPDATE identity.session SET revoked=true WHERE digest=%s",(sha256(c.credentials.encode()).hexdigest(),))
    return Response(status_code=204)
