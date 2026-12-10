from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.capture_routes import router
from unittest.mock import patch
from uuid import uuid4

def test_capture(monkeypatch):
    monkeypatch.setenv("GA360_DEMO_TOKEN","x"*40)
    monkeypatch.setenv("GA360_DATABASE_URL","unused")
    app=FastAPI()
    app.include_router(router)
    client=TestClient(app)
    data={"id":str(uuid4()),"lon":-12,"lat":10,"synthetic":True}
    assert client.post("/v1/demo/captures",json=data).status_code==401
    with patch("app.capture_routes.psycopg.connect"), patch("app.capture_routes.store_capture",return_value=True):
        r=client.post("/v1/demo/captures",json=data,headers={"Authorization":"Bearer "+"x"*40})
        assert r.json()=={"id":data["id"],"status":"created"}
