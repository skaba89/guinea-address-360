from unittest.mock import MagicMock
from app.identity_repository import login,resolve
def test_unknown():
    c=MagicMock()
    c.cursor.return_value.__enter__.return_value.fetchone.return_value=None
    assert login(c,"unknown","test password 123") is None
    assert resolve(c,"unknown") is None
    assert resolve(c,"")==None
