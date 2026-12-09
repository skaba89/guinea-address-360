from unittest.mock import MagicMock
from uuid import uuid4
import pytest
from app.capture_repository import store_capture

def test_invalid():
    conn=MagicMock()
    with pytest.raises(ValueError):
        store_capture(conn,uuid4(),181,0)
    conn.cursor.assert_not_called()

def test_idempotent():
    conn=MagicMock()
    cur=conn.cursor.return_value.__enter__.return_value
    cur.fetchone.side_effect=[None,(-12.0,10.0)]
    assert store_capture(conn,uuid4(),-12.0,10.0) is False

def test_conflicting_payload():
    conn=MagicMock()
    cur=conn.cursor.return_value.__enter__.return_value
    cur.fetchone.side_effect=[None,(-13.0,10.0)]
    with pytest.raises(ValueError):
        store_capture(conn,uuid4(),-12.0,10.0)
