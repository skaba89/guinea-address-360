from unittest.mock import MagicMock
from uuid import uuid4
from app.scoped_capture import write_capture
from app.user_access import Principal
import pytest
def test_scope_and_role():
    c=MagicMock(); scope=str(uuid4());p=Principal("a","agent",scope)
    with pytest.raises(PermissionError): write_capture(c,p,str(uuid4()),uuid4(),0,0)
    c.transaction.assert_not_called()
    c.cursor.return_value.__enter__.return_value.fetchone.return_value=("unsafe",True,False)
    with pytest.raises(PermissionError): write_capture(c,p,scope,uuid4(),0,0)
