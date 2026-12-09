from decimal import Decimal
from pydantic import BaseModel, Field
from typing import Literal
from app.addressing import metric_number, draft_code

class ProposalInput(BaseModel):
    road: str = Field(pattern=r'^[A-Z0-9-]{1,40}$')
    distance_m: Decimal = Field(ge=0, le=100000, max_digits=9, decimal_places=3)
    side: Literal['left','right']

def propose(data: ProposalInput) -> dict:
    number = metric_number(data.distance_m, data.side)
    return dict(number=number, code=draft_code(data.road, number), status='draft', official=False)
