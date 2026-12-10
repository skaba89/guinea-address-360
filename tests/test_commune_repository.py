from unittest.mock import MagicMock
from uuid import uuid4
import pytest
from app.user_access import Principal
from app.commune_repository import list_captures
def test_cross_commune():
    c=MagicMock()
    with pytest.raises(PermissionError): list_captures(c,Principal("a","agent",str(uuid4())),str(uuid4()))
    c.transaction.assert_not_called()
def test_scope():
    scope=str(uuid4());c=MagicMock()
    list_captures(c,Principal("a","agent",scope),scope)
    c.cursor.return_value.__enter__.return_value.execute.assert_any_call("SELECT set_config('ga360.commune_id', %s, true)",(scope,))
