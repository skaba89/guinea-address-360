from os import getenv
from uuid import UUID
from typing import Literal
import psycopg
from fastapi import APIRouter,Depends,HTTPException
from pydantic import BaseModel,Field
from app.identity_routes import require_principal
from app.review_service import review_address
router=APIRouter(prefix="/v1/municipal")
class Decision(BaseModel):
    decision:Literal["approved_internal","rejected"]
    reason:str=Field(min_length=1,max_length=2000)
@router.post("/addresses/{address_id}/decision")
def review(address_id:UUID,data:Decision,p=Depends(require_principal)):
    dsn=getenv("GA360_MUNICIPAL_DATABASE_URL")
    if not dsn: raise HTTPException(503,"Municipal service unavailable")
    try:
        with psycopg.connect(dsn,connect_timeout=5) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT rolsuper,rolbypassrls FROM pg_roles WHERE rolname=current_user")
                role=cur.fetchone()
                if not role or any(role): raise PermissionError("Unsafe role")
            result=review_address(conn,p,address_id,data.decision,data.reason)
        return {"address_id":result.address_id,"decision":result.state,"official":False}
    except PermissionError: raise HTTPException(403,"Forbidden")
    except LookupError: raise HTTPException(404,"Unknown submission")
    except ValueError: raise HTTPException(422,"Invalid decision")
    except psycopg.errors.UniqueViolation: raise HTTPException(409,"Already reviewed")
    except psycopg.Error: raise HTTPException(503,"Municipal service unavailable")
