import pytest
from app.qr_demo import address_qr

def test_png():
    assert address_qr('DEMO-R001-24').startswith(b'\x89PNG\r\n\x1a\n')

def test_reject():
    with pytest.raises(ValueError):
        address_qr('https://example.com')
