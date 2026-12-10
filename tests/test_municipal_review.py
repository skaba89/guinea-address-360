from app.municipal_review import Review,decide
from app.user_access import Principal
from datetime import datetime,timezone
import pytest
def test_review():
    r=Review("a","kindia","agent")
    now=datetime.now(timezone.utc)
    assert decide(r,Principal("reviewer","reviewer","kindia"),"approved_internal","checked",now).reviewer=="reviewer"
    with pytest.raises(PermissionError): decide(r,Principal("agent","reviewer","kindia"),"approved_internal","checked",now)
    with pytest.raises(PermissionError): decide(r,Principal("other","reviewer","other"),"rejected","checked",now)
