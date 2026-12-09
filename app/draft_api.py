from decimal import Decimal
from typing import Literal
from fastapi import FastAPI
from pydantic import BaseModel, Field
from app.addressing import metric_number,draft_code

api=FastAPI(title='Guinea Address 360 — experimental API')
class Input(BaseModel):
    road: str=Field(pattern=r'^[A-Z0-9-]{1,40}$')
    distance_m: Decimal=Field(ge=0,le=100000)
    side: Literal['left','right']

@api.post('/v1/demo/proposals')
def proposal(data: Input):
    number=metric_number(data.distance_m,data.side)
    return {'code':draft_code(data.road,number),'number':number,'official':False}
