from fastapi import FastAPI, Depends
from fastapi.testclient import TestClient
from app.demo_auth import require_demo_access

app=FastAPI()
@app.get("/protected", dependencies=[Depends(require_demo_access)])
def protected():
    return {"ok":True}

def test_fail_closed(monkeypatch):
    monkeypatch.delenv("GA360_DEMO_TOKEN",raising=False)
    assert TestClient(app).get("/protected").status_code==503

def test_token(monkeypatch):
    token="x"*40
    monkeypatch.setenv("GA360_DEMO_TOKEN",token)
    client=TestClient(app)
    assert client.get("/protected").status_code==401
    assert client.get("/protected",headers={"Authorization":"Bearer wrong"}).status_code==401
    assert client.get("/protected",headers={"Authorization":"Bearer "+token}).status_code==200
