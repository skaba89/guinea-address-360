from unittest.mock import MagicMock
from app.district_batch import propose_district
import pytest
def test_scope():
    c=MagicMock()
    c.cursor.return_value.__enter__.return_value.fetchone.return_value=None
    with pytest.raises(PermissionError): propose_district(c,"territory",[("entrance","right")])
