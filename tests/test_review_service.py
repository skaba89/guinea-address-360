from unittest.mock import MagicMock
from uuid import uuid4
import pytest
from app.user_access import Principal
from app.review_service import review_address
def test_forbidden():
    c=MagicMock()
    with pytest.raises(PermissionError): review_address(c,Principal(str(uuid4()),"agent",str(uuid4())),uuid4(),"approved_internal","checked")
    c.transaction.assert_not_called()
