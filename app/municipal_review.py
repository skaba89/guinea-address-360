from dataclasses import dataclass,replace
from datetime import datetime
from app.user_access import can_access
@dataclass(frozen=True)
class Review:
    address_id: str
    commune: str
    submitted_by: str
    state: str="pending_review"
    reviewer: str|None=None
    reason: str|None=None
    reviewed_at: datetime|None=None
def decide(record,principal,decision,reason,now):
    if not can_access(principal,"review",record.commune) or principal.user_id==record.submitted_by:
        raise PermissionError("Independent municipal review required")
    if record.state!="pending_review" or decision not in ("approved_internal","rejected") or not reason.strip() or now.tzinfo is None:
        raise ValueError("Invalid review transition")
    return replace(record,state=decision,reviewer=principal.user_id,reason=reason.strip(),reviewed_at=now)
