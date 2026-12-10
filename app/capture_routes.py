from os import getenv
from uuid import UUID
from typing import Literal
import psycopg
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from app.demo_auth import require_demo_access
from app.capture_repository import store_capture

router=APIRouter(prefix="/v1/demo",dependencies=[Depends(require_demo_access)])
class Capture(BaseModel):
    id: UUID
    lon: float=Field(ge=-180,le=180,allow_inf_nan=False)
    lat: float=Field(ge=-90,le=90,allow_inf_nan=False)
    synthetic: Literal[True]

@router.post("/captures")
def capture(data: Capture):
    dsn=getenv("GA360_DATABASE_URL")
    if not dsn:
        raise HTTPException(503,"Database not configured")
    try:
        with psycopg.connect(dsn,connect_timeout=5) as conn:
            created=store_capture(conn,data.id,data.lon,data.lat)
    except ValueError:
        raise HTTPException(409,"Capture conflict")
    except psycopg.Error:
        raise HTTPException(503,"Database unavailable")
    return {"id":str(data.id),"status":"created" if created else "duplicate"}
