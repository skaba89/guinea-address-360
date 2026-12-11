from app.main import app
def test_mounted():
    paths=app.openapi()["paths"]
    assert "/v1/municipal/captures" in paths
    assert "/v1/municipal/addresses/{address_id}/decision" in paths
