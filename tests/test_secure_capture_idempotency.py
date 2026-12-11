from unittest.mock import MagicMock
from uuid import uuid4
import pytest
from app.secure_capture_idempotency import store
from app.user_access import Principal
def test_duplicate():
    c=MagicMock()
    c.cursor.return_value.__enter__.return_value.fetchone.side_effect=[(False,False),None,(1.0,2.0)]
    assert store(c,Principal("a","agent",str(uuid4())),uuid4(),1.0,2.0)=="duplicate"
def test_hidden_conflict():
    c=MagicMock()
    c.cursor.return_value.__enter__.return_value.fetchone.side_effect=[(False,False),None,None]
    with pytest.raises(ValueError): store(c,Principal("a","agent",str(uuid4())),uuid4(),1.0,2.0)
