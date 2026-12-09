from secrets import compare_digest
from fastapi import HTTPException, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from os import getenv

bearer = HTTPBearer(auto_error=False)

def require_demo_access(credentials: HTTPAuthorizationCredentials | None = Security(bearer)) -> None:
    configured = getenv("GA360_DEMO_TOKEN", "")
    if len(configured) < 32:
        raise HTTPException(503, "Demo access not configured")
    if credentials is None or not compare_digest(credentials.credentials.encode("utf-8"), configured.encode("utf-8")):
        raise HTTPException(401, "Unauthorized", headers={"WWW-Authenticate":"Bearer"})
