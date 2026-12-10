from dataclasses import dataclass
from app.permissions import allowed

@dataclass(frozen=True)
class Principal:
    user_id: str
    role: str
    commune: str
    active: bool=True

def can_access(principal: Principal, action: str, commune: str):
    return bool(principal.active and principal.user_id and allowed(principal.role,action,principal.commune,commune))
