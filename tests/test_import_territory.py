from scripts.import_territory import prepare
import pytest
def test_manifest():
    result=prepare(b'{"type":"FeatureCollection","features":[]}',"2026-12-10","https://www.openstreetmap.org/")
    assert len(result["provenance"]["sha256"])==64
    assert result["provenance"]["status"]=="pending_validation"
def test_invalid_date():
    with pytest.raises(ValueError): prepare(b'{}',"bad","https://example.org")
