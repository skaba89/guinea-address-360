from unittest.mock import MagicMock
from uuid import uuid4
from app.geo_pipeline import propose_entrance
def test_proposal():
    conn=MagicMock()
    road=uuid4()
    conn.cursor.return_value.__enter__.return_value.fetchall.return_value=[(road,24,2)]
    result=propose_entrance(conn,uuid4(),"right")
    assert result["number"]==24 and not result["official"]
