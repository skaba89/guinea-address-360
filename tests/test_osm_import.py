from app.osm_import import import_features
def test_provenance():
    result=import_features({"type":"FeatureCollection","features":[{"id":"way/1","geometry":{"type":"LineString","coordinates":[[0,0],[1,1]]},"properties":{"name":"x","private":"x"}}]},"2026-12-10")
    assert result["features"][0]["properties"]["status"]=="pending_validation"
    assert "private" not in result["features"][0]["properties"]
