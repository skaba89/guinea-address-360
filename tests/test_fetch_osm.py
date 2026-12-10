from scripts.fetch_osm import query
import pytest
def test_query():
    assert '["building"]' in query(10,-12.9,10.05,-12.85)
    with pytest.raises(ValueError): query(0,0,10,10)
