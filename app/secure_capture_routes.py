from os import getenv
from uuid import UUID
from typing import Literal
import psycopg
from fastapi import APIRouter,Depends,HTTPException
from pydantic import BaseModel,Field
from app.identity_routes import require_principal
from app.secure_capture_idempotency import store
router=APIRouter(prefix="/v1/municipal")
class Capture(BaseModel):
    id:UUID
    lon:float=Field(ge=-180,le=180,allow_inf_nan=False)
    lat:float=Field(ge=-90,le=90,allow_inf_nan=False)
    synthetic:Literal[True]
@router.post("/captures")
def capture(data:Capture,p=Depends(require_principal)):
    dsn=getenv("GA360_MUNICIPAL_DATABASE_URL")
    if not dsn: raise HTTPException(503,"Unavailable")
    try:
        with psycopg.connect(dsn,connect_timeout=5) as conn:
            status=store(conn,p,data.id,data.lon,data.lat)
    except PermissionError: raise HTTPException(403,"Forbidden")
    except ValueError: raise HTTPException(409,"Capture conflict")
    except psycopg.errors.UniqueViolation: raise HTTPException(409,"Capture already exists")
    except psycopg.Error: raise HTTPException(503,"Unavailable")
    return {"id":str(data.id),"status":status}
