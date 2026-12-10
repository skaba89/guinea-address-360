from app.session_core import issue,valid
from datetime import datetime,timezone,timedelta
from dataclasses import replace
def test_session():
    now=datetime.now(timezone.utc)
    token,s=issue('agent-1',now)
    assert token!=s.digest and valid(s,token,now)
    assert not valid(s,'wrong',now)
    assert not valid(s,token,now+timedelta(minutes=30))
    assert not valid(replace(s,revoked=True),token,now)
