from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_integrated_demo():
    r = client.post("/v1/demo/proposals", json={"road":"R001","distance_m":"24","side":"right"})
    assert r.status_code == 200 and r.json()["official"] is False
    code = r.json()["code"]
    assert client.get(f"/v1/demo/addresses/{code}").json()["status"] == "synthetic"
    assert client.get(f"/v1/demo/addresses/{code}/qr").content.startswith(b"\x89PNG")
    assert client.get("/v1/demo/features").json()["features"][0]["id"] == code
    assert client.get("/v1/demo/addresses/unknown").status_code == 404
