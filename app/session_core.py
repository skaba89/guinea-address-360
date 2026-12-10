from secrets import token_urlsafe
from hashlib import sha256
from datetime import datetime, timezone, timedelta
from dataclasses import dataclass

@dataclass(frozen=True)
class Session:
    user_id: str
    digest: str
    expires_at: datetime
    revoked: bool = False

def issue(user_id: str, now: datetime):
    if not user_id or now.tzinfo is None: raise ValueError("Invalid identity or time")
    token=token_urlsafe(32)
    return token, Session(user_id,sha256(token.encode()).hexdigest(),now+timedelta(minutes=30))

def valid(session: Session, token: str, now: datetime):
    from hmac import compare_digest
    return bool(now.tzinfo and not session.revoked and now<session.expires_at and compare_digest(session.digest,sha256(token.encode()).hexdigest()))
