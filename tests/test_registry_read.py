from app.registry_read import list_addresses
from app.user_access import Principal
from unittest.mock import MagicMock
from uuid import uuid4
import pytest
def test_scope():
    c=MagicMock()
    with pytest.raises(PermissionError): list_addresses(c,Principal("u","agent",str(uuid4())),uuid4())
    c.cursor.assert_not_called()
