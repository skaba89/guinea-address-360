from fastapi import APIRouter, HTTPException
from fastapi.responses import Response
from app.proposal import ProposalInput, propose
from app.qr_demo import address_qr
from app.geojson_demo import point_feature, collection

router = APIRouter(prefix="/v1/demo")
DEMO_CODE = "DEMO-R001-24"

@router.post("/proposals")
def proposal(data: ProposalInput):
    return propose(data)

@router.get("/addresses/{code}")
def lookup(code: str):
    if code != DEMO_CODE:
        raise HTTPException(404, "Unknown experimental address")
    return {"code": code, "number": 24, "official": False, "status": "synthetic"}

@router.get("/addresses/{code}/qr")
def qr(code: str):
    lookup(code)
    return Response(address_qr(code), media_type="image/png")

@router.get("/features")
def features():
    return collection([point_feature(DEMO_CODE, -12.86, 10.06)])
