from fastapi import FastAPI,Depends
from fastapi.testclient import TestClient
from app.demo_auth import require_demo_access
import pytest

api=FastAPI()
@api.post("/protected",dependencies=[Depends(require_demo_access)])
def protected():
    return {"ok":True}

@pytest.mark.parametrize("token",["","short"])
def test_bad_configuration(monkeypatch,token):
    monkeypatch.setenv("GA360_DEMO_TOKEN",token)
    assert TestClient(api).post("/protected").status_code==503

@pytest.mark.parametrize("header",["Basic abc","Bearer incorrect",""])
def test_rejected(monkeypatch,header):
    monkeypatch.setenv("GA360_DEMO_TOKEN","s"*40)
    assert TestClient(api).post("/protected",headers={"Authorization":header}).status_code==401
